---
name: interviewkit
description: Builds teaching-first interview prep guides (Q&A a beginner can learn from) and rewrites existing prep documents to the same rules. Use when someone is preparing for a job interview, even with no URL or source, for example "prep me for a Lead GenAI Engineer interview", "make interview questions for a senior data engineer role", "turn these articles or this JD into a study guide", "rewrite my interview prep doc so I can learn from it", or "map my resume to this job description". Works from sources, a subject, a role, an existing prep document, a resume and a job description. Not for general résumé writing, cover letters, or answering a single interview question. Can be started explicitly as interviewkit (for example /interviewkit, /interviewkit:interviewkit, $interviewkit or @interviewkit, depending on the host).
---

# InterviewKit

Turns sources, or just a role, into an interview Q&A guide that teaches the subject first and the answer second. It can also rewrite an existing prep document to the same rules, and add a personal half (resume) and a JD-to-evidence map.

## The seven non-negotiable rules

1. **Assume zero knowledge.** The reader is learning the subject from this document. Every answer teaches first, then gives the line to say.
2. **Answers stay short.** When an answer grows long, split it into narrower sub-questions rather than writing a wall.
3. **Many sources go into staged batches.** Never read everything and write everything in one pass.
4. **Prerequisite terms get taught, placed before the answer that uses them.** A term used before its teaching entry is a defect.
5. **Rewrite mode.** An existing prep document can be rewritten to these rules, with sources supplied alongside it if the user has them. **Never overwrite the user's file unless they explicitly name the file to overwrite:** by default write the rewrite to a separate output and leave the original untouched. Leave personal sections (intro, resume answers, project deep-dives, scripts) alone. Rewrite in staged batches like any other build (rule 3).
6. **Research, never guess.** No guesswork in any question or answer. A claim you could not source is left out or marked unverified, not smoothed over.
7. **Rewrite preserves personal content.** Never fabricate a metric, never delete an `*add: …*` placeholder, never drop a real timeline or project detail.

## Inputs

Sources (URLs, files, pasted text) or a subject. Optional: an existing prep document, a resume, a JD. Also role, seniority and stack. **Ask for any of role, seniority and stack that is absent**, in one message, before planning. Never infer them silently. If the host cannot ask, state each assumption in the report and record it in the Run header marked `assumed`, or stop. A subject alone is enough to start: batch 0 finds the sources.

## Mode

| You have | Mode |
| --- | --- |
| Sources or a subject, no existing document | **Build** a new guide |
| An existing prep document, no new sources | **Rewrite** it to the rules |
| An existing document plus sources | **Rewrite + extend**: rewrite what exists, then add entries from the sources |
| A resume | Add the personal half (Part A) |
| A JD | Add the requirement-to-evidence map |
| Resume absent | Do not invent a background: produce the subject-knowledge parts alone, with no Part A (see `references/part-a-resume.md`) |

State the chosen mode back to the user in one line before batch 0.

## Capabilities

This skill runs on hosts with different tools. Use whatever the host provides for each intent, and say so plainly when it provides none.

- **Fetch a page:** read a URL's content. If it fails, record the source as failed; never write from the URL's name.
- **Search the web:** find candidate sources. If the host cannot search, ask the user for sources instead of proposing any.
- **Read a file:** open the document, resume, JD or manifest the user points at.
- **Extract a PDF:** get text out of a PDF source. If impossible, ask for the text.
- **Write a file:** create and append to the guide and the manifest. If the host cannot write files, emit the content in the reply, in the same structure.
- **Ask the user:** put a question to the user and wait.

How to probe these and what to do when one is missing is in `references/research-policy.md`.

## The batch loop

A guide is built in staged batches of **at most 4 sources or 12 new entries, whichever comes first**. The cap beats section boundaries: a part can span batches. Keep a manifest (the skill's memory); a resuming batch reads it, never the whole guide. **Batch 0 creates the manifest** with its planned rows. **If the host cannot write or keep files**, emit the manifest in full at the end of every batch and ask the user to paste it back to resume; a resume without it starts the plan over.

**Batch 0 is planning only, and writes no entries.** Two forms:
- *Sources supplied:* group them into batches and propose the order.
- *No sources:* search, propose a source list drawn only from results seen this run, and group it.

Batch 0 **stops for the user's approval before any research spend.**

**Every later batch:**
1. Resume from the manifest.
2. Research: fetch the batch's sources and read them. **In rewrite mode** the unit is the existing document's entries, taken in order: at most 12 per batch, so batch 0 groups the document's sections and any supplied sources. Open `references/rewrite-mode.md` first and let it govern steps 3 to 7.
3. Draft entries in the answer template.
4. Gap-fill: inventory terms, teach the load-bearing ones.
5. Order entries so each term is taught before it is used.
6. Run the self-check below.
7. Insert the entries into the guide **before its closing scaffolding** (mini glossary, beginner definitions, Sources, the how-to-add block), under their part heading; update the glossary, definitions and Sources list in place; rebuild the index.
8. Update the manifest. Record each entry and the resume position as it lands (step 3 onward), not once at the end.
9. **Stop and report**: what was added, any source added mid-batch for a gap-fill prerequisite, open items, and a resume line such as "Say `continue` for batch 3 (sources 9-12)." Never start the next batch unasked.

If a fetch fails or a claim cannot be sourced, the batch fails closed: report it, do not fill the hole from memory.

## Self-check

Every rule here is something you verify by **reading** your own output. A tool is never required. Where the host happens to have both a shell and a conformance checker (where one exists), it can run the mechanical rules faster, but it never replaces the read, and a host without it loses only speed. Such a checker is not part of this skill and is not copied into it.

Before appending a batch, confirm:
- [ ] Each entry opens with plain words, then the mechanism, then the line to say, in the shape the answer template defines, with its anchor.
- [ ] No answer body is over 600 words and no interview-ready paragraph over 150 (the ceilings in `references/answer-template.md`); longer ones are split into sub-questions.
- [ ] Every term an entry relies on is taught at or before that entry, and has a row in the manifest's terms table.
- [ ] Every number, version, price and dated fact carries an inline link to where you read it this run.
- [ ] No claim rests on memory alone; unsourced items are listed as open, not asserted.
- [ ] No duplicate question, and no repeated anchor.
- [ ] The index lists every entry in the guide.
- [ ] In rewrite mode: every number, date and project detail from the original survives, and every `*add: …*` placeholder is still there.
- [ ] In the personal half: no metric, employer or date you were not given.

## Where each detail lives

Open a reference at the step that needs it (in rewrite mode, `references/rewrite-mode.md` first). Do not restate its contents from memory.

| Reference | Needed for |
| --- | --- |
| `references/answer-template.md` | Drafting an entry: block order, anchors, length limits, splitting, document scaffolding, index |
| `references/manifest-format.md` | Creating, reading and updating the manifest; batch lifecycle and resume position |
| `references/research-policy.md` | Probing capabilities, finding sources, the citation gate, fail-closed batches |
| `references/gap-fill.md` | Inventorying terms, the load-bearing test, prerequisite ordering, overflow |
| `references/rewrite-mode.md` | Rewriting an existing document: what to preserve, what to leave alone, splitting safely |
| `references/part-a-resume.md` | Building the personal half from a resume, red flags, no-fabrication |
| `references/jd-mapping.md` | Mapping JD requirements to evidence, honest gaps, bridge lines |
| `references/install.md` | Telling the user how to install the skill and invoke it on their host |
