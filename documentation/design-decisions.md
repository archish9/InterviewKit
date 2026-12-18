# Why the skill is built this way

This page is for contributors. It gives the reasons behind the skill's main choices, so that when you change something you can tell whether your change fits. It does not repeat how the pieces work. For that, see [how the skill is built](architecture.md), [the seven rules](the-seven-rules.md) and [the conformance checker](conformance-checker.md).

The design notes the skill was built from are not published with this repository. The reasons below are restated here so you do not need them.

## What the skill is for

The skill exists to get a reader ready for a job interview. The reader may be meeting the subject for the first time. So the guide is a teaching path, not a reference: it explains an idea in plain words before it gives the line to say. A page that is correct, complete and dense, but teaches nothing, counts as a failure even if it runs without error.

Two other failures count just as much. One is a fabricated fact, because the reader may say it aloud in an interview and a wrong claim is worse than a gap. The other is damage to the reader's own words when a document is rewritten, because that loss cannot be undone. Most of the choices below follow from these three.

## Why seven rules

Rules one to six state what the owner of the project asked for: teach from zero, keep answers short, work in stages, teach prerequisite terms first, support rewriting, and research instead of guessing. Rule seven was derived instead, from reading the hand-written guides the skill is meant to match, which hold the reader's real timeline, real project details and deliberate `*add: …*` placeholders for facts only the reader can supply. A rewrite that drops any of these cannot be repaired, so the skill states it as its own rule.

The rules are a short list because the router has to keep them in mind all the time. A contributor change that adds an eighth rule has a cost: every rule is something the skill must check by reading its own output, and the [seven rules page](the-seven-rules.md) and its test quote the list word for word. Before adding a rule, ask whether it belongs in a reference file instead, where it is read only when it applies.

## Why staged batches and not one pass

Source material is large. The hand-written guides the skill was calibrated against run to thousands of lines, and a finished guide can pass 5,000. Reading every source and writing every entry in a single pass would overload what the host can hold in mind across a long build.

So a build is split into batches, each with a cap on how much it takes in. The skill also stops after every batch with a report and a line telling you how to continue, and it never starts the next batch on its own. You stay in control of the run and can approve, redirect or stop.

Staging only works if the next batch knows what the last one did. That is the job of the manifest, a small file beside the guide. A resuming batch reads the manifest and never rereads the guide, which is too long to read each time. Without the manifest, a later batch would ask again what an earlier one had already settled. The manifest is plain markdown rather than a data file so that any host can edit it without a parser. The caps themselves, and the loop, are owned by [batches and resuming](batches-and-resuming.md).

## Why a batch fails closed

When a page cannot be fetched, or a claim cannot be traced to something read in this run, the skill leaves the claim out and records the failure under Open items. It does not fill the gap from memory, however sure it feels.

This is rule six applied to a bad day. A guide that teaches a confident falsehood is worse than a guide with a hole in it, because the reader trusts it. The same reasoning covers the extreme case: if every source in a batch failed, the batch writes no entries at all, reports what failed, and stops. It does not borrow the next batch's sources to look finished. You then decide whether to supply other sources, paste the text, or drop the topic.

Knowledge is allowed to explain how something works. It is never allowed to supply a number, a name, a version, a default, a limit, a date or the behaviour of a named product. Those need a link to a page read in this run. If you change the research rules, keep that line where it is.

## Why a router and reference files

The first option was one long `SKILL.md` that held everything. It would copy easily, but it would sit in the host's context in full on every run, the instructions for building and for rewriting would be tangled together, and the long worked example of an entry would compete with the workflow for attention. Instructions that long get partly ignored.

So `SKILL.md` is a short router, and each detail lives in one reference file that is opened only at the step that needs it. The two heaviest pieces, the answer template and the research policy, are each needed at one step and nowhere else, so they split cleanly. The cost is more files that must agree with each other. That is why each detail has one owner and the other files point to it, and why the skill is told to open a reference rather than restate it from memory. [Contributing](contributing.md) turns this into practical rules for your changes.

## Why no checker ships with the skill

The skill has to run on hosts with different tools, and some of them have no shell or no way to run Python. So everything the skill asks for has to be possible by reading and writing plain markdown. A pipeline of scripts would have needed a markdown-only path as well, which means two paths for one job.

The skill's checks are therefore reading checks, and the Self-check section says a tool is never required. A checker does exist, but it lives in `tests/conformance/` as development tooling. It is not copied into the skill folder, because a second copy would drift away from the tests that keep the first one honest. A host that has both a shell and the checker can use it as a faster route. A host without it loses only speed.

## How the entry format was calibrated

The entry format was checked against two large hand-written interview guides. They are not in this repository, and this page says nothing about what is in them. What matters here is what the check taught the team about the checker and the format:

- **The checker's parser saw a fraction of the entries.** The first version matched only one of three heading forms, and so found 77 of the 214 entries in the larger guide. The fix was to accept all three forms.
- **Some checks had to be softer than first planned.** About half of the entries in the larger guide had a middle made of plain paragraphs and tables rather than bold-headed blocks, and some had optional blocks after the closing answer. Treating either as an error would have flagged most of a guide that was otherwise sound, so both became warnings. Only an empty middle is a violation.
- **The citation gate had to be taught what is not a claim.** Early versions flagged bare decimals such as a learning rate or a worked-example figure. The gate now flags named versions like a product name followed by a version, and dated facts, not arithmetic.
- **The gate stays noisy on purpose.** Roughly half its hits on the real guides were illustrative figures inside worked examples. It exists to surface candidates for a reviewer to judge. Do not rewrite a worked example to get past it, and do not add a link you did not read.

The parser and citation-gate fixes are pinned by tests in `tests/conformance/`, so a change that brings the old behaviour back will fail. If you tune the checker, read [the conformance checker page](conformance-checker.md) first for what each check can and cannot see.
