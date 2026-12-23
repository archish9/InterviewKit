# What a finished guide looks like

This page describes the guide the `interviewkit` skill writes: what one entry contains, how long it may be, and what surrounds the entries. Every rule here comes from the skill's `answer-template.md`, so the skill and this page say the same thing.

To see all of it in a real file, open the [worked example](../sample-output/kafka-consumer-groups.md). It is the real output of a real run on Kafka consumer groups. It stops partway on purpose, so it has no later batches. It shows the entry blocks, the index, the part headings, and all four closing sections (glossary, definitions, Sources, how to add). It has no comparison table inside an entry, and no split entries or parent entries, so those are described below but not shown there.

## One entry, block by block

Each question in the guide is an entry. An entry has an anchor line, a heading, and three kinds of block, always in this order.

1. **`**In plain words.**`** comes first. It defines the idea as if you had never met it, and uses an analogy.
2. **The middle** comes next. It is made of one or more bold-headed blocks. It must cover two things: how the thing actually works (with worked numbers, numbered steps or short code), and the practical consequence, which is the trap, the gotcha or the cost. The usual headings are `**How it works.**` and `**Why it matters in practice.**`, but the skill prefers a more specific heading when one teaches better, such as `**Work through the arithmetic.**`.
3. **`**Interview-ready answer.**`** comes last. It is the line to say out loud: first person, spoken voice, in double quotes.

Here is the start and end of one real entry, taken from the example. The middle is left out here to keep this short.

```markdown
<a id="topic-what-is-an-offset-and-who-keeps-track-of-it"></a>

### Q. What is an offset, and who keeps track of it?

**In plain words.** An offset is a bookmark. A partition is a long numbered list of records, and the offset says how far along that list a reader has got. [...]

[... the middle: "How it works", "Why it matters in practice" ...]

**Interview-ready answer.** "An offset is a consumer's position in a partition, basically a bookmark. [...]"
```

The middle can also hold a comparison table, or a short question written as a quote that starts with `**Test your understanding.**`. Both are optional. Facts such as versions, prices, percentages and years carry a link to the page they came from. The spoken answer carries no links, because it is meant to be said aloud.

## The anchor

Every entry has an anchor: a line like `<a id="topic-what-is-an-offset-and-who-keeps-track-of-it"></a>` placed just above the heading. The index and other entries link to it. It is built from the question like this:

1. Turn the question into lowercase.
2. Replace every run of characters that are not letters or digits with a single `-`.
3. Trim any `-` from the start and the end.
4. Put `topic-` in front.
5. If the result is longer than 60 characters, cut it at 60. If that cuts a word in half, go back to the previous `-` instead. Then strip a trailing `-`.
6. If an earlier entry already has that anchor, add `-2`, then `-3`, and so on.

So `Why does 0.1 + 0.2 not equal 0.3 in Python?` becomes `topic-why-does-0-1-0-2-not-equal-0-3-in-python`. The `-2` suffix is added after the cut, so a suffixed anchor can be longer than 60 characters. That is accepted.

## The length ceilings

| Part of an entry | Usual length | Ceiling |
|---|---|---|
| The body: from the opening block to the end of the middle | 250 to 450 words | 600 words |
| The `**Interview-ready answer.**` paragraph | 60 to 120 words | 150 words |

Code and table rows are not counted. The skill aims for the usual length, not the ceiling. A body over its usual length is a warning. Neither ceiling may be passed: an answer that would pass one is split, as described next.

## When an answer is split

If an answer would pass a ceiling, the skill does not squeeze it. It splits it.

1. It finds the separate questions hiding inside the answer.
2. It writes two or more narrower questions in place of one. Each has its own anchor, its own index line, and its own three kinds of block.
3. It may keep a short parent entry when you need orientation before the narrower ones. The parent is still a full entry, but its middle only shows how the narrower questions divide the topic.
4. It records the split in the manifest, so a later batch does not merge them back. See [the manifest](manifest.md).

## Around the entries

The entries sit inside a fixed frame.

- **The index.** At the top, between two comment lines (`INDEX:START` and `INDEX:END`). It has one line per entry, in document order, each linking to the entry's anchor. An entry missing from the index is a violation.
- **Parts.** Entries are grouped under part headings, such as "Part B: Foundations".
- **The mini glossary.** A table of terms, each with a one-line meaning and a link to the entry that teaches it. A term is taught at or before the first entry that uses it.
- **Full beginner definitions.** A list of plain definitions, each linking back to the section that covers it.
- **Sources.** A list of every page linked from the entries.
- **How to add a new Q&A.** A closing block holding the empty entry skeleton in a code fence, so you can add your own questions by hand. A code fence is not an entry, so it does not count as one.

New entries from a later batch go in before this closing frame, and the skill updates the glossary, the definitions, the Sources list and the index in place. How batches work is on [the batches page](batches-and-resuming.md).

One part is treated differently. Part A, the personal part built from a resume, does not need the three blocks. It still obeys the length ceilings and the rule against inventing facts.
