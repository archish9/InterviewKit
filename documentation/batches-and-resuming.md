# Batches and resuming

The `interview-prep` skill does not write a whole guide in one go. It works in batches, and it stops after each one so you can look at what it wrote. This page explains why, how you approve each stop, and what happens when something goes wrong.

## Why it stops

This is the third of [the seven rules](the-seven-rules.md): never read everything and write everything in one pass. A guide built that way would be hard for you to check and easy to get wrong. Stopping after each batch lets you read a small amount, say what you think, and decide whether to go on.

## The size of a batch

A batch is at most 4 sources or 12 new entries, whichever comes first. The cap beats section boundaries, so one part of a guide can be spread over several batches.

When you rewrite an existing prep document instead, the unit is the existing document's entries, taken in order, at most 12 per batch.

## Batch 0 plans and writes no entries

The first batch is numbered 0. It only plans, and it writes no entries.

- If you gave it sources, it groups them into batches and proposes an order.
- If you gave it no sources, it searches, proposes a list drawn only from results it saw in this run, and groups that list. If the host cannot search, it asks you for sources instead of proposing any.

It then stops and waits for your approval before any research is spent. It also creates the manifest here, with the planned batches listed. See [the manifest](manifest.md).

## How to approve, and the word continue

Your instruction to go on is the approval. When the skill stops, it ends its report with a line such as "Say `continue` for batch 3 (sources 9-12)." The word to say is `continue`. The skill never starts the next batch unless you ask.

Each report tells you what was added, any source added during the batch to teach a missing basic term, anything left open, and the resume line.

## What each later batch does

1. It resumes from the manifest.
2. It fetches and reads that batch's sources.
3. It drafts entries in the [output format](output-format.md).
4. It finds the terms a reader would need and teaches the important ones.
5. It orders the entries so each term is taught before it is used.
6. It checks its own work by reading it.
7. It inserts the entries before the guide's closing frame and updates the index, glossary, definitions and Sources list.
8. It updates the manifest, one entry at a time as each lands.
9. It stops and reports.

## Resuming in a fresh session or on another machine

The manifest is the skill's memory, and it is the only thing a resuming batch reads. The skill never reads the whole guide to find out what is done, because a finished guide can run past 5,000 lines.

The skill reads the manifest to learn where it is, and it writes new entries into the guide, so it needs the guide to write into. So to resume, in a new session or on another machine, give the skill both files: the guide and its manifest. The manifest is saved beside the guide. Then say `continue`. The skill reads the manifest, finds the first batch not yet approved, and picks up from the recorded position.

If your host cannot write or keep files, the skill prints the whole manifest at the end of every batch and asks you to paste it back to resume. Without it, a resume starts the plan over. The steps are on [the manifest page](manifest.md).

## When a batch fails closed

Sometimes a page cannot be read: it returns an error, sits behind a paywall, needs a browser to display, or is a dead link. The skill then fails closed. That means it reports the problem and does not fill the gap from memory.

What you will see:

1. It first looks for the same material elsewhere, such as an official copy or the documentation the page summarises. If it finds and reads one, it uses that and records both the failed page and the replacement.
2. If nothing replaces it, it leaves the claim out and lists the failed source as an open item.
3. If every source in a batch failed, the batch writes no entries at all. It reports what failed and why, updates the manifest, and stops. It does not write from memory to look finished, and it does not borrow the next batch's sources.
4. If at least one source was read, it writes entries from what it read and logs the rest.

Nothing is written from memory because a guide that states a confident falsehood is worse than a guide with a gap: you would say it out loud in an interview. After a failed batch, you decide whether to give other sources, paste the page text, or drop the topic.
