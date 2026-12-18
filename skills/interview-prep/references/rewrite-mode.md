# Rewrite mode

Rewrite mode brings an existing prep document up to the skill's rules, optionally merging new sources in. The document is usually the user's own work, built over many sessions, and it holds things nobody can regenerate: a real employment timeline, project specifics, measured numbers, prepared answers to awkward questions, and `*add: …*` placeholders that mark facts only the user can supply. **Destroying that content is unrecoverable.** The document is usually not under version control, so there is no earlier version to return to. Every rule below exists to keep the rewrite from costing the user something they cannot get back.

Entry format, the anchor rule and length limits live in `references/answer-template.md`. The manifest and the batch lifecycle live in `references/manifest-format.md`. Sourcing and the citation gate live in `references/research-policy.md`. Prerequisite terms live in `references/gap-fill.md`. Follow those; do not copy them here.

**Every rule here is something you verify by reading.** No tool is required. Where the host has a shell and the repository's checker, it can compare the original and the rewrite faster (section 7), but a host without it loses only speed.

## 1. Where the output goes

- **Default: a new file**, `<name>.rewritten.md`, saved beside the original. The original is not touched.
- **Overwrite in place only when the user says so explicitly**, in words that name the file. "Rewrite my guide" is not that instruction.
- **Copy the original before any in-place overwrite**, and keep the copy where the user can find it. Do this even when the document is under version control, since the user may not have committed it.
- **Copy the original before any trial run of this procedure** (an acceptance test, a dry run on one section). Work on the copy, never on the user's file.

## 2. What is preserved verbatim

Copy these character for character. Do not tidy, summarise, re-punctuate or "improve" them:

- **Real timelines**: employers, roles and month-level dates.
- **Real metrics** and measured results, with their units.
- **Project specifics**: names, stacks, decisions, what was built and by whom.
- **"Say this:" scripts** and any other prepared wording the user will say aloud.
- **`*add: …*` placeholders.** They mark a fact only the user can supply. Keep each one exactly where it is. Never fill one in, and never delete one because the line "reads better" without it.
- **Anything else only the user could know**: names of people and clients, opinions, what happened on a given project.

A rewrite may add structure around these. It may not alter them. If a preserved item sits awkwardly inside the new format, keep the item and fit the structure to it.

## 3. Never invent a metric or a date

You may not write a number, percentage, duration or date that the document does not already hold. That includes a "typical" figure, a rounded version, and an estimate dressed as a fact.

**A number already in the document with no source behind it is kept, not deleted and not "corrected".** Your doubt does not make it wrong, and it may be the user's own measurement. List it under Open items in the manifest so the user can confirm it, with the entry it sits in. If it conflicts with another figure in the document, list both and change neither.

Where you want a figure that only the user can supply, add an `*add: …*` placeholder. Do not guess.

## 4. Reformat each existing question

Handle each existing question on its own, in this order.

### 4a. Decide first: is it already conformant?

Read the entry against `references/answer-template.md`. It is conformant when all of these hold:

- it has the opening block and the closing block;
- its middle covers the mechanism and the practical consequence;
- it is within the length ceiling;
- its terms are taught before they are used, or linked.

**A conformant entry is left alone.** Do not touch it: no re-heading, no re-wording, no reordering of its blocks, no change of block labels. In particular, **an entry whose middle uses specific headings instead of the default ones is conformant**, because the template prefers a specific heading that teaches better. Renaming `**Work through the arithmetic.**` to `**How it works.**` makes the entry worse and is churn. Churn is how personal content gets lost: each needless edit is another chance to drop a figure or reword a script.

When you catch yourself reasoning "this would read more consistently if I..." about a conformant entry, that is the signal to stop and leave it. Consistency across entries is not a requirement. Conformance is.

### 4b. Otherwise, change only what fails

For an entry that fails, make the smallest change that fixes each failure:

- **Missing opening or closing block**: add the block, written from the entry's own content. Do not replace text that is already there.
- **Middle does not cover the mechanism or the consequence**: add what is missing. Keep the existing prose. A middle that has no bold heading is allowed but discouraged; add headings only on the text you add, never to the text already there.
- **Over the ceiling**: split it as `references/answer-template.md` describes, and record the split in the manifest. Split on a natural boundary and carry every preserved item (section 2) into exactly one of the resulting entries.

  Splitting is the one change that moves existing text between entries, so it is where an item can end up in no entry or in two. It has three required parts:

  1. **Place the consequence deliberately.** The practical-consequence block goes with the part it is about. If it covers both parts, keep it with the part the reader meets first and make sure the other part's closing block still names the consequence. Do not copy it into both.
  2. **Give each new part its own opening block.** The part that does not start with one needs it. Write it from sentences already in the text, adding at most one connecting sentence of your own, and add no new fact or number.
  3. **Reconcile preserved items after the split.** List every preserved item (numbers, placeholders, "Say this:" scripts, project specifics) against the entry it now lives in, and confirm each appears in exactly one entry: none dropped, none duplicated. **No tool checks this.** A comparison of the whole document sees a number that has vanished but not one that moved to the wrong entry or was copied into two, which is why this step exists. Do it by reading, every time you split.
- **Terms used before they are taught**: add prerequisite entries by `references/gap-fill.md`. The sourcing rules of `references/research-policy.md` apply to anything you add.

Material you add from knowledge needs a source read this run, like any new entry. Material the user wrote is the user's, and the citation gate does not turn it into your claim. Leave it as it is.

### 4c. Personal sections follow their own rules

A section that holds the user's own content (the intro, resume questions, project deep-dives, behavioural answers) is exempt from the mandatory blocks. Its entries are scripts, not explanations, and forcing an opening block onto a prepared answer breaks the script. Ask the user which sections are personal if the document does not say; if they do not answer, treat the section as personal and leave it alone, and run the checker with those sections marked, if you run it. In these sections the rewrite is often close to a no-op, and that is the right result.

## 5. Anchors

**Keep every existing anchor where its question survives**, so links from elsewhere in the document and from outside it still resolve. Do not recompute an anchor to match the current rule. A legacy anchor that does not match today's slug rule is accepted by design; there is no check for it, and the rewrite must not "fix" it.

- A question that is split: the first part keeps the original anchor; the new entries get anchors by the rule.
- A question that is removed or renamed: record the old anchor and the new one in the manifest (Open items, or the Questions row), so a broken link can be traced.
- Entries that are new get anchors by the rule in `references/answer-template.md`.

Heading forms differ between old guides (`## Q.`, `### Q.`, `### Q:`). An entry that is rewritten keeps its heading form unless the heading itself fails a rule. The heading form is never a reason to touch an entry, and being in the middle of an edit is not a reason to normalise it.

## 6. Order of work

- **Rewrite batches run before source batches.** New material is then written into a document that is already in format, and it does not have to be reconciled with legacy entries afterwards. In `rewrite+extend` mode, finish the rewrite batches, stop for approval, then start on sources.
- Rewrite in batches, with the manifest kept as `references/manifest-format.md` describes. Set `Origin` to `rewrite` for entries that were reworked. Entries you left alone keep their place in the Questions table and are not re-marked.
- Entries left alone still need rows, so a later source batch can see what the document already covers. Build the Questions rows from the document's own questions and anchors, one part at a time, without loading the whole document at once.

## 7. Check the result before handing it over

**Read the diff.** Comparing sets of numbers cannot see a figure that moved to a different entry, or a script that was reworded around the same numbers. Whatever a tool reports, read the original and the rewrite side by side, entry by entry. This step is the safeguard; a tool only speeds it up.

By reading, compare the original with the rewrite, part by part:

1. **Every `*add: …*` placeholder** in the original appears unchanged in the rewrite, and none appears that was not there.
2. **Every date** in the original (month-level dates, years) appears in the rewrite, and the rewrite has no date the original lacked.
3. **Every number** in the original, with its unit or multiplier (percentages, durations, counts, benchmark figures), appears in the rewrite. The rewrite has no number the original lacked, except structure you added (anchors, list numbers, links).
4. **Every "Say this:" script** is word for word.
5. **Every conformant entry** is byte-for-byte unchanged.
6. **Every unprovenanced number** is listed under Open items.

Where the host has a shell and the repository's checker, `check_preservation(original, rewritten)` automates the first three (it reports any number lost from the original, accepting false alarms, since a silently lost measurement cannot be recovered) and the CLI runs the entry rules over the result. Pass the personal sections as exempt. It reports a number as lost or invented by comparing sets, so it cannot see a figure moved into the wrong entry, and it does not read the scripts. Read the diff as well. A clean report from the tool does not replace the diff read, or points 4 and 5.

Report to the user what changed, what was left alone, and what is under Open items, so that nothing was altered without their knowing.
