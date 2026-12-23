# InterviewKit

InterviewKit is a free add-on for AI assistants that turns the job you are preparing for into a study guide. Each answer in the guide teaches the topic first, in plain words, and only then gives you the answer to say in the interview. It works in Claude Code, Claude.ai, ChatGPT, Codex and Antigravity. A **skill** is a set of written instructions that an AI assistant loads when it needs them, and InterviewKit is a skill. A **plugin** is a package that installs skills for you, so on some assistants you add InterviewKit as a plugin and never copy files by hand.

## What it makes

InterviewKit makes a **study guide**: a file of interview questions, each with an answer you can learn from. One question with its answer is called an **entry**. Each entry explains the idea in plain words, teaches any term it needs in an earlier entry before using it, and ends with the answer to say out loud. It names the sources it read, and it only writes facts it found in them.

This is one answer from a real run on Kafka consumer groups, copied unchanged. Kafka is a widely used tool for passing streams of data between programs; it is the subject here only because that is what this run was asked to teach.

> **Interview-ready answer.** "A topic is Kafka's named, append-only log of records. It is split into partitions, which live on different brokers so the load can spread out. The producer decides which partition a record goes to, usually from the record's key, so all records with the same key stay together and stay in order. The key point I always make is that Kafka only guarantees order inside one partition, not across the topic, so if two events must be processed in order, they need the same key."

That line sits at the end of an entry that first explains topics, partitions and brokers in plain words, for someone who has never used Kafka. [See a real guide InterviewKit made](documentation/sample-output/kafka-consumer-groups.md).

If you add your resume, the guide also gets **the part about you**: questions about your own background, answered only from what your resume says.

## What it can do for you

- **Start from a role alone.** "Prep me for a Lead GenAI Engineer interview" is enough. With no sources from you, it searches the web, shows you what it found, and waits for your approval before it reads anything.
- **Build from your own links.** Give it the web pages you want to learn from, and it builds the guide from those.
- **Improve a prep document you already have.** It rewrites your document so that each answer teaches before it answers, and saves the result as a new file next to yours. It never overwrites your own file unless you name that exact file and say to overwrite it, and even then it saves a copy first. Your real dates, numbers and project details stay as you wrote them.
- **Add your resume.** You get the part about you. Where your resume does not say something, such as how you measured a result, it leaves a note like `*add: …*` for you to fill in. It never makes up your history.
- **Add a job description.** With your resume, it sets each requirement in the job description against what your resume shows, and rates each one strong, partial, weak or gap. Without a resume, it lists the requirements unrated and asks you for your resume.

## How a run goes

Whatever you ask for, a run follows the same rhythm.

1. **You ask in plain words.** You type your assistant's start word, a space, and your request. Each assistant's start word is in [the table below](#choose-your-assistant).
2. **It asks what is missing.** InterviewKit needs three things: the role (for example data analyst), the level (junior, mid-level, senior) and the stack, meaning the tools the job uses (for example Python or SQL). If your request left any out, it asks for all of them in one message. It does not guess.
3. **It tells you, in one line, what it is going to do.** For example, build a new guide, or rewrite yours.
4. **It shows you a plan and waits.** This is **the planning step**. It lists the sources it will read, grouped into small steps. If you gave no links, it searches the web and proposes sources taken only from results it actually saw. It writes no answers yet. Read the plan, then reply `continue`, or ask for changes.
5. **It writes a few answers, then stops.** Each stop has a short report: what it added, anything it could not check, and how to go on. Read what it wrote, then reply `continue` for the next few. It never starts the next step until you say so.
6. **It keeps progress notes, so you can pick up later.** Next to your guide it saves a second file, the **progress notes**, recording what is done and where to pick up. Its name ends in `.manifest.md`: for the guide `kafka-consumer-groups.md`, it is `kafka-consumer-groups.manifest.md`. In the same conversation, `continue` is all you need. In a new conversation, give it both files, as shown in [Resuming a run](documentation/prompts.md#resuming-a-run). If your assistant cannot save files, InterviewKit shows the progress notes in its reply instead, for you to copy and keep.

A stop is InterviewKit working as designed, not failing. If it cannot check a fact in a source, it leaves the fact out or marks it unverified, rather than guess.

The Kafka guide above shows this rhythm. Its run planned two steps of answers and stopped after the first, waiting for `continue`, so the guide holds the first step's answers and its progress notes show the second step still to come.

## The seven rules it always follows

These rules are written into InterviewKit, and it does not bend them. One word first: a batch is one of the small steps from [How a run goes](#how-a-run-goes), a few answers written before it stops. [The seven rules](documentation/technical-docs/the-seven-rules.md) quotes each one exactly and says what it costs you.

1. Assume the reader knows nothing: every answer teaches first, then gives the line to say.
2. Keep answers short: a long answer is split into smaller questions.
3. Work through many sources in staged batches, never all in one pass.
4. Teach a term before the answer that uses it.
5. Rewrite an existing prep document to these rules, without overwriting your file unless you explicitly ask for that exact file to be replaced.
6. Research, never guess: a claim without a source is left out or marked unverified.
7. A rewrite keeps what is yours: no invented metrics, no deleted `*add: …*` placeholders, no lost timelines or project details.

## Choose your assistant

You add InterviewKit to the assistant you already use, then start it with that assistant's start word. Each assistant decides which of its plans can use add-ons like this one. The page for your assistant shows, step by step, how to add InterviewKit and start your first guide.

| Assistant | Who can use it | How you start it | Page |
| --- | --- | --- | --- |
| Claude Code | Anyone with Claude Code: a Claude Pro, Max, Ultra, Team or Enterprise plan, or an Anthropic Console account. Not the free Claude plan. | `/interviewkit:interviewkit` (the short `/interviewkit` also worked in testing). Tested on 2026-12-23. | [Use InterviewKit in Claude Code](documentation/claude-code.md) |
| Claude.ai (web and desktop app) | The Free, Pro, Max, Ultra, Team and Enterprise plans, with code execution and file creation turned on. On Team and Enterprise, an Owner of your organization may need to allow it. | `/interviewkit`, if the list that appears when you type `/` offers it. If not, ask for it by name: "Use the InterviewKit skill to …". From the host's docs, read 2026-12-23. | [Use InterviewKit on Claude.ai](documentation/claude-web.md) |
| ChatGPT | Only the Business, Enterprise, Healthcare and Edu plans, if your workspace admin allows skills. Not Free or Plus. | `@interviewkit`. From the host's docs, read 2026-12-23. | [Use InterviewKit in ChatGPT](documentation/chatgpt-web.md) |
| Codex | Every ChatGPT plan, including Free and Go, with usage limits that vary by plan. | `$interviewkit`. Tested on 2026-12-23. | [Use InterviewKit in Codex](documentation/codex.md) |
| Antigravity | Anyone who uses Antigravity, in the App, the CLI or the IDE. | `/interviewkit`. From the host's docs, read 2026-12-23. | [Use InterviewKit in Antigravity](documentation/antigravity.md) |

Who can use each assistant comes from that assistant's own help pages, read 2026-12-23. Each page above links them. InterviewKit itself is free.

## Try it

Once InterviewKit is added, type this in Claude Code:

```text
/interviewkit:interviewkit prep me for a Lead GenAI Engineer interview
```

In another assistant, put its start word from the table above in front instead.

What comes back first: one message asking for whatever of the role, level and stack your request left out. After you answer, the plan, then a stop while it waits for you. Prompts for other situations, such as building from your own links or rewriting a document you have, are in [the prompt book](documentation/prompts.md). If something does not behave this way, see [when something goes wrong](documentation/troubleshooting.md).

## Honest limits

- It leaves out what it cannot source. Expect gaps and "unverified" notes, which are a to-do list for you.
- Without a resume, there is no part about you. That part needs your resume.
- It will not invent your history. Where only you know the answer, such as how a figure was measured, it leaves an `*add: …*` note.
- A large guide takes several turns. It stops after every step and waits for you.

[Limits and safety](documentation/technical-docs/limits-and-safety.md) lists everything InterviewKit refuses to do, and why.

## More detail

You do not need these pages to use InterviewKit. To learn how it works inside, such as the exact answer format, how the steps and progress notes work, and what it refuses to do, read [the technical docs](documentation/technical-docs/README.md). They use some technical words, and explain them.

## Changing InterviewKit

To change the skill or these pages, start with [the pages for contributors](documentation/for-contributors/README.md).

## Repository layout

```text
.claude-plugin/          the plugin and marketplace files for Claude Code
.codex-plugin/           the plugin file for Codex
.agents/plugins/         the marketplace file Codex reads
skills/interviewkit/     the skill itself: SKILL.md and its references/ folder
scripts/                 build_zips.py, which builds the upload zips for Claude.ai and ChatGPT
documentation/           the pages for users: one per assistant, prompts, troubleshooting
  technical-docs/        how InterviewKit works in detail
  for-contributors/      how to change it
  sample-output/         a real guide and its progress notes
tests/                   conformance/ checks a guide against the rules; docs/ keeps these
                         pages honest; plugin/ checks the plugin files and the zip script
LICENSE                  MIT
```

## Licence

MIT. See [LICENSE](LICENSE).
