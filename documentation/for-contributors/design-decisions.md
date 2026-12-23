# Why the skill is built this way

This page is for contributors. It gives the reasons behind the skill's main choices, so that when you change something you can tell whether your change fits. It does not repeat how the pieces work. For that, see [how the skill is built](architecture.md), [the seven rules](../technical-docs/the-seven-rules.md) and [the conformance checker](conformance-checker.md).

The design notes the skill was built from are not published with this repository. The reasons below are restated here so you do not need them.

## What the skill is for

The skill exists to get a reader ready for a job interview. The reader may be meeting the subject for the first time. So the guide is a teaching path, not a reference: it explains an idea in plain words before it gives the line to say. A page that is correct, complete and dense, but teaches nothing, counts as a failure even if it runs without error.

Two other failures count just as much. One is a fabricated fact, because the reader may say it aloud in an interview and a wrong claim is worse than a gap. The other is damage to the reader's own words when a document is rewritten, because that loss cannot be undone. Most of the choices below follow from these three.

## Why seven rules

Rules one to six state what the owner of the project asked for: teach from zero, keep answers short, work in stages, teach prerequisite terms first, support rewriting, and research instead of guessing. Rule seven was derived from reading existing guides. It exists because a rewrite that drops a reader's own content cannot be undone; [rewriting a document](../technical-docs/rewriting-a-document.md) explains what is preserved. [The seven rules page](../technical-docs/the-seven-rules.md) quotes the rule as the skill states it.

## Why staged batches and not one pass

Source material is large. The hand-written guides the skill was calibrated against run to thousands of lines, and a finished guide can pass 5,000. Reading every source and writing every entry in a single pass would overload what the host can hold in mind across a long build.

So a build is split into batches, each with a cap on how much it takes in. The skill also stops after every batch with a report and a line telling you how to continue, and it never starts the next batch on its own.

Staging only works if the next batch knows what the last one did. That is the job of the manifest, a small file beside the guide. A resuming batch reads the manifest and never rereads the guide, which is too long to read each time. Without the manifest, a later batch would ask again what an earlier one had already settled. The manifest is plain markdown rather than a data file so that any host can edit it without a parser. The caps themselves, and the loop, are owned by [batches and resuming](../technical-docs/batches-and-resuming.md).

## Why a batch fails closed

When a page cannot be fetched, or a claim cannot be traced to something read in this run, the skill leaves the claim out and records the failure under Open items. It does not fill the gap from memory, however sure it feels.

This is rule six applied to a bad day. A guide that teaches a confident falsehood is worse than a guide with a hole in it, because the reader trusts it. The same reasoning covers the extreme case: if every source in a batch failed, the batch writes no entries at all, reports what failed, and stops. It does not borrow the next batch's sources to look finished. You then decide whether to supply other sources, paste the text, or drop the topic.

What knowledge may and may not supply is set out in [the research policy](../../skills/interviewkit/references/research-policy.md), in the section titled "What knowledge may supply". Read it before you change the research rules.

## Why a router and reference files

The first option was one long `SKILL.md` that held everything. It would copy easily, but it would sit in the host's context in full on every run, the instructions for building and for rewriting would be tangled together, and the long worked example of an entry would compete with the workflow for attention. Instructions that long get partly ignored.

So `SKILL.md` is a short router, and each detail lives in one reference file that is opened only at the step that needs it. The two heaviest pieces, the answer template and the research policy, are each needed at one step and nowhere else, so they split cleanly. The cost is more files that must agree with each other. That is why each detail has one owner and the other files point to it, and why the skill is told to open a reference rather than restate it from memory. [Contributing](contributing.md) turns this into practical rules for your changes.

## Why no checker ships with the skill

The skill has to run on hosts with different tools, and some of them have no shell or no way to run Python. So everything the skill asks for has to be possible by reading and writing plain markdown. A script-driven pipeline was rejected for the same reason. The skill's checks are therefore reading checks, and the Self-check section says a tool is never required. A checker does exist, but it lives in `tests/conformance/` as development tooling. Shipping it inside the skill would contradict the markdown-only design and add a second source of truth, because a second copy would drift away from the tests that keep the first one honest. A host that has both a shell and the checker can use it as a faster route. A host without it loses only speed.

## How the entry format was calibrated

The entry format was checked against two large hand-written interview guides. They are not in this repository, and this page says nothing about what is in them. What matters here is what the check taught the team about the checker and the format:

- **The checker's parser saw a fraction of the entries.** The first version matched only one of three heading forms, and so found 77 of the 214 entries in the larger guide. The fix was to accept all three forms.
- **Two checks became warnings.** The check for a bold-headed middle could not describe the guides, because about half of the larger guide's well-formed entries have an unlabelled middle. Optional blocks after the closing answer are deliberate in the guides, not mistakes. So both are warnings, and only an empty middle is a violation.
- **The citation gate had to be taught what is not a claim.** Early versions flagged bare decimals such as a learning rate or a worked-example figure. The gate now flags named versions like a product name followed by a version, and dated facts, not arithmetic.
- **The gate stays noisy on purpose.** Roughly half its hits on the real guides were illustrative figures inside worked examples. It exists to surface candidates for a reviewer to judge. Do not rewrite a worked example to get past it, and do not add a link you did not read.

The parser and citation-gate fixes are pinned by tests in `tests/conformance/`, so a change that brings the old behaviour back will fail. If you tune the checker, read [the conformance checker page](conformance-checker.md) first for what each check can and cannot see.
