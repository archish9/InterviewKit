# Manifest format

The manifest is the skill's memory. A guide is built in staged batches (at most 4 sources or 12 new entries each), and the skill stops after every batch for the user to approve. A finished guide runs past 5,000 lines, so a resuming batch must never read it to find out what has been done. It reads the manifest instead. Without the manifest, batch 4 asks again what batch 1 already settled.

## 1. Rules

- **One manifest per guide**, named `<guide-name>.manifest.md` and saved beside the output guide. Commit it with the guide. It is state, not scratch.
- **It is the only state a resuming batch reads.** Do not scan the guide for questions, anchors or terms. If a fact is not in the manifest, it is not known.
- **Update it before stopping.** The last act of every batch is to write the manifest, then stop for approval. A batch that ends without a manifest update is lost.
- **Plain markdown, edited by hand.** Every platform can edit it without a parser. Keep the six headings exactly as written below, in this order, and keep every table's columns in the order given. The checker (`parse_manifest` in `tests/conformance/check_doc.py`) rejects a table whose columns differ.
- **Status vocabularies are conventions.** The words listed for Sources status, Batches status and Origin are documented, not enforced: the parser accepts any text, so a typo does not stop a run mid-batch. Column order and section headings are enforced.
- **Escape a literal pipe in a cell as `\|`.** Leave a cell empty when it has no value.
- **Entry format is not described here.** Anchors, blocks and length limits live in `references/answer-template.md`.
- **Do not write the index marker pair in the manifest.** The guide owns it, and the checker takes the first pair it finds in any file.

## 2. The six sections

Each section is a `##` heading. Header text is matched case-insensitively. Sections 2 to 5 are tables.

### Run header

A two-column table, `Field | Value`, with exactly these fields:

| Field | Meaning |
| --- | --- |
| subject | What the guide teaches. |
| role | The role the user is interviewing for. |
| seniority | Level, as the user stated it. |
| stack | The technologies the guide must cover. |
| jd path | Path to the job description, or empty. |
| mode | `build`, `rewrite` or `rewrite+extend`. |
| output path | Path of the guide being written. |
| resume path | Path of this manifest. |

Spaces in a field name read as underscores, so `jd path` is the key `jd_path`.

### Sources

Columns, in order: `URL | Status | Date | Batch`.

- **Status** is one of `proposed` (suggested, not yet approved), `pending` (approved, not yet fetched), `fetched`, `failed` (fetch errored, may be retried) or `unreachable` (gave up).
- **Date** is the ISO date of the last status change.
- **Batch** is the batch number that fetched or tried it.

### Questions

Columns, in order: `Anchor | Question | Batch | Word count | Origin | Split from`.

- **Anchor** is the entry's anchor, as `references/answer-template.md` defines it.
- **Question** is the heading text without the `Q.` prefix.
- **Word count** is the answer's count under the template's length rules.
- **Origin** is `seed` (from the user's list or the source), `gap-fill` (added because coverage was thin) or `rewrite` (an existing question reworked).
- **Split from** is the anchor of the over-ceiling entry this one was split out of, else empty.

One row per entry written. This table is the question list for duplicate checking.

### Terms

Columns, in order: `Term | Taught at | First used at`. Both anchor columns hold an anchor from the Questions table.

A term is taught at or before its first use. The teaching anchor may belong to an earlier batch: a teaching anchor that is in the Questions table but not in the batch being checked counts as taught earlier in the document. A teaching anchor in neither place is reported as a warning (a stale row), not a violation.

A term an entry relies on that has no row here has not been taught, which is a prerequisite failure. Add its row, and the entry that teaches it, before the entry that uses it. Add a row when an entry teaches a term, and set `First used at` to the earliest entry that uses it. If the two differ, the order check reads `Taught at` as the authority and flags any earlier use.

### Batches

Columns, in order: `Number | Scope | Status | Date | Resume position`.

- **Scope** names the part and sources the batch covers.
- **Status** is `planned`, `in progress`, `awaiting approval` or `approved`.
- **Resume position** records where inside a part the batch stopped. The batch cap beats section boundaries, so a part can span batches. Write the last finished anchor and the progress, for example `after how-x-fails-2, 7 of 12 entries`. Leave it empty when the batch ended on a part boundary. A resuming batch starts at the entry after this position.

### Open items

A bullet list, one item per line, each starting with its kind: `Unverified:` (a claim with no source yet), `Awaiting user:` (a metric or fact the user must confirm), `Failed fetch:` (a source that could not be read), or `Skipped on purpose:` (a question deliberately left out, with the reason). Remove an item when it is resolved.

## 3. Empty sections

A tabled section with no rows is normal, for example before the first question is written. Either keep the header and separator rows with no data rows, or replace the table with a comment such as `<!-- questions: none -->`. Both parse to an empty list. Never delete the heading.

## 4. The batch loop

1. **Resume.** Read the manifest. Take the first `Batches` row not `approved`, and its resume position. Read the Questions, Terms and Open items tables as the starting state.
2. **Work.** Fetch the batch's sources, write entries, and update Sources, Questions and Terms as each lands.
3. **Check.** Run the conformance checker on the guide with `--manifest` pointing at the manifest **as it stood before this batch began**. `manifest_questions` carries only earlier-batch questions. If the batch passes its own questions, every entry matches itself and reports as a duplicate. Run the checker before writing the batch's new rows, or against a copy taken at the start of the batch.
4. **Record.** Set the batch's status and resume position, add open items, update the date.
5. **Stop.** Show the user what was written and wait for approval. Do not start the next batch.

## 5. Worked example

The fixture `tests/conformance/fixtures/example.manifest.md` is a complete, parseable manifest. Copy its shape, not its subject.
