# The prompt book

These are prompts you can copy, change and paste to start a run. Each one is written so that it matches what the `interviewkit` skill is for: preparing for a job interview, building a study guide, rewriting a prep document, or mapping a resume to a job description. If your wording drifts away from that, the host may not start the skill. Mentioning interview prep or a study guide is the safest way to keep it on track.

Replace anything in angle brackets with your own details. The roles below are examples only.

You can also start your request with the assistant's own word for InterviewKit: `/interviewkit:interviewkit` in Claude Code (installed as a plugin), `/interviewkit` on Claude.ai and in Antigravity, `@interviewkit` in ChatGPT, and `$interviewkit` in Codex. Each assistant's page explains its own: [Claude Code](claude-code.md), [Claude.ai](claude-web.md), [ChatGPT](chatgpt-web.md), [Codex](codex.md), [Antigravity](antigravity.md).

## Before you start: the stop after batch 0

Every run that builds or rewrites a guide begins with batch 0. Batch 0 only plans. It writes no entries and spends no research. It then stops and waits for you to approve the plan.

This is the skill working as designed, not the skill failing. Reply with `continue` (or ask for changes to the plan) to go on. See [batches and resuming](technical-docs/batches-and-resuming.md) for why it stops and what each later batch does.

One more thing applies to most prompts below. The skill needs your role, seniority and stack. If your prompt leaves any of them out, it asks for the missing ones in one message before it plans. It does not guess.

## URLs only

```text
Prepare me for an interview using these pages as sources:
<URL 1>
<URL 2>
<URL 3>
```

- What it triggers: a new guide built from your sources. It fetches every URL you give it, a batch at a time as the run goes on. See [building a guide](technical-docs/building-a-guide.md).
- What comes back first: because no role, seniority or stack is given, one message asking for them. After you answer, a batch 0 plan that groups your URLs into batches and proposes an order, then a stop for your approval.

## URLs plus role

```text
Make me an interview prep study guide for a senior backend engineer
working mainly in Python. Use these pages as sources:
<URL 1>
<URL 2>
```

- What it triggers: a new guide built from your sources, aimed at the role, seniority and stack you named.
- What comes back first: a one-line statement of the mode it chose, then the batch 0 plan, then a stop for your approval. No entries are written yet. If you left out the stack, it asks for it first.

## A subject with no sources

```text
Prep me for a mid-level data engineer interview. I want to learn
<subject, for example Kafka consumer groups>. I have no sources, so please
find them.
```

- What it triggers: a new guide where batch 0 finds the sources. A subject alone is enough to start. If the host cannot search the web, it asks you for sources instead of proposing any.
- What comes back first: a proposed source list, drawn only from search results it saw in that run, with a line on why each earns a place and how they are grouped. Then a stop for your approval before any research is spent. If your prompt leaves out any of role, seniority or stack, the first reply is a question asking for the missing ones, before the proposal. A finished example is in [the Kafka consumer groups guide](sample-output/kafka-consumer-groups.md).

## Rewrite to a new file

```text
Rewrite my interview prep document so I can learn from it. The file is
<path to your document>. Write the result to a new file and leave my
original alone.
```

- What it triggers: rewrite mode. This is also the default, so the skill behaves this way even if you do not say so. The result is saved beside the original as `<name>.rewritten.md`. See [rewriting a document](technical-docs/rewriting-a-document.md).
- What comes back first: this prompt names no role, seniority or stack, so the first reply is a question asking for the missing ones, in one message. After you answer, the mode in one line, then a batch 0 plan that groups your document's sections, then a stop for your approval. Your original is not touched.

## Rewrite in place

```text
Rewrite my interview prep document so I can learn from it. Overwrite the
file <path to your document> with the result. I am telling you to
overwrite that file.
```

- What it triggers: rewrite mode, writing over the file you named. The skill overwrites only when your words name the file. "Rewrite my guide" is not that instruction, and it will write a separate file instead, saved beside the original as described in the previous section. It copies the original first and keeps the copy where you can find it.
- What comes back first: this prompt names no role, seniority or stack, so the first reply is a question asking for the missing ones, in one message. After you answer, the mode in one line, then the batch 0 plan, then a stop for your approval. Batch 0 writes nothing, so your file is not changed by it. Your real dates, numbers, project details and `*add: …*` placeholders are kept exactly as you wrote them.

## Rewrite plus new sources

```text
Rewrite my interview prep document, <path to your document>, so I can
learn from it, and add new questions from these pages as well:
<URL 1>
<URL 2>
Write the result to a new file.
```

- What it triggers: rewrite plus extend. It rewrites what already exists, then adds entries from your sources.
- What comes back first: this prompt names no role, seniority or stack, so the first reply is a question asking for the missing ones, in one message. After you answer, the mode in one line, then a batch 0 plan that groups your document's sections and your sources together, then a stop for your approval. If you want an in-place overwrite here, name the file as in the previous section.

## Resume only

```text
Prep me for a senior backend engineer interview. My resume is at
<path to your resume>. Build the interview study guide and include the
personal half from my resume.
```

- What it triggers: a new guide plus the personal half, called Part A, built from your resume. See [your resume](technical-docs/your-resume.md). Anything your resume does not state becomes an `*add: …*` placeholder for you to fill, not an invented fact. If the skill cannot read the resume in full, it asks you to paste the text.
- What comes back first: this prompt names no stack, so the first reply is a question asking for it, in one message. After you answer, the mode in one line, then the batch 0 plan, then a stop for your approval. The prompt gives no sources and no subject, so batch 0 searches for sources and proposes a list. If you give no resume at all, there is no Part A, and the skill does not make up a background.

## Resume plus a job description

```text
Map my resume to this job description and build me an interview prep
guide. Resume: <path to your resume>. Job description: <path to the
job description, or paste it below>.
```

- What it triggers: a new guide with the personal half and a table that sets each requirement against your resume evidence, rated strong, partial, weak or gap. See [job description](technical-docs/job-description.md) and [your resume](technical-docs/your-resume.md).
- What comes back first: this prompt names no role, seniority or stack, so the first reply is a question asking for the missing ones, in one message. After you answer, the mode in one line, then the batch 0 plan, then a stop for your approval. The table is not part of that first reply.

## A job description with no resume

```text
Map this job description to my experience and prep me for the interview:
<path to the job description, or paste it here>
```

- What it triggers: the requirement table without a resume to check it against. See [job description](technical-docs/job-description.md).
- What comes back first: like every run, a question asking for any missing role, seniority or stack (this prompt gives none), then the mode in one line, then the batch 0 plan, then a stop for your approval. The table is not in that first reply. When it does arrive, the requirements are listed with every row marked unrated, awaiting your resume. No gaps are recorded and no bridge lines are written, because the skill cannot know what you lack without a resume. It asks you for the resume. To supply one, see [your resume](technical-docs/your-resume.md).

## Resuming a run

```text
continue
```

- What it triggers: the next batch. The skill reads its manifest, not the whole guide, and picks up where it stopped. See [the manifest](technical-docs/manifest.md). Use this word both to approve batch 0 and to move on after each later batch. It only works in the conversation where the run started. In a fresh conversation, `continue` alone does not match what the skill is for and starts nothing.
- What comes back first: the next batch's research and entries, then another stop with a report and a new resume line.

In a new conversation, use this longer prompt, which names both the guide and its manifest:

```text
Continue my interview prep run. The guide is at <path to the guide> and its manifest is at <path to the manifest>.
```

If your host cannot keep files, the skill prints the manifest at the end of every batch. Paste it back with your request, because without it the plan starts over. See [batches and resuming](technical-docs/batches-and-resuming.md) and [inputs and hosts](technical-docs/inputs-and-hosts.md).

## If a prompt does not seem to start the skill

Check that it is installed (see the page for your assistant: [Claude Code](claude-code.md), [Claude.ai](claude-web.md), [ChatGPT](chatgpt-web.md), [Codex](codex.md), [Antigravity](antigravity.md)), and that your wording is about interview prep. If a run stops and you are unsure why, see [troubleshooting](troubleshooting.md). What the skill will and will not do is on [limits and safety](technical-docs/limits-and-safety.md).
