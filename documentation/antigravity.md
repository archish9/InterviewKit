# Use InterviewKit in Antigravity

InterviewKit turns the job you are preparing for into a study guide that teaches each topic in plain words before it gives you the answer to say in the interview. This page shows you how to add it to Google Antigravity and how to start your first guide. You copy one folder into your project. It takes about five minutes.

One word you will see below. A **skill** is a set of written instructions that an AI assistant loads when it needs them. InterviewKit is a skill. Antigravity looks for skills in a few set folders, and you put InterviewKit in one of them.

These steps come from the host's docs, read 2026-12-23, not tested. If a folder does not work, check the linked Antigravity page at the bottom first.

## Who can use it

Anyone who can use Antigravity, in the App, the CLI (the version you use by typing in a terminal) or the IDE (the code editor). Google's skills page says nothing about plans, so as far as that page goes, every Antigravity user can add skills. This comes from [Antigravity skills](https://antigravity.google/docs/skills.md), read 2026-12-23.

InterviewKit itself is free.

## What you need before you start

- **Antigravity, installed and signed in.**
- **A workspace.** That is the folder you open in Antigravity to work in, for example a folder called `my-interview-prep` in your Documents. Your guide will be saved there.

## Install

1. **Get a copy of the InterviewKit project.** Open https://github.com/archish9/InterviewKit, choose the green Code button, then Download ZIP. Double-click the downloaded file to unzip it. You now have a folder called something like `InterviewKit-main`. If you use git, you can run this instead:

   ```bash
   git clone https://github.com/archish9/InterviewKit
   ```

2. **Make a skills folder in your workspace.** Inside your workspace, Antigravity looks for skills in a folder called `.agents`, with a folder called `skills` inside it. In a terminal, go to your workspace and create them (the dot at the start of `.agents` is part of the name; it hides the folder in most file browsers):

   ```bash
   mkdir -p ~/Documents/my-interview-prep
   cd ~/Documents/my-interview-prep
   mkdir -p .agents/skills
   ```

   Nothing is printed when this works. The first line creates the workspace folder if you do not have one yet. On Windows, use File Explorer instead: create a folder called `.agents` inside your workspace folder, create a folder called `skills` inside that, and copy the `interviewkit` folder into `skills`.

3. **Copy InterviewKit in.** Still in your workspace, copy the `interviewkit` folder from the project you downloaded. Change the first path if your download is somewhere else:

   ```bash
   cp -r ~/Downloads/InterviewKit-main/skills/interviewkit .agents/skills/
   ```

   Nothing is printed when this works. The folder now sits at `<workspace-root>/.agents/skills/interviewkit/`, where `<workspace-root>` means your workspace folder. This place is the same in the App, the CLI and the IDE.

4. **Check it is there.** Open the workspace in Antigravity. In the App, type `/` in the message box. You should see `/interviewkit` in the list.

Always copy the whole `interviewkit` folder, with the `references` folder inside it. The main file on its own is not enough.

## Start it

In the App, type `/interviewkit`, a space, and then what you want, in your own words. For example:

```text
/interviewkit prep me for a junior data analyst interview
```

In the CLI, each skill becomes a slash command, so `/interviewkit` works there too. On mobile and web, type `/` in the message box and pick it. You can also name the skill in your message, or simply ask for interview prep: Antigravity reads a skill by itself when your request fits what it is for. All of this is from the host's docs, read 2026-12-23, not tested.

## Example prompts

Copy one, change the parts in angle brackets, and send it. Anything in angle brackets, like `<path to your file>`, is a placeholder for your own details. A path is where a file sits on your computer, for example `~/Documents/my-prep.md`.

### A role only

```text
/interviewkit prep me for a junior data analyst interview
```

What comes back first: one short message asking for what you left out. Here that is the stack, meaning the tools the job uses, such as SQL or Python.

### Your own links

```text
/interviewkit make me an interview study guide for a mid-level backend engineer working in Python. Use these pages as sources:
<link 1>
<link 2>
```

What comes back first: a plan that groups your links into small steps and proposes an order, then a stop while it waits for you.

### Rewrite a document you have, saved to a new file

```text
/interviewkit rewrite my interview prep document so I can learn from it. The file is <path to your file>. Save the result as a new file and leave my original alone.
```

What comes back first: a question about the role, level and stack, because this prompt names none. Your original file is never changed. The new one is saved next to it, with `.rewritten` added before `.md`.

### Add your resume

```text
/interviewkit prep me for a senior data engineer interview, Python and Spark. My resume is at <path to your resume>. Include the part about me.
```

What comes back first: a plan, then a stop. Later the guide gets a part about you, built only from what your resume says. Anything it cannot find there, such as how you measured a result, is left as a note like `*add: …*` for you to fill in. It never makes up your history.

### Add a job description

```text
/interviewkit map my resume to this job description and build me an interview prep guide. Resume: <path to your resume>. Job description: <path to the job description>.
```

What comes back first: a question about the role, level and stack, then a plan. The table that sets each requirement of the job against your resume, rated strong, partial, weak or gap, comes later, not in the first reply.

### Continue

In the same conversation, just type:

```text
continue
```

What comes back first: the next few answers, then another stop.

In a new conversation, Antigravity does not remember the old one, so tell it where the files are:

```text
/interviewkit continue my interview prep run. The guide is at <path to the guide> and its progress notes are at <path to the progress notes>.
```

What comes back first: a short report of where the run had stopped, then the next few answers.

More prompts, for other situations, are in [the prompt book](prompts.md).

## What happens first

A run goes the same way every time.

1. **It asks what is missing.** InterviewKit needs three things: the role (for example data analyst), the level (junior, mid-level, senior) and the stack. If your message left any out, it asks for all of them in one message. It does not guess.
2. **It tells you what it is going to do,** in one line. For example, build a new guide, or rewrite yours.
3. **It shows you a plan and waits.** This is the planning step. It lists the sources it will read, grouped into small steps. If you gave no links, it searches the web and proposes some. It writes no answers yet. Read the plan, then reply `continue`, or ask for changes.
4. **It writes a few answers, then stops.** Each stop has a short report: what it added, anything it could not check, and how to go on. Read what it wrote, then reply `continue` for the next few. It never starts the next step until you say so.
5. **It keeps two files** in your workspace: the guide, and a second file of progress notes (a file next to your guide whose name ends in `.manifest.md`, for example `kafka-consumer-groups.manifest.md`). The progress notes record what is done and where to pick up, so you can stop today and carry on tomorrow.

It only writes what it found in a source. If it cannot check a fact, it leaves the fact out or marks it unverified, rather than guess.

To see what a finished guide looks like, open [a real guide InterviewKit made](sample-output/kafka-consumer-groups.md).

## If it does not start

- **`/interviewkit` is not in the list.** Check the folder. Inside your workspace there should be `.agents`, then `skills`, then `interviewkit`, and inside that a file called `SKILL.md` and a folder called `references`. A common slip is one folder too many, such as `interviewkit` inside another `interviewkit`. Then reopen the workspace.
- **You opened a different folder in Antigravity.** The skill only works in the workspace you copied it into. To use it everywhere, see [Other ways to install](#other-ways-to-install).
- **It starts, but treats your message as an ordinary question.** Start your message with `/interviewkit`, and mention interview prep or a study guide.
- **It stops after the plan and seems to do nothing.** That is the planning step, waiting for you. Reply `continue`.

For anything else, see [troubleshooting](troubleshooting.md).

## Other ways to install

You can put InterviewKit in a global folder instead, so it works in every workspace. The catch is that the global folder differs by product, so the workspace folder above is the safer place to start. If a global install is not found, go back to the workspace folder.

- **App and CLI:** `~/.agents/skills/interviewkit/`. This folder is shared with other tools that read skills from it.
- **App, CLI and IDE:** `~/.gemini/config/skills/interviewkit/`. In the App, this one wins over `~/.agents/skills/` if both have a copy. The IDE does not list `~/.agents/skills/`.
- **Older places that still work:** the IDE still reads `~/.gemini/antigravity/skills/`, and the workspace folder may also be spelled `.agent/skills`, without the s.
- **CLI only:** the CLI also reads `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/`, which the App does not.

To copy InterviewKit into the global folder that every product reads, run this from the project folder you downloaded:

```bash
mkdir -p ~/.gemini/config/skills
cp -r skills/interviewkit ~/.gemini/config/skills/
```

---

Source: [Antigravity skills](https://antigravity.google/docs/skills.md), read 2026-12-23. From the host's docs, read 2026-12-23, not tested.
