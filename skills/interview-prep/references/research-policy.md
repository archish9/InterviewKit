# Research policy

This is the rule behind the guide's trust. A guide that teaches a confident falsehood is worse than no guide, because the reader will say it aloud in an interview. **Do not guess.** Every fact in the guide comes from something you actually read in this run, or it stays out. Section 5a says what knowledge may supply: the explanation of a mechanism, and nothing more.

This skill runs on several platforms with different tools. Nothing here names a tool. Each step describes an intent. Use whichever mechanism your host provides for it.

## 1. Reading a web page: the probe

Before the first batch, find out how this host can read a page. Try these in order and use the first that works:

1. A direct page-fetch tool: give it a URL, get the page text.
2. A web-search tool that returns the page's actual text or passages. A passage counts as reading only if it holds enough of the page that you could quote the exact sentence the claim rests on. A result title or a one-line snippet does not: it tells you a page exists, not what it says.
3. A subagent that can fetch pages: delegate the URL, ask it for the text relevant to the question.
4. Ask the user to paste the page text.

Probe once with a real URL, record the rung that worked, and use it for the run. **Never proceed on a source that was not actually read.** A title, a snippet, a URL slug or what you remember about the site is not reading. If no rung works for a page, you are on rung 4: ask.

**Summaries are not page text.** If the only fetch your host offers returns a model-written summary rather than the page's own text, you cannot quote the sentence a claim rests on. A numeric or dated claim must then be confirmed against the raw page by some other route (a different fetch path, a delegate that returns the page text, or the user pasting it) before it enters the guide. If that is impossible, log the claim under Open items and leave it out.

## 2. Reading a local document: the second probe

A resume, an existing prep document and a job description are local files. Probe in order:

1. A file-read tool.
2. A PDF-extraction path, where the platform has one, for PDF input.
3. Ask the user to paste the text.

Part A needs month-level dates and titles from the resume. A resume you cannot read is **asked for, never inferred** from a filename, a partial read, or the job description. If the extraction came back garbled or truncated, treat it as unreadable and ask.

## 3. Fetch every supplied URL

URLs the user supplies are the seed, not optional reading. Fetch each one, record it in the manifest's Sources table (columns and statuses are in `references/manifest-format.md`), and write from what it says. Skipping a supplied URL because it looks redundant is a decision for the user.

## 4. Source discovery when no URLs are supplied

1. Search on the subject plus the role and the seniority, for example the subject, "senior ML engineer", and the stack.
2. Prefer official documentation, standards bodies, specifications and other primary sources. Rank aggregator listicles, interview-question dumps and content farms last.
3. Assemble a candidate list. **Every candidate must be a result a search returned in this run.** Never propose a URL from memory, and never write the one-line "why it earns a place" for a page you did not see in results. Give each candidate one line: what it is and why it earns a place, drawn from the result. **If the host cannot search, do not list candidates: ask the user to supply sources.**
4. **Get approval in batch 0 before spending research on the list.** Record approved sources as `proposed`, then fetch them in batch 1 onward. Do not read forty pages and then ask.

## 5. The citation gate

This is a mechanical rule: you verify it by reading each number and date against its link.

- **Every number, version, price, benchmark figure and dated fact carries an inline link** to where you read it.
- Two-part named versions count: `Python 3.12`, `Llama 3.3`. Bare decimals used as arithmetic or hyperparameters (a learning rate of 0.01, a worked example's 2.5) do not.
- A link in the same paragraph, or in the first line of the next paragraph, satisfies the rule.
- **The `**Interview-ready answer.**` paragraph carries no links**, because it is quoted speech. Any figure it mentions must already be cited in the body above it, and a figure that cannot be cited there does not belong in the spoken answer.

The link syntax and where links sit in an entry are owned by `references/answer-template.md`. Follow it there rather than restating it here.

**The gate is deliberately noisy.** On the real guides roughly half its hits are false positives on illustrative figures inside worked examples. That is by design: it surfaces candidates for a reviewer to judge. Do not rewrite a worked example to dodge it, and do not invent a link to silence it.

**The gate is the floor, not the whole standard.** Section 5a says what else must be sourced. The real guides carry about 0.3 links per entry, so the gate is not a link for every sentence.

## 5a. What knowledge may supply

1. **Knowledge may supply only the explanation of a mechanism, never a concrete particular.** A concrete particular is a number, a name, a version, a default, a limit, a date, an API surface, or the behaviour of a named product. Every one needs a link to a page read in this run. **No label exempts a concrete claim from the citation gate**: not "illustrative", not "well known", not "standard".
2. **Bind the source to the content, not the topic.** Each entry must rest on a source read in this run that covers the mechanism the entry explains, not merely its subject area. A tangential page does not support an entry. If no page read covers the mechanism, read one before writing the entry, or leave the entry out and log it under Open items.
3. **An illustrative figure is a sentence form, not an exemption.** It must be grammatically hypothetical ("suppose 200 requests arrive", "say the index holds 10,000 vectors") and must not describe any real system. A figure that describes a real system is a claim and needs a link, whatever it is called.

## 6. Cross-check what looks stale

Interview-question pages are frequently out of date. When a source asserts something that smells old (a version, a deprecated API, "the standard approach is", a vendor's limits, a price), run a fresh search for current documentation before it enters the guide. If the fresh result disagrees with the source, believe the fresher primary source and say what changed. If you cannot settle it, log it under Open items as `Unverified:` and leave the claim out.

## 7. When a fetch fails

A page can return 403, sit behind a paywall, need JavaScript to render, or be a dead link.

1. Search for the same material elsewhere: an official copy, a mirror, the same author's other page, the documentation it summarises.
2. If you find it, read it, and cite that page. Record the substitute as its own row in the Sources table, in the same batch, status `fetched`. The original keeps its `failed` or `unreachable` row and its Open items line, so the manifest shows both what failed and what replaced it.
3. If nothing substantiates it, log it under Open items as `Failed fetch: <url> (<reason>)`, set the source's status to `failed` or `unreachable`, and **leave the claim out**.

**Never fill the gap from memory.** Not "I know this one", not "it is probably", not a plausible number. The failure goes in the manifest; the guide stays honest.

## 8. A batch whose sources all failed emits no entries

If every source in a batch failed, the batch **emits no guide entries**. It reports what failed and why, logs each failure under Open items, writes the manifest, and stops. It does not write entries from memory to make the batch look done, and it does not borrow the next batch's sources. The user decides whether to supply other sources, paste text, or drop the topic.

If at least one source in the batch was read, write entries from the sources read and log the rest as in section 7.

## 9. The Sources list

The guide ends with a Sources list: every page actually read and used, one line each, with its URL. A source that failed is not listed there. It lives under Open items in the manifest. The batch lifecycle and when the manifest is written are in `references/manifest-format.md`.
