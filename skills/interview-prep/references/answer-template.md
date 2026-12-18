# Answer template

This file is the single source of truth for how one Q&A entry is written and for the document scaffolding around entries. Other files cite it; they do not restate it. Apply every rule below to each entry you write or rewrite.

## 1. Entry format

An entry is an anchor line, a `### Q.` heading, and an answer made of an opening block, a middle, and a closing block.

```markdown
<a id="topic-<slug>"></a>

### Q. <the question, phrased as a learner would ask it>

**In plain words.** <definition from zero knowledge, with an analogy>        [MANDATORY, first]

<one or more free-form bold-headed blocks>                                   [MANDATORY coverage:]
  - the mechanism: how it actually works, with worked numbers,
    numbered steps, or short runnable code
  - the practical consequence: the production trap, the gotcha, the cost

**Interview-ready answer.** "<60-120 words, first person, spoken voice>"     [MANDATORY, last]
```

Rules:

- The heading form is `### Q. ` (hashes, space, `Q.`, space, question). Write only this form. Existing documents may contain `## Q.` and `### Q:`; leave those as they are when rewriting, never produce them.
- The anchor line sits immediately above the heading, separated by at most blank lines.
- Phrase the question as the learner would ask it, not as a topic label.
- The answer MUST open with `**In plain words.**`: a definition that assumes zero knowledge, with an analogy. It is the first block.
- The answer MUST close with `**Interview-ready answer.**`: 60-120 words, first person, spoken voice, wrapped in double quotes. It is the last block.
- Start every block with its bold lead at the beginning of a line. Any line that begins with `**Bold**` is read as a block heading, so do not open an ordinary sentence with bold emphasis.

## 2. The middle

The middle is everything between the opening block and the closing block. It is free-form, but it MUST cover both of these:

1. **The mechanism.** How the thing actually works, shown with worked numbers, numbered steps, or short runnable code. Define every term the first time it appears or link back to the entry that does.
2. **The practical consequence.** The production trap, the gotcha, or the cost. State what goes wrong and how a person notices.

Headings:

- Default headings are `**How it works.**` and `**Why it matters in practice.**`. Use them when nothing more specific fits.
- Prefer a specific heading where it teaches better, for example `**Work through the arithmetic.**`, `**Follow one request.**`, `**Where it breaks.**`.
- A middle with no bold heading is permitted but discouraged; the checker warns.
- An empty middle (nothing between the opening and closing blocks) is a violation.
- A single mechanism block holds at most 6 numbered steps or about 20 lines of code. Longer than that, trim it or split the entry (section 5).

Coverage of mechanism and consequence cannot be checked mechanically. You are responsible for it.

## 3. Anchor rule

The anchor is `topic-` followed by a slug of the question:

1. Lowercase the question.
2. Replace every run of non-alphanumeric characters with a single `-`.
3. Trim leading and trailing `-`.
4. Prefix `topic-`.
5. If the result is longer than 60 characters, cut at 60. If the cut splits a word, back up to the previous `-` instead. Strip a trailing `-`.
6. On collision with an earlier anchor in the guide, append `-2`, then `-3`, and so on.

Example: `Why does 0.1 + 0.2 not equal 0.3 in Python?` becomes `topic-why-does-0-1-0-2-not-equal-0-3-in-python`.

Every entry carries an anchor and appears in the index (section 8). Record each anchor in the manifest so collisions are caught across batches.

## 4. Length limits

Counts exclude fenced code and markdown table rows.

| Element | Target | Hard ceiling |
|---|---|---|
| Answer body: the opening block through the end of the middle | 250-450 words | 600 words |
| `**Interview-ready answer.**` paragraph | 60-120 words | 150 words |
| One mechanism block | 6 numbered steps or about 20 lines of code | none |

Measured medians in real guides: body 242-258 words, interview-ready paragraph 82-113 words. Aim for those, not for the ceilings. A body over target warns; over the ceiling is a violation.

## 5. Splitting an over-ceiling answer

When an answer body would exceed 600 words, or the interview-ready paragraph 150, do not compress it. Split it.

1. Find the separable sub-questions inside the answer.
2. Replace the entry with two or more narrower `### Q.` siblings. Each gets its own anchor, its own index line, and its own opening, middle, and closing blocks.
3. Keep a short parent entry only where the reader needs orientation before the siblings. Make the parent a complete entry too.
4. Record the split in the manifest: the parent question, the sibling questions, and their anchors. A later batch must see the split and must not merge the siblings back.

## 6. Optional blocks

All three occur in real guides.

- A comparison table, placed in the middle, when the answer contrasts two or more things.
- A predict-the-result prompt, written as a blockquote: `> **Test your understanding.** <a concrete question whose answer follows from the mechanism>`. Place it in the middle.
- Inline source links written `[Title](url)`.

A bold-led block placed after the closing answer (`**Try it.**`, `**Your angle.**`, `**Predict the branch.**`) is permitted; the checker warns but does not fail. Use it sparingly.

### Citation rule

Every version, currency amount, percentage, and four-digit year carries a markdown link in the same paragraph or in the first line of the next paragraph. Two-part named versions count (`Python 3.12`, `Llama 3.3`), as do `v2.0` and `1.2.3`. Bare decimals used as arithmetic or hyperparameters (0.75, 0.1) do not. Link only to a page you have read; if you cannot link a claim, remove the claim.

## 7. Worked example

The following is a complete miniature guide: index markers, one index line, an anchor, and one full entry. It passes the checker with no violations. Copy its shape, not its subject.

<!-- INDEX:START -->
- [Why does 0.1 + 0.2 not equal 0.3 in Python?](#topic-why-does-0-1-0-2-not-equal-0-3-in-python)
<!-- INDEX:END -->

## Part B: Numbers in code

<a id="topic-why-does-0-1-0-2-not-equal-0-3-in-python"></a>

### Q. Why does 0.1 + 0.2 not equal 0.3 in Python?

**In plain words.** Python stores a decimal fraction like 0.1 as the nearest number it can write using only binary digits, and for 0.1 that nearest number is slightly off. Think of writing one third as a decimal: 0.333 and so on never ends, so any page-sized version is a little wrong. Binary has the same problem with tenths. Adding two slightly wrong numbers gives a result that is slightly wrong in a different way, so it does not land exactly on the nearest stored 0.3.

**Work through the arithmetic.** A Python `float` is a 64-bit binary floating-point number with a 53-bit significand, the layout the [Python tutorial on floating-point arithmetic](https://docs.python.org/3/tutorial/floatingpoint.html) describes. Follow the three values:

1. 0.1 in binary is 0.000110011001100... with the pattern `1100` repeating forever. Cut at 53 significant bits, the stored value is 0.1000000000000000055511151231257827, a hair above one tenth.
2. 0.2 is the same pattern shifted one place, so its stored value is also a hair above, near 0.2000000000000000111.
3. The exact sum of the two stored values falls between two representable doubles. Rounding picks the upper one, which prints as 0.30000000000000004, while the double nearest 0.3 prints as 0.3. They are different doubles, so `==` is false.

```python
>>> 0.1 + 0.2
0.30000000000000004
>>> 0.1 + 0.2 == 0.3
False
```

| Need | Use | Why |
|---|---|---|
| Compare two measured values | `math.isclose(a, b)` | allows a small relative difference |
| Exact decimal arithmetic | `decimal.Decimal("0.1")` | stores the digits, not a binary approximation |
| Money | integer cents | whole numbers are exact |

**Why it matters in practice.** The trap is equality. A test such as `total == 0.3` passes on one machine's input and fails on another's, and the failure depends on the order of additions, so it looks random. Summing a long list of prices in floats drifts further each step. The fix is to choose the representation first: tolerance comparison with [`math.isclose`](https://docs.python.org/3/library/math.html#math.isclose) for measurements, `Decimal` or integer cents for money. Never loosen a test by rounding until it passes without knowing which of the three you need.

> **Test your understanding.** Would `0.5 + 0.25 == 0.75` be true or false in Python, and why? Check whether each value is a sum of powers of two.

**Interview-ready answer.** "Floats are binary, and most decimal fractions like 0.1 have no exact binary form, so Python stores the nearest double, which is slightly off. When I add 0.1 and 0.2, the rounded result is a different double from the one nearest 0.3, so equality fails. In practice I never compare floats with equals. For measurements I use math.isclose with a tolerance, and for money I use integer cents or Decimal so the arithmetic is exact. The mistake I watch for in review is a test that passes by accident because the additions happened in a lucky order."

## 8. Document-level scaffolding

A guide wraps its entries in this structure. Build it in this order.

- **Index.** An `INDEX:START` / `INDEX:END` pair of HTML comments, written as in the worked example, with one line per entry, in document order, each `- [Question](#anchor)`. Add the line when the entry is written. An entry missing from the index is a violation, as is a missing marker pair. The marker pair must be the first one in the file.
- **Parts.** Group entries under `#` or `##` headings. A part's heading and index lines are written when its first batch lands. Every `### Q.` entry sits under a part heading; a `#`, `##` or `###` heading that is not a `Q.` heading ends the entry above it, so put no free text after an entry's closing block except an optional bold-led block.
- **Mini glossary.** A table of term, one-line meaning, and the anchor of the entry that teaches it. Terms are taught at or before first use.
- **Full beginner definitions.** A section of plain definitions, each linking back to the deep section that covers it.
- **Sources.** A list of every source linked from entries, as `[Title](url)`.
- **How to add a new Q&A.** A closing block that contains the entry skeleton from section 1 inside a fenced code block, so a user can extend the guide by hand. Fenced code is ignored by the checker, so the skeleton does not count as an entry.

Part A (personal, resume-derived content) is exempt from the mandatory blocks and from the year clause of the citation rule. It is not exempt from the length limits, from no-fabrication, or from the manifest.
