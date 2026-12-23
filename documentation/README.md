# Documentation index

Every page about the `interviewkit` skill is listed here, with the question it answers. Two reading orders follow the list.

## Start here

- [Getting started](getting-started.md): what does one run look like, from install to the second batch?
- [Claude Code](claude-code.md), [Claude.ai](claude-web.md), [ChatGPT](chatgpt-web.md), [Codex](codex.md), [Antigravity](antigravity.md): how do I install InterviewKit on my assistant, and how do I start it?
- [Prompts](prompts.md): what can I paste to start a run?

## Use the skill

- [Building a guide](technical-docs/building-a-guide.md): how does a guide get built from sources or a role?
- [Rewriting a document](technical-docs/rewriting-a-document.md): how do I improve a prep document I already have, without losing it?
- [Your resume](technical-docs/your-resume.md): what does a resume add, and what will the skill never invent?
- [A job description](technical-docs/job-description.md): how do I see my resume set against a job's requirements?
- [Inputs and hosts](technical-docs/inputs-and-hosts.md): what can I hand the skill, and what does my tool need to read it?

## Understand the output

- [The seven rules](technical-docs/the-seven-rules.md): what rules does the skill never bend, and what do they cost me?
- [Output format](technical-docs/output-format.md): what does a finished guide contain?
- [Batches and resuming](technical-docs/batches-and-resuming.md): why does it stop, and how do I continue?
- [The manifest](technical-docs/manifest.md): how does a batch remember the previous ones?
- [Limits and safety](technical-docs/limits-and-safety.md): what will the skill refuse to do?
- [Troubleshooting](troubleshooting.md): what do I do when something goes wrong?

## Folder indexes

- [Technical docs](technical-docs/README.md): how does InterviewKit work in detail?
- [For contributors](for-contributors/README.md): where do I start if I want to change it?

## Real output

- [Kafka consumer groups guide](sample-output/kafka-consumer-groups.md): what does a real batch look like?
- [Its manifest](sample-output/kafka-consumer-groups.manifest.md): what does the record of that run look like?

## For contributors

- [Architecture](for-contributors/architecture.md): how do the skill's files fit together?
- [Design decisions](for-contributors/design-decisions.md): why is the skill built this way?
- [The conformance checker](for-contributors/conformance-checker.md): how do I test a guide against the rules?
- [Contributing](for-contributors/contributing.md): how do I change the skill or these pages without breaking either?

## Reading order for a first-time user

1. The page for your assistant ([Claude Code](claude-code.md), [Claude.ai](claude-web.md), [ChatGPT](chatgpt-web.md), [Codex](codex.md) or [Antigravity](antigravity.md)), to get the skill running.
2. [Getting started](getting-started.md), to see the rhythm of a run.
3. [The seven rules](technical-docs/the-seven-rules.md), to know what to expect.
4. [Building a guide](technical-docs/building-a-guide.md) or [rewriting a document](technical-docs/rewriting-a-document.md), whichever fits you.
5. [Batches and resuming](technical-docs/batches-and-resuming.md), so the stops are not a surprise.
6. [Troubleshooting](troubleshooting.md), when you need it.

## Reading order for a contributor

1. [Architecture](for-contributors/architecture.md), to see how the files fit together.
2. [Design decisions](for-contributors/design-decisions.md), to learn why.
3. [The seven rules](technical-docs/the-seven-rules.md) and [output format](technical-docs/output-format.md), the contract the skill keeps.
4. [The conformance checker](for-contributors/conformance-checker.md), the tool that tests it.
5. [Contributing](for-contributors/contributing.md), before you change anything.

Back to the [project README](../README.md).
