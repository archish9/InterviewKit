# Manifest format

The manifest is the skill's memory. A guide is built in staged batches (at most 4 sources or 12 new entries each), and the skill stops after every batch for the user to approve. A finished guide runs past 5,000 lines, so a resuming batch must never read it to find out what has been done. It reads the manifest instead. Without the manifest, batch 4 asks again what batch 1 already settled.

## 1. Rules

- **One manifest per guide**, named `<guide-name>.manifest.md` and saved beside the output guide. Commit it with the guide. It is state, not scratch.
- **It is the only state a resuming batch reads.** Do not scan the guide for questions, anchors or terms. If a fact is not in the manifest, it is not known.
- **Update it before stopping.** The last act of every batch is to write the manifest, then stop for approval. A batch that ends without a manifest update is lost.
- **Plain markdown, edited by hand.** Every platform can edit it without a parser. Keep the six headings exactly as written below, in this order, and keep every table's columns in the order given. A reader that checks the file rejects a table whose columns differ, so a reordered column is state loss. A row may omit trailing empty cells, but may not have extra cells.
- **Status vocabularies are conventions.** The words listed for Sources status, Batches status and Origin are documented, not enforced: the parser accepts any text, so a typo does not stop a run mid-batch. Column order and section headings are enforced.
- **Escape a literal pipe in a cell as `\|`.** Leave a cell empty when it has no value.
- **Entry format is not described here.** Anchors, blocks and length limits live in `references/answer-template.md`.
- **Do not write the index marker pair in the manifest.** The guide owns it, and any tool that looks for the first pair in a file would pick up a second one here.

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
| cv path | Path to the user's resume or CV, or empty. Kept so a resumed run can read it again. |

Spaces in a field name read as underscores, so `jd path` is the key `jd_path` and `cv path` is `cv_path`.

### Sources

Columns, in order: `URL | Status | Date | Batch`.

- **Status** is one of `proposed` (suggested, not yet approved), `pending` (approved, not yet fetched), `fetched`, `failed` (fetch errored, may be retried) or `unreachable` (gave up).
- **Date** is the ISO date of the last status change.
- **Batch** is the number of the batch that fetched or tried it. Leave it empty while the source is `proposed` or `pending`. A `failed` or `unreachable` source must carry a batch number, because it was tried in a batch.
- **Lifecycle.** Batch 0 (the plan) proposes sources as `proposed`. The first act of the batch's work, after the batch sets its own row to `in progress`, in the batch that follows the user's approval of the plan is to set the `proposed` rows to `pending`. A batch fetches only `pending` rows and sets each to `fetched`, `failed` or `unreachable`, recording its own number and the date. A `failed` row returns to `pending` only on the user's explicit instruction, which is recorded under Open items. **One exception to "a batch fetches only `pending` rows":** a row added mid-batch, for a gap-fill prerequisite or a failed-fetch substitute, enters as `fetched` with the adding batch's number, and is named in that batch's stop-and-report.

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

Your own duty, done by reading: before writing an entry that relies on a term, make sure the Terms table has a row for it and that the teaching entry comes at or before the entry using it. A term with no row has not been taught. Add a row when an entry teaches a term, and set `First used at` to the earliest entry that uses it. If the two differ, the order check reads `Taught at` as the authority and flags any earlier use.

### Batches

Columns, in order: `Number | Scope | Status | Date | Resume position`.

- **Scope** names the part and sources the batch covers. Batch 0 has its own row, with scope `plan`, covering the proposal of sources and the batch plan.
- **Status** moves `planned` → `in progress` → `awaiting approval` → `approved`. The skill writes `planned` rows when batch 0 proposes the plan. It sets a row to `in progress` when the batch starts, and to `awaiting approval` when it stops and reports. It sets the row to `approved` at the start of the next batch, once the user has said to continue: the user's instruction to proceed is the approval. These words are conventions; the parser does not enforce them.
- **Resume position** records where inside a part the batch stopped. The batch cap beats section boundaries, so a part can span batches. Write the last finished anchor and the progress, for example `after topic-how-x-fails-2, 7 of 12 entries`. Write it after each entry lands, not only when the batch stops, so a crash leaves a true position. Empty on an `in progress` row means the start of the batch. Empty on an `awaiting approval` or `approved` row means the batch ended on a part boundary. A resuming batch starts at the entry after this position. A new batch row starts at the entry after the previous row's position, or at the first entry of the next part if that position is empty.

### Open items

A bullet list, one item per line, each starting with its kind: `Unverified:` (a claim with no source yet), `Awaiting user:` (a metric or fact the user must confirm), `Failed fetch:` (a source that could not be read), or `Skipped on purpose:` (a question deliberately left out, with the reason). Remove an ordinary item when it is resolved. An item that records a user decision, such as an instruction to retry a failed source, is never deleted: mark it resolved with the date, for example `Resolved 2026-12-19:` at the start of the line.

## 3. Empty sections

A tabled section with no rows is normal, for example before the first question is written. Either keep the header and separator rows with no data rows, or replace the table with a comment such as `<!-- questions: none -->`. Both parse to an empty list. Never delete the heading.

## 4. The batch loop

1. **Resume.** Read the manifest. Take the first `Batches` row whose status is not `approved`. If it is `awaiting approval`, the user's instruction to continue approves it: mark it `approved`, then take the next row. If it is `in progress`, resume after its resume position; an empty position means start at the batch's first entry. For a new row, start where "Resume position" in section 2 says: after the previous row's position, or at the first entry of the next part if that is empty. Read Questions, Terms and Open items as the starting state.
2. **Work.** In this order: set the row to `in progress`; if this is the first batch after the plan, set the `proposed` sources to `pending`; then fetch only the sources whose status is `pending`, write entries (before writing one, look its anchor up in the Questions table and skip it if it is already recorded, since a crash can land an entry before its position is written), and after each entry lands update Questions and Terms and the row's resume position. Update Sources as each fetch finishes.
3. **Check.** Write the batch's new rows into the manifest first, then run the self-check from `SKILL.md` by reading the batch against the manifest. Read the manifest **post-batch**: a Questions row whose anchor is in the guide is the entry itself, so compare the new entries with one another; a row whose anchor is not in the guide stands in for a question from elsewhere, so compare the new entries with it for duplicates. Order the terms taught in this batch against its entries, and accept terms taught earlier because their anchor is in Questions. A malformed manifest (wrong section, wrong column order) is a defect to fix before the batch is recorded. A tool may do this faster where the host has one, but the read is the check.
4. **Record.** Set the row to `awaiting approval`, fill the resume position, add open items, update the date.
5. **Stop.** Show the user what was written and wait. Do not start the next batch.

## 5. Worked example

A complete manifest. Copy its shape, not its subject.

```markdown
# Interview prep manifest

## Run header

| Field | Value |
| --- | --- |
| subject | Retrieval systems |
| role | ML engineer |
| seniority | senior |
| stack | Python, PostgreSQL |
| jd path | jd/ml-engineer.md |
| mode | build |
| output path | out/retrieval-guide.md |
| cv path | cv/resume.md |

## Sources

| URL | Status | Date | Batch |
| --- | --- | --- | --- |
| https://example.com/what-is-x | fetched | 2026-12-18 | 1 |
| https://example.com/x-internals | pending | 2026-12-18 | |
| https://example.com/gone | unreachable | 2026-12-18 | 1 |

## Questions

| Anchor | Question | Batch | Word count | Origin | Split from |
| --- | --- | --- | --- | --- | --- |
| topic-what-is-x | What is X? | 1 | 62 | seed | |
| topic-how-x-fails | How does a retry queue fail, and how do you tell? | 1 | 118 | gap-fill | |
| topic-how-x-fails-2 | Why does a retry queue stall under load? | 2 | 95 | gap-fill | topic-how-x-fails |

## Terms

| Term | Taught at | First used at |
| --- | --- | --- |
| X | topic-what-is-x | topic-what-is-x |
| failure mode | topic-how-x-fails | topic-how-x-fails-2 |

## Batches

| Number | Scope | Status | Date | Resume position |
| --- | --- | --- | --- | --- |
| 0 | plan | approved | 2026-12-18 | |
| 1 | Part B: Concepts, sources 1-2 | approved | 2026-12-18 | |
| 2 | Part B: Concepts, sources 3-4 | in progress | 2026-12-18 | after topic-how-x-fails-2, 7 of 12 entries |

## Open items

- Unverified: the p99 latency figure in topic-how-x-fails has no source yet.
- Awaiting user: confirm the 40% cost reduction on the resume before Part A uses it.
- Failed fetch: https://example.com/gone (unreachable).
- Skipped on purpose: a question on X licensing, out of scope for this role.
```
