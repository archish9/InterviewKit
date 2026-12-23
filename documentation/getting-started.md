# Getting started

This page is an illustration, not a transcript. It walks through one run of the `interviewkit` skill from install to the second batch, so you can learn the rhythm: ask, plan, stop, build a batch, stop, `continue`. The loop of batches and stops is what the skill really does. The conversation is composed for this page, and no recorded run matches it. The question step in particular was never observed. The only output from a real run is [the Kafka consumer groups example](sample-output/kafka-consumer-groups.md). It is real, but it is batch 1 of a planned 2. The skill always stops after each batch to wait for you, and that run stopped there, so you see only the first. That run was also limited in other ways: it could not ask questions, so it asked nothing and recorded its role and seniority as `assumed`, and its approval of the batch 0 plan was assumed rather than given. This walkthrough shows both batches and asks the question, so it differs from the example at the start and again where it carries on past the example's stop. Neither is wrong.

The subject is the same as in the example, Kafka consumer groups, so you can read the two side by side. Every other page in this documentation assumes the rhythm you see here.

## Step 1: Install the skill on one host

Copy the whole `interviewkit` folder, with its `references/` folder, to where your host looks for skills. On Claude Code, for example, that is `~/.claude/skills/interviewkit/`. Each assistant has its own page with the steps: [Claude Code](claude-code.md), [Claude.ai](claude-web.md), [ChatGPT](chatgpt-web.md), [Codex](codex.md) and [Antigravity](antigravity.md). Install the folder, never `SKILL.md` alone.

## Step 2: Send the first prompt

You ask in plain words. This is the "subject with no sources" prompt from [the prompt book](prompts.md), which has more to copy from:

```text
Prep me for a mid-level data engineer interview. I want to learn
Kafka consumer groups. I have no sources, so please find them.
```

A subject alone is enough to start. You gave no sources, so batch 0 will find them.

## Step 3: Answer the questions it asks back

Your prompt named a role (data engineer) and a seniority (mid-level), but no stack. The skill does not guess what is absent. Before it plans anything, it asks for whatever is missing, in one message. Here that is only the stack. In this illustration it might read:

> Before I plan, I need one thing you haven't told me: the stack the guide must cover. Which is it?

You might reply:

```text
Apache Kafka with a Java client.
```

Had you left out the role or the seniority too, the same message would ask for those as well.

If the host cannot ask you anything, the skill either stops or states each assumption in its report and records it in the manifest marked `assumed`. That is what happened in the real example, which is why its manifest shows the role and seniority as `assumed`. Because your reply here supplies the stack, nothing in this walkthrough is `assumed`. See [troubleshooting](troubleshooting.md) if a run does not behave this way.

## Step 4: Batch 0 plans, then stops for your approval

The skill first states the mode it chose in one line, for example "Mode: build a new guide from a subject." Then it runs batch 0. Batch 0 only plans. It writes no entries, and it stops for your approval before any research is spent.

Because you gave no sources, it searches and proposes a list drawn only from results it saw in this run, with the sources grouped into batches. For this subject, the plan might group the sources into two batches. The example's manifest plans a first batch on foundations and rebalancing and a second on the newer rebalance protocol, offsets and delivery. Take that as a shape, not a count. It also creates the manifest, with the planned batches listed.

Then it stops and waits. Nothing further happens until you approve. You can reply `continue`, or ask for changes to the plan. See [batches and resuming](technical-docs/batches-and-resuming.md) for why it stops and how large a batch is.

## Step 5: Batch 1 builds the first entries

You reply `continue`. Batch 1 resumes from the manifest, fetches its pages and reads them, drafts entries, teaches the terms the entries rely on, puts the entries in order so each term is taught before it is used, checks its own work, writes the entries into the guide, and updates the manifest.

If a page fails to load, or a claim cannot be sourced, the batch does not fill the gap from memory. It reports the problem instead. See [limits and safety](technical-docs/limits-and-safety.md).

The result in the real example is ten entries, from "What are a Kafka topic and a partition?" to the new consumer rebalance protocol. Open [the example](sample-output/kafka-consumer-groups.md) to see what an entry looks like, or read [output format](technical-docs/output-format.md) for how an entry is built.

## Step 6: The stop, and `continue`

When batch 1 finishes, it stops and reports. The report says what was added, any source it had to add mid-batch to teach a missing prerequisite, what is still open, and how to go on. In this illustration, the last line might read:

> Say `continue` for batch 2.

The skill never starts the next batch unasked. You read what it wrote, then reply:

```text
continue
```

Batch 2 reads the manifest, not the whole guide, finds where batch 1 stopped, and picks up there. It writes the next entries, then updates the manifest and stops again. What those entries cover is illustrative here. The example's manifest plans batch 2 as the rebalancing entries drawn from the newer protocol's proposal, plus offsets and delivery, and lists commits, at-least-once delivery, `auto.offset.reset` and lag among the terms still to teach. The example is where the real run ended, at the stop after batch 1, and it shows its manifest in that state: batch 1 `awaiting approval`, batch 2 `planned`.

## Step 7: Where the files land

Two files come out of a run, saved side by side:

- The guide, for example `kafka-consumer-groups.md`. This is the study document, and each batch adds entries to it.
- Its manifest, `kafka-consumer-groups.manifest.md`. This is the skill's memory of what is done and where to resume. See [the manifest](technical-docs/manifest.md) for what it holds, and the [shipped example manifest](sample-output/kafka-consumer-groups.manifest.md).

The manifest's Run header has an `output path` field, which records where the guide is written. If your host cannot write files, the skill emits the manifest in its reply at the end of each batch, and you paste it back to resume. See [the manifest](technical-docs/manifest.md). Keep both files together. To pick a run up in a fresh session, give the skill both and say `continue`.

## Where to go next

- To build from your own sources, or watch a whole build in detail, read [building a guide](technical-docs/building-a-guide.md).
- To copy a prompt for your situation, use [the prompt book](prompts.md).
