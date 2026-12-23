# Rewriting a document you already have

Your original file is not touched unless you name the file to overwrite. By default the skill writes the rewrite to a new file called `<name>.rewritten.md`, saved next to your original. If you do want your original replaced, say so in words that name the file, for example "overwrite `my-prep.md`". "Rewrite my guide" is not enough. Even then, the skill makes a copy of your original first and keeps it where you can find it, whether or not the file is under version control. The same goes for any trial run, such as trying the rewrite on one section: the skill copies your original first and works on the copy, never on your file.

The reason is that your document is probably your own work. It may hold things nobody can regenerate: your real job history, project details, measured numbers and answers you have prepared for awkward questions. It is often not under version control, so if it were lost there would be no earlier version to go back to. Every rule below exists to keep the rewrite from costing you something you cannot get back. These rules lower the risk, but they are not a promise, so keep your own backup of the file as well.

This page covers the rewrite case. To build a new guide from sources or a role, see [building a guide](building-a-guide.md).

## What the skill keeps word for word

The skill copies these exactly, character for character. It does not tidy, shorten, re-punctuate or improve them:

- Your timeline: employers, roles and month-level dates.
- Your measured numbers, with their units.
- Project details: names, stacks, decisions, what was built and by whom.
- Any "Say this:" script, and any other wording you have prepared to say aloud.
- Every `*add: ...*` placeholder. Each one marks a fact only you can supply. The skill keeps it where it is, never fills it in, and never deletes it because the line reads better without it.
- Anything else only you could know, such as the names of people and clients, your opinions, and what happened on a project.

A rewrite may add structure around these. It may not change them. If one of them sits awkwardly in the new layout, the layout bends, not your text.

The skill also never writes a number, percentage, duration or date that your document does not already hold. That includes a "typical" figure or a rounded one. If your document has a number with no source behind it, the skill keeps it, neither deleting nor "correcting" it, and lists it under open items in [the manifest](manifest.md) so you can confirm it. If two figures in your document disagree, it lists both and changes neither.

## What it leaves alone

The skill first checks each existing question against [the output format](output-format.md). If the entry already fits, it is left alone completely. An entry fits when it has an opening block and a closing block, its middle covers the mechanism and the practical consequence, it is within the length ceiling, and its terms are taught before they are used or linked. Then it is left alone: no new headings, no rewording, no reordering, and no renamed block labels. An entry that uses its own specific headings instead of the default ones still fits, so those headings stay. The reason is that every needless edit is another chance to lose a figure or change a script.

If an entry does not fit, the skill makes the smallest change that fixes each problem. It adds a missing opening or closing block, written from the entry's own content. It adds what a thin middle is missing and keeps the prose already there. Any headings it adds go only on the text it adds, never on text already there. It adds prerequisite entries for terms used before they are taught, and anything it adds from its own knowledge needs a source read in that run, like any new entry.

Personal sections, such as your intro, resume answers, project deep-dives and behavioural answers, are scripts and not explanations. The skill does not force the entry blocks onto them. If your document does not say which sections are personal, the skill asks. If you do not answer, it treats the section as personal and leaves it alone. In those sections, a rewrite that changes almost nothing is the right result.

Older guides use different heading forms (`## Q.`, `### Q.` or `### Q:`). A rewritten entry keeps its own form unless the heading itself breaks a rule, so your document's style survives.

Existing anchors stay too. If a question survives, so does its anchor, even if it would not match today's rule, so links to it keep working. If a question is removed or renamed, the old and new anchors are recorded in the manifest.

## Splitting, the risky change

If an entry is over a length ceiling in [the output format](output-format.md), the skill splits it into narrower questions instead of squeezing it. Splitting is the one change that moves your existing text from one entry to another, so it is where something can end up in no entry, or in two. The skill therefore does three things:

1. It puts the practical-consequence block with the part it is about. If it covers both parts, it stays with the part you meet first, and the other part's closing block still names it. It is not copied into both.
2. It gives the new part its own opening block, built from sentences already in the text, with at most one connecting sentence of its own and no new fact or number.
3. It reconciles your preserved items by reading. Every number, placeholder, "Say this:" script and project detail is checked against the entry it now lives in, to confirm it appears in exactly one entry. No tool can do this check, because a tool that compares the whole document sees a number that has vanished but not one that has moved to the wrong place or been copied twice.

The first part keeps the original anchor. Splits are recorded in the manifest.

## The order of the work

Rewrite batches run before source batches. New material is then written into a document that is already in the right format, and does not have to be reconciled with old entries afterwards. If you gave the skill both a document and sources, it finishes the rewrite batches, stops for your approval, and only then starts on the sources.

A rewrite batch takes your document's entries in order. How batches, approval and resuming work is on [batches and resuming](batches-and-resuming.md). Entries left alone still get rows in the manifest, so a later batch can see what your document already covers. Entries that were reworked are marked `rewrite` in the manifest's Origin column. Entries left alone are not re-marked.

## What the handover report tells you

Before it hands the rewrite over, the skill reads your original and the rewrite side by side, entry by entry. It checks that:

1. Every `*add: ...*` placeholder is unchanged, and no new one has appeared.
2. Every date in the original is in the rewrite, and the rewrite has no date the original lacked.
3. Every number, with its unit, is in the rewrite, and the rewrite has no number the original lacked, apart from structure it added such as anchors and links.
4. Every "Say this:" script is word for word.
5. Every entry that was left alone is byte for byte unchanged.
6. Every number with no source is listed under open items.

It then reports what changed, what was left alone, and what is under open items, so nothing was altered without you knowing. Read the open items first. They are the places where the skill chose to ask you instead of guessing. For the full list of things the skill refuses to do, see [limits and safety](limits-and-safety.md).
