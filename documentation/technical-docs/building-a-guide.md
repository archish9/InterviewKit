# Building a guide

This page follows a new guide from your first message to the finished document. It covers the case where you give the skill sources or a role and no existing document. If you already have a prep document, see [rewriting a document](rewriting-a-document.md).

## What counts as a source

A source is something the skill actually reads in that run: a web page, a file, a PDF or text you paste in. What you can hand it is on [inputs and hosts](inputs-and-hosts.md). A title, a snippet of a search result, the end of a URL, or what the skill remembers about a site is not reading, and nothing is written from them. If your tool cannot read a page, the skill asks you to paste the text.

If you supply URLs, the skill fetches every one of them. It does not skip one because it looks like a repeat. That is your decision.

If you supply only a subject, that is enough to start. The skill searches for sources, preferring official documentation, standards and other primary sources over question lists and content farms. It proposes only pages that a search returned in that run, each with a line on why it earns a place. If your tool cannot search, it asks you for sources and proposes none. It also asks for your role, seniority and stack before planning if you have not said them.

## Batch 0: the plan

Batch 0 only plans. It writes no guide entries. If you supplied sources, it groups them into batches and proposes an order. If you did not, it proposes the list described above and groups that. It also creates [the manifest](manifest.md) with the planned batches in it.

Then it stops. Your approval covers the plan: the sources and how they are grouped. No research is spent before you give it. You approve by saying `continue`. The size of a batch and what happens at each stop are on [batches and resuming](batches-and-resuming.md).

## When a page cannot be read

Pages fail: an error, a paywall, a page that needs a browser, a dead link. The skill first searches for the same material elsewhere, such as an official copy or the documentation the page summarises. If it reads a replacement, it uses that, and the manifest records both the failed page and the substitute. If nothing replaces it, the claim is left out and the failure is listed as an open item. The skill never fills the gap from memory.

If every source in a batch failed, that batch writes no entries. It reports what failed and why, and waits for you to supply other sources, paste the text, or drop the topic. The full account is on [batches and resuming](batches-and-resuming.md).

## When a missing basic term adds a source mid-batch

After drafting a batch, the skill lists the technical terms its entries rely on and teaches the ones a reader cannot do without. A term is load-bearing if the answer's main claim falls apart without it, if a mechanism in the answer works through it, if it shows up in more than one entry or in the spoken answer, or if an interviewer would likely stop you to ask what it means. A passing example or an everyday word does not need an entry.

These extra entries get the same sourcing as any other. If no page the skill has read covers the basic term, it reads one more. That can add a source in the middle of a batch, even though you approved the list in batch 0. When it happens, the skill records it in the manifest and names it in that batch's report, so you can see the plan changed. If it can find no page, it leaves the entry out and lists the term as an open item.

The skill places each teaching entry before the first entry that uses its term, and reordering is always preferred. Where that cannot work, for example when two entries each use a term the other teaches, it leaves a short forward link at the first use, such as `(see [prefill](#topic-what-is-prefill))`. A link like that is allowed, not a defect. [The example](../sample-output/kafka-consumer-groups.md) has three forward references to one term, "rebalance", written as plain inline links to the entry that teaches it. When the guide is checked together with its manifest, the conformance checker reports each as a warning, not a violation. Entries added this way are marked as such in the manifest, so you can see what your sources did not cover.

## Where new entries go

Each batch inserts its entries before the guide's closing material, under their part heading. The closing material is the mini glossary, the beginner definitions, the Sources list and the how-to-add block. The skill updates the glossary, definitions and Sources list in place and rebuilds the index. The shape of an entry is on [output format](output-format.md).

## What the finished document contains

- An index at the top, listing every entry.
- Parts, each holding its entries. Every entry opens with a plain-words explanation and ends with a short answer you can say aloud.
- A mini glossary of terms, each pointing to the entry that teaches it.
- Beginner definitions, each linking back to its deeper section.
- A Sources list of every page the skill read and used. A page that failed is not in it.
- A block showing how to add your own question and answer by hand.

Alongside the guide sits the manifest. For a worked guide, see [the example](../sample-output/kafka-consumer-groups.md) and [its manifest](../sample-output/kafka-consumer-groups.manifest.md).
