# The conformance checker

The conformance checker is a development tool. It is not part of the skill, it is never copied into the skill, and it is never required to use the skill. You can install the skill and build every guide without Python, without a test suite and without ever opening the `tests/` folder. If you are here only to prepare for an interview, you can stop reading.

The skill's own Self-check section takes the same line. Every rule is something the skill verifies by reading its own output. If your host happens to have a shell and the checker, the checker can run the mechanical rules faster. It does not replace the read, and a host without it loses only speed.

The rest of this page is for contributors who change the skill or its format and want to know what the checker does. For how the pieces fit, see [how the skill is built](architecture.md).

## Where it lives

- `tests/conformance/check_doc.py` is the checker itself.
- The other files in `tests/conformance/` are its tests, plus tests that hold the skill's router and reference files to the format. Sample guides and manifests used by those tests are in `tests/conformance/fixtures/`.
- `tests/docs/` is separate. It tests these documentation pages, not the skill.

## Running the tests

From the root of the repository, run:

```
.venv/bin/python -m pytest tests -q
```

That runs the conformance tests and the documentation tests together. At the time of writing the whole suite is 206 tests. If the number differs when you run it, trust your run.

## Running the checker on a guide

The checker reads one guide and prints what it finds. Run it as a script:

```
.venv/bin/python tests/conformance/check_doc.py my-guide.md
```

It takes these options:

| Option | What it does |
| --- | --- |
| `--manifest PATH` | Also reads the guide's manifest. This switches on the checks that need it: term order, the failed-batch check, and comparison against earlier questions. |
| `--part-a PREFIX` | Names a section whose heading starts with `PREFIX` as personal (Part A). You can repeat it. An empty prefix is refused. |
| `--original PATH` | Gives the document that was rewritten, and compares it with the guide you are checking. Use it for a rewrite. |

A full rewrite check looks like this:

```
.venv/bin/python tests/conformance/check_doc.py rewritten.md --manifest rewritten.manifest.md --original original.md --part-a "Part A"
```

## What each check verifies

- **Entry structure.** An entry is a `##` or `###` heading whose text starts `Q.` or `Q:`, and the examples here use `### Q.`. It must open with `**In plain words.**`, close with `**Interview-ready answer.**`, and have something between them. Missing blocks, a wrong first block and an empty middle are violations. A closing block that is not last, or a middle with no bold heading, is a warning. Part A entries are exempt from these rules. Besides those block rules, the only other Part A exemption is the four-digit-year clause of the citation gate.
- **Length.** An answer body or an interview-ready paragraph over its ceiling is a violation, with the advice to split it. One above its target but under the ceiling is a warning. The numbers are in [the output format](../technical-docs/output-format.md). Fenced code and table rows are not counted.
- **Anchors.** Every entry needs an `<a id="..."></a>` line before its heading, and no anchor may be used twice.
- **Index.** Between the `INDEX:START` and `INDEX:END` markers there must be a link to every anchored entry. Missing markers are a violation.
- **Citation gate.** A paragraph with a claim-like number needs a link in the same paragraph or on the first line of the next. Claim-like means a version such as `v2.0` or `Python 3.12`, a currency amount, a percentage, or a four-digit year. A bare decimal like 0.75 is not a claim. The spoken answer needs no link, but each claim in it must already appear in a linked paragraph above it. Part A is exempt from the year rule only. Anchors, index and length checks still apply to Part A.
- **Duplicate questions.** Compares questions as sets of meaningful words and reports pairs that look like the same question, within the guide and against manifest questions, skipping any manifest row whose anchor is already in the guide being checked.
- **Term order** (needs `--manifest`). For each row in the manifest's Terms table, any entry placed before the teaching entry that uses the term is a violation. A link to the teaching entry anywhere in an entry turns every early use in that entry into a warning, not only the linked one. A Terms row whose teaching anchor is in neither the guide nor the manifest's questions is also a warning.
- **Failed batch** (needs `--manifest`). If every source in a batch failed, the batch must have no entries, and each failed URL must be listed under Open items. A failed source with no batch number is a violation, because its failure cannot be checked. An unrecognised status is a warning and counts as failed.
- **Preservation** (needs `--original`). Reports an `*add: ...*` placeholder, a date or a number that is in the original and gone from the rewrite, and any that appear in the rewrite and not the original. It accepts false alarms, because a silently lost measurement cannot be recovered.

## Violations, warnings and exit codes

Each finding is printed as `violation:` or `warning:`, then a summary line gives the counts.

- A **violation** is a rule broken. It makes the exit code 1.
- A **warning** is worth a look but may be fine, such as a forward reference that is linked. Warnings alone leave the exit code at 0.
- Exit code **2** means the checker could not run properly: the manifest is malformed, or the `--original` file cannot be read. That is a problem with the inputs, not a verdict on the guide.

## What it cannot see

The checker reads the shape of a document. It cannot tell whether an explanation is good. Its known limits:

- **Term order only sees terms in the Terms table.** A term glossed inline and never given a row is not caught. The checker has no way to find terms by itself. The function has an option to require certain terms to have rows, but the command line does not use it.
- **Term matching is whole-word and case-insensitive.** Plurals, other word forms and synonyms are missed, and a term that starts or ends with a non-word character, such as `C++`, may not match at all.
- **Term order needs a manifest with Terms rows.** Without them the check does not run.
- **Whether the middle of an answer covers the mechanism and its consequence** is meaning, so only an empty middle is flagged.
- **Claim detection is narrow.** Only versions, currency amounts, percentages and four-digit years (1900s and 2000s) are gated. Figures such as "8 GB" or "3.5 seconds" are not, so check those by reading.
- **The citation gate sees a link, not whether it supports the claim.** A link on the next paragraph's first line also satisfies it.
- **Preservation compares sets of numbers.** It cannot see a number that moved to the wrong entry, and it does not read your scripts. Read the diff as well.
- **Duplicate detection is approximate.** It can miss a rephrased question and flag two that merely share words.
- **A paragraph that starts with bold text is treated as a block heading.**

A clean report means the mechanical rules hold. It does not mean the guide is right.
