# How the skill is built

This page is for contributors and curious readers. You do not need it to use the skill. If you only want a guide, start with [building a guide](../technical-docs/building-a-guide.md).

The skill is a folder of plain markdown files. There is no code in it and nothing to compile. Your AI host reads the files, and the instructions in them are the whole product.

## One router and eight references

The folder has a short router, [`SKILL.md`](../../skills/interviewkit/SKILL.md), and eight reference files in its `references/` folder. The router is the only file the host loads up front. It holds what must always be in mind: the seven rules, how to pick a mode, the list of capabilities, the batch loop and the self-check. It does not hold the detail. For that it points at a reference, in a table at the bottom, and the skill opens a reference only at the step that needs it.

Each detail has one home, and the other files point to it instead of repeating it.

| Reference | What it owns |
| --- | --- |
| `references/answer-template.md` | How one entry is written: block order, anchors, length limits, splitting, the index and the document scaffolding. |
| `references/manifest-format.md` | The manifest: its six sections, the column order of each table, and the batch lifecycle. |
| `references/research-policy.md` | How the skill finds and reads sources, the citation gate, and what happens when a fetch fails. |
| `references/gap-fill.md` | Listing the terms an answer relies on, deciding which to teach, and putting them before first use. |
| `references/rewrite-mode.md` | Rewriting an existing document: what is kept word for word, where output goes, and checking the result. |
| `references/part-a-resume.md` | Building the personal half from a resume, spotting red flags, and never inventing a fact. |
| `references/jd-mapping.md` | Mapping job description requirements to resume evidence, with honest gaps and bridge lines. |
| `references/install.md` | Where to put the skill on each host and how to start it. |

The five host pages explain the last one from the reader's side: [Claude Code](../claude-code.md), [Claude.ai](../claude-web.md), [ChatGPT](../chatgpt-web.md), [Codex](../codex.md) and [Antigravity](../antigravity.md).

## Markdown only

Nothing in the skill runs. A host that can read files can use it, and so can a host that can only read what you paste. Any check the skill asks for is a check you do by reading your own output. The skill's Self-check section says so directly: a tool is never required.

## Capabilities, not tool names

Hosts name their tools differently, so the skill never does. The router lists six intents and tells the skill to use whatever the host offers for each:

- fetch a page
- search the web
- read a file
- extract a PDF
- write a file
- ask the user

For each one it says what to do when the host has nothing for it. If it cannot fetch a page, it records the source as failed instead of writing from the URL's name. If it cannot search, it asks you for sources. If it cannot write files, it puts the content in its reply in the same structure. [Inputs and hosts](../technical-docs/inputs-and-hosts.md) covers this from the user's side.

A test pins this rule. `tests/conformance/test_skill_md.py` fails if the router names a particular host's tool, such as `WebFetch`, `WebSearch` or `mcp__`, or mentions `pytest`, `check_doc`, a `tests/` path or a `../` path. That last group matters as much as the first: the skill must not depend on anything outside its own folder.

## The batch loop

A guide is built in staged batches, so no single pass has to hold all the sources in mind. The caps are in [the seven rules](../technical-docs/the-seven-rules.md) and the step-by-step account is in [batches and resuming](../technical-docs/batches-and-resuming.md). What matters architecturally is the memory between batches.

The skill does not remember earlier batches by rereading the guide, which can run past thousands of lines. It writes a manifest, a small markdown file beside the guide, and the next batch reads only that. The manifest records the sources and their status, every question and its anchor, every taught term, each batch and the position to resume from, and the open items. Batch 0 creates it and writes no entries. Every batch ends by updating it, then stops and waits. If a host cannot keep files, the skill prints the manifest at the end of each batch and asks you to paste it back. [The manifest page](../technical-docs/manifest.md) shows one.

## Where each rule is enforced

The rules are enforced in two ways, and the second is optional and covers only some of them.

1. **By the instructions.** The router states each rule, and the reference that owns the detail says how to do it. The skill checks its own output by reading, using the Self-check list.
2. **By the checker, where a rule can be checked mechanically.** The [conformance checker](conformance-checker.md) is a separate development tool that is not part of the skill. It covers what a program can see.

| Rule | Where the checker helps | What only a read can catch |
| --- | --- | --- |
| Assume zero knowledge | Entry shape: opening block, closing block, a non-empty middle. | Whether the explanation actually teaches. |
| Answers stay short | Answer length ceilings. | Whether a split reads naturally. |
| Staged batches | Only the fail-closed half: a batch whose sources all failed must have written no entries. Nothing checks the batch cap. | Whether each batch stayed within the cap. |
| Terms before use | Order of use against the manifest's Terms table. | Terms nobody listed in that table. |
| Rewrite mode | None. Nothing checks that your file is left unoverwritten or that personal sections are left alone. | All of it: read only. |
| Research, never guess | A version, price, percentage or year with no link nearby. | Whether the link really says what the entry claims, and any unlinked claim that is not one of those kinds. |
| Rewrite preserves personal content | Lost or invented placeholders, dates and numbers, when you give the checker the original. | A figure moved to the wrong entry, reworded scripts. |

The checker has no test for the first rule's teaching quality, and none for rewrite mode's rules about overwriting your file and leaving personal sections alone. Those rest on the instructions and on your own read.

## How the repository is arranged

- `skills/interviewkit/` is the skill itself. People who copy it by hand, and the zip uploads, install this folder. People who install the plugin on Claude Code or Codex install the repository root as a plugin, which carries this folder.
- `.claude-plugin/` holds the Claude plugin and marketplace files.
- `.codex-plugin/` holds the Codex plugin file.
- `.agents/plugins/` holds the Codex marketplace file.
- `scripts/build_zips.py` builds the two upload zips into `dist/`.
- `tests/plugin/` holds tests for the plugin files and the zip builder. Its `skill_releases.json` records a fingerprint of the skill for each plugin version, so a skill change without a new version fails the tests (see [releasing a change](contributing.md#releasing-a-change)).
- `tests/conformance/` holds the checker and the tests that pin the skill's format.
- `tests/docs/` holds tests for these documentation pages.
- `documentation/` is this documentation.
