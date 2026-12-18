# Getting started

This page is an illustration, not a transcript. It walks through one run of the `interview-prep` skill from install to the second batch, so you can learn the rhythm: ask, plan, stop, build a batch, stop, `continue`. The shape of the run is faithful to what the skill does, but the conversation is composed for this page, and no recorded run matches it word for word. The only output from a real run is [the Kafka consumer groups example](examples/kafka-consumer-groups.md). It is real, but it stops after batch 1 of a planned 2, because that run could not ask questions, had its approval assumed, and went no further. This walkthrough shows both batches, so the two will differ where the walkthrough carries on past the point where the example stops.

The subject is the same as in the example, Kafka consumer groups, so you can read the two side by side. Every other page in this documentation assumes the rhythm you see here.

## Step 1: Install the skill on one host

Copy the whole `interview-prep` folder, with its `references/` folder, to where your host looks for skills. On Claude Code, for example, that is `~/.claude/skills/interview-prep/`. Every other host has its own location, and [installation](installation.md) lists them all. Install the folder, never `SKILL.md` alone.

## Step 2: Send the first prompt

You ask in plain words. This is the "subject with no sources" prompt from [the prompt book](prompts.md), which has more to copy from:

```text
Prep me for a mid-level data engineer interview. I want to learn
Kafka consumer groups. I have no sources, so please find them.
```

A subject alone is enough to start. You gave no sources, so batch 0 will find them.

## Step 3: Answer the questions it asks back

You left out your role, seniority and stack, and the skill does not guess them. Before it plans anything, it asks for whatever is missing, all in one message. In this illustration it might read:

> Before I plan, I need three things you haven't told me: the role you are interviewing for, your seniority, and the stack the guide must cover. Which are they?

You might reply:

```text
Backend engineer, mid-to-senior, Apache Kafka with a Java client.
```

If the host cannot ask you anything, the skill either stops or states each assumption in its report and records it in the manifest marked `assumed`. That is what happened in the real example, which is why its manifest shows the role and seniority as `assumed`. See [troubleshooting](troubleshooting.md) if a run does not behave this way.

## Step 4: Batch 0 plans, then stops for your approval

The skill first states the mode it chose in one line, for example "Mode: build a new guide from a subject." Then it runs batch 0. Batch 0 only plans. It writes no entries and spends no research on reading pages.

Because you gave no sources, it searches and proposes a list drawn only from results it saw in this run, with the sources grouped into batches. For this subject, the plan might put six pages into two batches: the first covering foundations and rebalancing, the second covering the newer rebalance protocol and delivery guarantees. It also creates the manifest, with the planned batches listed.

Then it stops and waits. Nothing further happens until you approve. You can reply `continue`, or ask for changes, such as dropping a source. See [batches and resuming](batches-and-resuming.md) for why it stops and how large a batch is.

## Step 5: Batch 1 builds the first entries

You reply `continue`. Batch 1 resumes from the manifest, fetches its pages and reads them, drafts entries, teaches the terms the entries rely on, puts the entries in order so each term is taught before it is used, checks its own work, writes the entries into the guide, and updates the manifest.

If a page fails to load, or a claim cannot be sourced, the batch does not fill the gap from memory. It reports the problem instead. See [limits and safety](limits-and-safety.md).

The result in the real example is ten entries, from "What are a Kafka topic and a partition?" to the new consumer rebalance protocol. Open [the example](examples/kafka-consumer-groups.md) to see what an entry looks like, or read [output format](output-format.md) for how an entry is built.

## Step 6: The stop, and `continue`

When batch 1 finishes, it stops and reports. The report says what was added, any source it had to add mid-batch to teach a missing prerequisite, what is still open, and how to go on. In this illustration, the last line might read:

> Say `continue` for batch 2.

The skill never starts the next batch unasked. You read what it wrote, then reply:

```text
continue
```

Batch 2 reads the manifest, not the whole guide, finds where batch 1 stopped, and picks up there. It writes the remaining entries, here those on offsets and delivery, then updates the manifest and stops again. The example is where the real run ended, at the stop after batch 1, and it shows its manifest in that state: batch 1 `awaiting approval`, batch 2 `planned`.

## Step 7: Where the files land

Two files come out of a run, saved side by side:

- The guide, for example `kafka-consumer-groups.md`. This is the study document, and each batch adds entries to it.
- Its manifest, `kafka-consumer-groups.manifest.md`. This is the skill's memory of what is done and where to resume. See [the manifest](manifest.md) for what it holds, and the [shipped example manifest](examples/kafka-consumer-groups.manifest.md).

The manifest's Run header has an `output path` field, which records where the guide is written. Keep both files together. To pick a run up in a fresh session, give the skill both and say `continue`.

## Where to go next

- To build from your own sources, or watch a whole build in detail, read [building a guide](building-a-guide.md).
- To copy a prompt for your situation, use [the prompt book](prompts.md).
