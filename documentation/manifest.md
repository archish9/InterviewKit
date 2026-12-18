# The manifest

The manifest is a small file that records what the `interview-prep` skill has done and where it stopped. It is how a batch remembers the previous ones. How batches work is on [the batches page](batches-and-resuming.md).

## Where it is written

There is one manifest per guide. It is named `<guide-name>.manifest.md` and saved next to the guide. If the guide is `kafka-consumer-groups.md`, the manifest is `kafka-consumer-groups.manifest.md`. Keep it with the guide, and commit it with the guide if you use git. It is state, not scratch.

Batch 0 creates it. Every batch updates it before stopping. You can open it in any text editor, and you can edit it by hand. See the [shipped example](examples/kafka-consumer-groups.manifest.md).

## The six sections

The manifest is plain markdown with six `##` headings, in this order. Keep the headings and the column order exactly as they are. A table whose columns are in a different order is rejected, because a reordered column loses information.

| Section | What it is for |
|---|---|
| Run header | The settings of this run: subject, role, seniority, stack, job description path, mode (`build`, `rewrite` or `rewrite+extend`), output path, and resume (CV) path. A resumed run reads them again. |
| Sources | Every source, with its status (`proposed`, `pending`, `fetched`, `failed` or `unreachable`), the date, and the batch that tried it. |
| Questions | One row per entry written: its anchor, the question, the batch, the word count, where it came from (`seed`, `gap-fill` or `rewrite`), and the anchor it was split from, if any. It is the list used to avoid duplicates. |
| Terms | Each term, the entry that teaches it, and the first entry that uses it. It lets the skill check that a term is taught before it is used. |
| Batches | One row per batch: number, scope, status, date, and resume position. |
| Open items | A list of things not settled: `Unverified:`, `Awaiting user:`, `Failed fetch:` and `Skipped on purpose:`. |

A section with no rows is normal, for example Questions before the first entry. The heading is never deleted. If a cell has no value, leave it empty, and write a literal pipe in a cell as `\|`.

## How to read the resume position

Look at the Batches table. Find the first row whose status is not `approved`. Its status tells you where things stand.

- `planned`: the batch has not started.
- `in progress`: the batch started and did not finish. The resume position says where it got to, for example `after topic-how-x-fails-2, 7 of 12 entries`. The next entry to write comes after that one. An empty position means the batch has not yet written an entry.
- `awaiting approval`: the batch finished and is waiting for you. Saying `continue` approves it.
- `approved`: done, and you have said to go on.

On an `awaiting approval` or `approved` row, an empty resume position means the batch ended at the end of a part.

The skill writes the position after each entry lands, not only at the end, so a crash still leaves a true position. The status words are conventions. Nothing stops a run if you type a different word, but the column order is enforced.

## If your host cannot keep files

Some hosts cannot write or keep files between sessions. In that case:

1. At the end of every batch, the skill prints the whole manifest in its reply.
2. Copy it into a file of your own, or keep the reply.
3. When you want to go on, start a new session and paste the manifest back, together with the guide so far if you have it.
4. Say `continue`. The skill reads the pasted manifest as if it had read the file.

Do not skip this. A resume without the manifest starts the plan over.
