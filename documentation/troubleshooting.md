# When something goes wrong

Each entry gives a symptom, the likely cause and what to do. Where the skill's own files say what it does, this page repeats it. Where this page suggests something the skill's files do not state, it says "you can try".

## The skill does not trigger

- **Cause.** The skill is not installed where your tool looks, only part of the folder was installed, or, on a host that has a switch for the skill, the switch is off. The skill is the whole `interviewkit` folder, `SKILL.md` plus its `references/` folder. `SKILL.md` alone is not enough.
- **Fix.** Check the install steps on the page for your assistant: [Claude Code](claude-code.md), [Claude.ai](claude-web.md), [ChatGPT](chatgpt-web.md), [Codex](codex.md) or [Antigravity](antigravity.md). Hosts change their layouts, and each page links to the host's own documentation. Where a host offers it, start the skill by name, as its page describes. Where there is a switch for the skill, check it is on. You can try asking for interview prep in plain words, since the skill's description is what matches your request. The install notes say a matching request can trigger the skill on every host they list.

## The tool cannot fetch pages

- **Cause.** The tool has no way to read a URL.
- **What the skill does.** It tries a search that returns real page text, then a helper that can fetch, then asks you to paste the page. It never writes from a URL's name. See [what you can hand the skill](technical-docs/inputs-and-hosts.md).
- **Fix.** Paste the page text when it asks.

## The tool cannot write files

- **What you will see.** The guide appears in the reply, and the manifest is printed in full at the end of every batch.
- **Fix.** You can try saving each manifest yourself, since the skill only prints it. To resume, paste it back and say `continue`. Without it, a resume starts the plan over. See [the manifest](technical-docs/manifest.md).

## Reference files are not being read

- **What it looks like.** A reply that ignores the entry format, cites no reference, or says it cannot open files.
- **Cause.** The tool may not load the files in `references/`. The installation notes could not confirm on-demand loading in a live session for one host.
- **Fix.** Follow the fallback under "If it does not start" on [the Claude.ai page](claude-web.md): paste the seven rules and the entry format section directly into the start of the conversation. That is enough for correct entries, but the skill then lacks the manifest, research, gap-fill, rewrite, resume and job description procedures, so keep each batch small.

## A source returns 403 or times out

- **What the skill does.** A page can return 403, sit behind a paywall, need a browser to render, or be a dead link. The skill looks for the same material elsewhere, such as an official copy or the documentation it summarises. If it finds one, it reads and cites that, and records both the failed page and the replacement. If not, it leaves the claim out and lists the failure as an open item.
- **Fix.** Check the open items in the manifest. You can paste the page text or supply another source.

## A batch produced nothing

- **Cause.** There are two. The first batch, batch 0, only plans and writes no entries by design: it proposes the batches and waits for your approval. Or every source in a later batch failed, so that batch writes no entries by design, reports what failed and why, and stops.
- **Fix.** If it was batch 0, approve the plan and say `continue`. If sources failed, read the failure list, then supply other sources, paste text, or drop the topic. See [what the skill refuses to do](technical-docs/limits-and-safety.md) and [batches and resuming](technical-docs/batches-and-resuming.md).

## A fresh session has lost the run

- **Cause.** A new session does not remember the old one. The manifest is the skill's memory.
- **Fix.** Give the new session both the guide and its manifest, which is saved beside the guide, then say `continue`. If your tool cannot keep files, paste in the manifest the skill printed. See [batches and resuming](technical-docs/batches-and-resuming.md).

## The guide used a term before teaching it

- **Cause.** Using a term before its teaching entry is a defect under the fourth of [the seven rules](technical-docs/the-seven-rules.md).
- **Fix.** You can try naming the term and the entry that uses it, and asking the skill to teach it first. The skill's files do not spell out this exact request, so treat it as a suggestion.

## The tool never asked for role or stack

- **Cause.** The plain one: you already gave all three, so there was nothing to ask. Otherwise, if your tool cannot ask questions, the skill is meant to state each assumption in its report and mark it `assumed` in the manifest's Run header, or stop.
- **Fix.** Look in the manifest's Run header for `assumed` values. If any are wrong, you can try telling the skill the right role, seniority and stack before the next batch. The skill's files do not describe this correction, so treat it as a suggestion. A tool that could ask but never asked is not following the skill, so you can try restating the three values yourself at the start.

## Still stuck

Check [the output format](technical-docs/output-format.md) for what an entry should look like, and compare.
