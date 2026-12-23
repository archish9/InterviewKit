# InterviewKit

InterviewKit holds `interviewkit`, a skill for AI coding assistants such as Claude Code. You tell it the job you are preparing for, and it builds an interview study guide. It can start from articles you give it, from a role alone, or from a prep document you already have. Each answer in the guide teaches the idea first and only then gives you the sentence to say. It also researches before it writes, and it will not state a number, version or date that it did not read in a source. If you add your resume and a job description, it adds a personal half and a map of each requirement to your evidence.

## What the output looks like

This is one answer from a real run on Kafka consumer groups, copied unchanged:

> **Interview-ready answer.** "A topic is Kafka's named, append-only log of records. It is split into partitions, which live on different brokers so the load can spread out. The producer decides which partition a record goes to, usually from the record's key, so all records with the same key stay together and stay in order. The key point I always make is that Kafka only guarantees order inside one partition, not across the topic, so if two events must be processed in order, they need the same key."

That line sits at the end of an entry that first explains topics, partitions and brokers in plain words. Read the whole run, and the manifest that records where it stopped, in [the Kafka consumer groups example](documentation/sample-output/kafka-consumer-groups.md).

## The seven rules

The skill follows these rules and never bends them. [The seven rules](documentation/technical-docs/the-seven-rules.md) quotes each one exactly and says what it costs you.

1. Assume the reader knows nothing: every answer teaches first, then gives the line to say.
2. Keep answers short: a long answer is split into smaller questions.
3. Work through many sources in staged batches, never all in one pass.
4. Teach a term before the answer that uses it.
5. Rewrite an existing prep document to these rules, without overwriting your file unless you explicitly ask for that exact file to be replaced.
6. Research, never guess: a claim without a source is left out or marked unverified.
7. A rewrite keeps what is yours: no invented metrics, no deleted `*add: …*` placeholders, no lost timelines or project details.

## Install in Claude Code in sixty seconds

First clone or download this repository, then, from its root, copy the `skills/interviewkit` folder into your personal skills folder, so that the file ends up at `~/.claude/skills/interviewkit/SKILL.md`:

```bash
mkdir -p ~/.claude/skills
cp -r skills/interviewkit ~/.claude/skills/
```

Then type `/interviewkit`, or just ask for interview prep. If it does not appear, [troubleshooting](documentation/troubleshooting.md) covers it. The [Claude Code page](documentation/claude-code.md) shows the plugin install instead. For other assistants, see the page for yours: [Claude.ai](documentation/claude-web.md), [ChatGPT](documentation/chatgpt-web.md), [Codex](documentation/codex.md) or [Antigravity](documentation/antigravity.md).

## Try it

Paste this into your assistant:

```text
prep me for a Lead GenAI Engineer interview
```

The skill first asks, in one message, for whatever of role, seniority and stack your prompt left out. It then plans the work, and it stops and waits for your approval before it spends any research. If you want the whole walkthrough first, read [getting started](documentation/getting-started.md).

## Documentation map

| Group | Pages |
| --- | --- |
| Start here | [Getting started](documentation/getting-started.md), [prompts you can copy](documentation/prompts.md) |
| Install on your assistant | [Claude Code](documentation/claude-code.md), [Claude.ai](documentation/claude-web.md), [ChatGPT](documentation/chatgpt-web.md), [Codex](documentation/codex.md), [Antigravity](documentation/antigravity.md) |
| Use the skill | [Building a guide](documentation/technical-docs/building-a-guide.md), [rewriting a document](documentation/technical-docs/rewriting-a-document.md), [your resume](documentation/technical-docs/your-resume.md), [a job description](documentation/technical-docs/job-description.md), [inputs and hosts](documentation/technical-docs/inputs-and-hosts.md) |
| Understand the output | [The seven rules](documentation/technical-docs/the-seven-rules.md), [output format](documentation/technical-docs/output-format.md), [batches and resuming](documentation/technical-docs/batches-and-resuming.md), [the manifest](documentation/technical-docs/manifest.md), [limits and safety](documentation/technical-docs/limits-and-safety.md), [troubleshooting](documentation/troubleshooting.md) |
| Real output | [Kafka consumer groups guide](documentation/sample-output/kafka-consumer-groups.md), [its manifest](documentation/sample-output/kafka-consumer-groups.manifest.md) |
| For contributors | [Architecture](documentation/for-contributors/architecture.md), [design decisions](documentation/for-contributors/design-decisions.md), [the conformance checker](documentation/for-contributors/conformance-checker.md), [contributing](documentation/for-contributors/contributing.md) |
| Folder indexes | [Technical docs](documentation/technical-docs/README.md), [for contributors](documentation/for-contributors/README.md) |
| Index | [The documentation index](documentation/README.md), with a suggested reading order |

## Honest limits

- It leaves out what it cannot source. Expect gaps and "unverified" notes, which are a to-do list for you.
- Without a resume, you get the subject parts only. The personal half needs your resume.
- It will not invent your history. Where only you know the answer, such as how a figure was measured, it leaves an `*add: …*` placeholder.
- A large job takes several turns. It stops after every batch and waits for you.

[Limits and safety](documentation/technical-docs/limits-and-safety.md) lists everything the skill refuses to do, and why.

## Repository layout

```text
skills/interviewkit/   the skill: SKILL.md and its references/ folder
documentation/           these pages, with real output under sample-output/
tests/conformance/       the checker that tests a guide against the rules
tests/docs/              tests that keep these pages honest
LICENSE                  MIT
```

## Licence

MIT. See [LICENSE](LICENSE).
