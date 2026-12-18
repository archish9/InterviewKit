# Gap-fill

Supplied URLs and question lists are a **seed**, not the boundary of the guide. The reader is assumed to know nothing about the subject, and a sourced question that leans on a term nobody teaches leaves them stuck. After a batch's seed answers are drafted, gap-fill adds the entries that make the path followable. This file is the procedure. Entry format, the anchor rule and length limits live in `references/answer-template.md`. The manifest's sections and the batch lifecycle live in `references/manifest-format.md`. Sourcing and the citation gate live in `references/research-policy.md`. Follow those; do not copy them here.

**The term inventory and the order check are your duties, done by reading.** No tool finds terms for you, and none is required. Deciding which terms matter is a judgment about meaning ("prefill" carries an answer, "the" does not), and only you can make it. Step 1 builds the inventory by reading your drafted entries; step 5 checks order by reading the Terms table against entry positions. Where the host has a shell and a conformance checker (where one exists), it can verify order faster. Without it, you have lost nothing: the duties are the same, and a term you leave off the inventory is a term nothing will catch.

## The six steps

### 1. Build a term inventory

Read the batch's drafted entries and list every technical term they use: jargon, acronyms, named mechanisms, and ordinary words used in a special sense ("prefill", "token", "context", "shard"). Include terms in the explanation and in the interview-ready answer, not only the question. Do this from the drafted text, after drafting, since drafting is what reveals what the answers assume.

### 2. Check each term against the Terms table

Read the manifest's Terms table, never the guide itself. For each inventory term:

- It has a row, and its `Taught at` anchor is earlier than, or the same as, its first use. Nothing to do.
- It has a row but the teaching entry comes after the first use. This is an ordering fix (step 5).
- It has no row. It has not been taught. Decide in the next paragraph whether it needs an entry.

**A term needs teaching when it is load-bearing.** Present is not enough. Apply this test: *delete the term's definition from the reader's head. Can they still follow the answer's main claim, and could they still answer the interviewer's follow-up "what do you mean by that?"* If the answer is no on either count, the term is load-bearing and needs an entry. Concretely, it is load-bearing when any of these hold:

- The answer's central claim cannot be restated without it ("prefill dominates time to first token" collapses without "prefill").
- A mechanism in the answer is named by it, or works through it.
- The term appears in two or more entries, or in the interview-ready answer itself, which the reader will have to say aloud.
- An interviewer would plausibly stop on it and ask for a definition.

It is *not* load-bearing when it is a passing example, an everyday word used in its everyday sense, or a side remark the answer works fine without. Those need no entry, and padding the guide with them buries the ones that matter. When unsure, apply the delete test once more; if the answer survives, leave it.

### 3. Add the foundational layer

Separately from the inventory, ask what a reader with zero background needs before the seed questions make any sense, even where no source mentions it. Typical shape: a "what is X" for the subject's basic objects, then the one-level-down mechanism the seed question presumes (a question on how a Transformer works presupposes "what is a token" and "what is a tokenizer"). Add entries for these. They come from the seed question's own dependencies, not from the urge to be complete: stop once a newcomer could read the seed question and follow it.

### 4. Research gap-fill entries like any other

Being self-generated is not grounds for answering from memory. A prerequisite question feels easy ("everyone knows what a token is"), which makes it the most tempting place to write unsourced material. The rules of `references/research-policy.md` apply in full, and section 5a in particular:

Section 5a is the rule: knowledge supplies the explanation of a mechanism and never a concrete particular, the entry must rest on a source read this run that covers the mechanism it explains, and an illustrative figure must be grammatically hypothetical. What is specific to gap-fill: if no page read covers the prerequisite's mechanism, read one first, and if none can be found, leave the entry out and log it under Open items. **That one read may add a source mid-batch**, even though batch 0 fixed the list: record it in the Sources table with the batch that added it, and name it in the batch's stop-and-report so the user sees the plan changed. The prerequisite is then a gap in the guide, which the user can see, not a paragraph from memory.

### 5. Order prerequisites before first use

Within the part, place each teaching entry before the first entry that uses its term. Where a term is used by an entry in an earlier part, the teaching entry goes in the earlier part, ahead of that use. Where ordering cannot work (two entries each use a term the other teaches, or moving the teacher would break the part's own logic), use a forward reference at the point of first use:

`(see [prefill](#topic-what-is-prefill))`

The link text is the term and the target is the teaching entry's anchor, built by the rule in `references/answer-template.md`. Reordering is always preferred. The linked form is the sanctioned fallback for the unavoidable case: the order check reports it as a warning, not a violation, because the link lets a reader jump to the definition and come back. An early use with no link is still a violation, since it leaves the reader stuck. The link must point at the teaching entry's anchor. The same link form works backward too (`see [token](#topic-what-is-a-token)` to an entry already passed), and the reader should never meet an unexplained term with no pointer to its explanation. Record `Taught at` and `First used at` in the Terms table as `references/manifest-format.md` describes.

### 6. Mark origin in the manifest

Set `Origin` to `gap-fill` in the Questions table for every entry added by steps 3 and 4, and `seed` for the rest. This is how the user later sees what their sources failed to cover. When a gap-fill entry is split, the split row keeps `gap-fill`.

## When gap-fill would overflow the batch

The batch cap in `references/manifest-format.md` counts seed and gap-fill entries together. Suppose the seed answers leave eleven untaught load-bearing terms and the cap leaves room for twelve entries in all, so the seed entries themselves would not fit alongside eleven teachers.

1. Do not exceed the cap, and do not drop terms silently.
2. Rank the untaught terms: first those used in the interview-ready answers, then those carrying a central claim, then the rest.
3. Prerequisites outrank the entries that need them. If a seed entry's teaching entry will not fit, move that seed entry to the next batch instead. A seed answer with an untaught load-bearing term shipped now is worse than the same answer shipped one batch later.
4. Where one entry can honestly teach two closely coupled terms, fold them together rather than writing two thin entries.
5. Log every term not taught this batch under Open items, with the seed entries deferred because of it, so the next batch starts from the list instead of rediscovering it.

The batch then stops at the cap as usual, and the user approves before the next one.

## Before moving on

- Every inventory term is either in the Terms table with a teaching entry at or before its first use, or logged under Open items.
- Every gap-fill entry has a source read this run and covers the mechanism it explains.
- Every gap-fill entry is marked `gap-fill` in the Questions table.
- You re-read the batch's entries against the Terms table and found no use ahead of its teaching entry (a tool, where the host has one, is only a second opinion).
