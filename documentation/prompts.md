# The prompt book

A **prompt** is the message you type to your AI assistant. This page gives you prompts to copy, change and send, one for each common situation: building a study guide from web pages, rewriting a prep document you already have, adding your resume, and so on. Under each prompt it says what the prompt does and what you see first.

InterviewKit is a **skill**: a set of written instructions your AI assistant loads when it needs them. If you have not added it to your assistant yet, start with your assistant's page in the table below.

## How to start InterviewKit in your assistant

Each assistant has its own way to start InterviewKit by name. You type a short start word, a space, and then your prompt.

| Assistant | Type this first | Page |
| --- | --- | --- |
| Claude Code | `/interviewkit:interviewkit` (the short `/interviewkit` also worked in testing). Tested on 2026-12-23. | [Use InterviewKit in Claude Code](claude-code.md) |
| Claude.ai (web and desktop app) | `/interviewkit`, if the list that appears when you type `/` offers it. If not, ask for it by name: "Use the InterviewKit skill to …". From the host's docs, read 2026-12-23. | [Use InterviewKit on Claude.ai](claude-web.md) |
| ChatGPT | `@interviewkit`. From the host's docs, read 2026-12-23. | [Use InterviewKit in ChatGPT](chatgpt-web.md) |
| Codex | `$interviewkit`. Tested on 2026-12-23. | [Use InterviewKit in Codex](codex.md) |
| Antigravity | `/interviewkit`. From the host's docs, read 2026-12-23. | [Use InterviewKit in Antigravity](antigravity.md) |

For example, in Codex the first prompt below becomes:

```text
$interviewkit Prepare me for an interview using these pages as sources:
<URL 1>
<URL 2>
```

The prompts below are written without a start word, so they work in any assistant. Put yours in front. You can also send a prompt without the start word: your assistant may still pick InterviewKit by itself, because the prompt talks about interview prep or a study guide. The start word just makes sure.

## How to fill in a prompt

- Anything in angle brackets, like `<URL 1>`, is a placeholder. Replace it, brackets and all, with your own details.
- A **URL** is a web page's address, the text that starts with `https://` in your browser's address bar.
- A **path** is where a file sits on your computer, for example `~/Documents/my-prep.md`. In ChatGPT and on Claude.ai, attach the file to your message instead and say "the file I attached".
- The roles in the prompts, such as "senior backend engineer", are examples. Use your own.

## What every run does first

Most runs start the same way, so it helps to know this before you send anything.

1. **It asks what is missing.** InterviewKit needs three things: the role (for example data analyst), the seniority, meaning the level (junior, mid-level, senior), and the stack, meaning the tools the job uses (for example Python or SQL). If your prompt leaves any out, it asks for all of them in one message, before it plans anything. It does not guess.
2. **It tells you, in one line, what it is going to do.** For example, build a new guide, or rewrite yours.
3. **It shows you a plan and waits.** This is **the planning step**. It lists the sources it will read, grouped into small steps, and writes no answers yet. Read the plan, then reply `continue` to go on, or ask for changes.
4. **It works in small steps.** Each step writes a few answers, then stops with a short report: what it added, anything it could not check, and how to go on. It never starts the next step until you say `continue`.

The stop after the planning step is InterviewKit working as designed, not failing. As it works, it also keeps **progress notes**: a second file, saved next to your guide with a name that starts the same way, recording what is done and where to pick up. They let you stop today and carry on tomorrow.

Two safety rules hold in every prompt below. InterviewKit only writes facts it found in a source; if it cannot check one, it leaves it out or marks it unverified. And it never changes your own file unless you name that exact file and say to overwrite it.

For more on steps and progress notes, see [batches and resuming](technical-docs/batches-and-resuming.md). The technical pages go deeper and use some technical words of their own.

## URLs only

```text
Prepare me for an interview using these pages as sources:
<URL 1>
<URL 2>
<URL 3>
```

**What it does.** Builds a new study guide from the web pages you list. It reads them a few at a time as the run goes on. More detail: [building a guide](technical-docs/building-a-guide.md).

**What comes back first.** This prompt names no role, seniority or stack, so the first reply is one message asking for them. After you answer, a plan that groups your pages into small steps and proposes an order, then a stop while it waits for you.

## URLs plus role

```text
Make me an interview prep study guide for a senior backend engineer
working mainly in Python. Use these pages as sources:
<URL 1>
<URL 2>
```

**What it does.** Builds a new study guide from your pages, aimed at the role, seniority and stack you named.

**What comes back first.** One line saying it will build a new guide, then the plan, then a stop. No answers are written yet. If you leave out the stack, it asks for it first.

## A subject with no sources

```text
Prep me for a mid-level data engineer interview. I want to learn
<subject, for example Kafka consumer groups>. I have no sources, so please
find them.
```

**What it does.** Builds a new study guide on a subject, and finds the sources itself during the planning step. A subject on its own is enough to start. If your assistant cannot search the web, it asks you for sources instead.

**What comes back first.** This prompt names no stack, so first a question asking for it. After you answer, a proposed list of sources, taken only from search results it actually saw, with a line on why each one is worth reading. Then a stop: it reads nothing until you approve the list. To see a finished guide on this exact subject, open [the Kafka consumer groups guide](sample-output/kafka-consumer-groups.md).

## Rewrite to a new file

```text
Rewrite my interview prep document so I can learn from it. The file is
<path to your document>. Write the result to a new file and leave my
original alone.
```

**What it does.** Rewrites a prep document you already have so that it teaches each topic before giving the answer. The result is saved next to your original as a new file, with `.rewritten` added before `.md`. This is also what happens if you do not say where to save it. Your original is not touched. More detail: [rewriting a document](technical-docs/rewriting-a-document.md).

**What comes back first.** This prompt names no role, seniority or stack, so first one message asking for them. After you answer, one line saying it will rewrite your document, then a plan that groups your document's sections into small steps, then a stop.

## Rewrite in place

```text
Rewrite my interview prep document so I can learn from it. Overwrite the
file <path to your document> with the result. I am telling you to
overwrite that file.
```

**What it does.** Rewrites your document and saves the result over the original. It does this only because the prompt names the exact file and says to overwrite it. "Rewrite my guide" is not enough: without the file named, it saves a new file instead, as in the previous prompt. Even when told to overwrite, it first saves a copy of your original where you can find it. Your real dates, numbers, project details and `*add: …*` notes (explained under [Resume only](#resume-only)) are kept exactly as you wrote them.

**What comes back first.** First one message asking for the role, seniority and stack, since this prompt names none. After you answer, one line saying it will rewrite your document, then the plan, then a stop. The planning step writes nothing, so your file is not changed yet.

## Rewrite plus new sources

```text
Rewrite my interview prep document, <path to your document>, so I can
learn from it, and add new questions from these pages as well:
<URL 1>
<URL 2>
Write the result to a new file.
```

**What it does.** Rewrites what your document already has, then adds new questions and answers from the pages you list. The result goes to a new file, and your original is not touched. To overwrite instead, name the file and say so, as in the previous prompt.

**What comes back first.** First one message asking for the role, seniority and stack. After you answer, one line saying it will rewrite and extend your document, then a plan that groups your document's sections and your new pages together, then a stop.

## Resume only

```text
Prep me for a senior backend engineer interview. My resume is at
<path to your resume>. Build the interview study guide and include the
part about me from my resume.
```

**What it does.** Builds a new study guide plus **the part about you**: a section of questions about your own background, answered only from what your resume says. Anything your resume does not state, such as how you measured a result, is left as a note like `*add: …*` for you to fill in. It never makes up your history. If it cannot read your resume in full, it asks you to paste the text. More detail: [your resume](technical-docs/your-resume.md).

**What comes back first.** This prompt names no stack, so first a question asking for it. After you answer, one line saying what it will build, then the plan, then a stop. The prompt gives no web pages and no subject, so the plan proposes sources it found by searching. If you give no resume at all, the guide has no part about you, and it does not invent one.

## Resume plus a job description

```text
Map my resume to this job description and build me an interview prep
guide. Resume: <path to your resume>. Job description: <path to the
job description, or paste it below>.
```

**What it does.** Builds a new study guide with the part about you, and a table that sets each requirement in the job description against what your resume shows. Each row is rated strong, partial, weak or gap. More detail: [job description](technical-docs/job-description.md).

**What comes back first.** First one message asking for the role, seniority and stack. After you answer, one line saying what it will build, then the plan, then a stop. The table comes later, not in the first reply.

## A job description with no resume

```text
Map this job description to my experience and prep me for the interview:
<path to the job description, or paste it here>
```

**What it does.** Lists the job's requirements in a table, but without your resume it has nothing to check them against. So every row is marked unrated, waiting for your resume, and it names no gaps: it cannot know what you lack without seeing your history. It asks you for your resume. More detail: [job description](technical-docs/job-description.md).

**What comes back first.** First one message asking for the role, seniority and stack. After you answer, one line saying what it will build, then the plan, then a stop. The table is not in the first reply.

## Resuming a run

In the same conversation, type:

```text
continue
```

**What it does.** Approves the plan, or the step it just finished, and starts the next step. It reads its progress notes (a file next to your guide whose name ends in `.manifest.md`, for example `kafka-consumer-groups.manifest.md`) to find where it stopped. More detail: [batches and resuming](technical-docs/batches-and-resuming.md).

**What comes back first.** The next few answers, then another stop with a short report and a line telling you how to go on.

`continue` on its own only works in the conversation where the run started. A new conversation does not remember the old one, so `continue` alone starts nothing there. In a new conversation, use this longer prompt, which says where both files are:

```text
Continue my interview prep run. The guide is at <path to the guide> and its progress notes are at <path to the progress notes>.
```

**What it does.** Picks the run up from where the progress notes say it stopped.

**What comes back first.** A short report of where the run had stopped, then the next few answers.

If your assistant cannot save files, InterviewKit shows the progress notes in its reply at the end of every step. Copy them into a file of your own, and paste them back with this prompt when you carry on. Without them, the run starts its plan over. More detail: [what you can hand InterviewKit](technical-docs/inputs-and-hosts.md).

## If a prompt does not seem to start InterviewKit

Check that InterviewKit is added to your assistant (see your assistant's page in [the table above](#how-to-start-interviewkit-in-your-assistant)), put the start word in front of your prompt, and make sure your words are about interview prep or a study guide. If a run stops and you are not sure why, see [troubleshooting](troubleshooting.md). Everything InterviewKit refuses to do, and why, is on [limits and safety](technical-docs/limits-and-safety.md).
