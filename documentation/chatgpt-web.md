# Use InterviewKit in ChatGPT

InterviewKit turns the job you are preparing for into a study guide that teaches each topic in plain words before it gives you the answer to say in the interview. This page shows you how to add it to ChatGPT and how to start your first guide. You build one file on your computer, then upload it. It takes about ten minutes.

One word you will see below. A **skill** is a set of written instructions that an AI assistant loads when it needs them. InterviewKit is a skill, and ChatGPT lets some plans upload their own skills.

**First, check your plan.** OpenAI offers skills only on the ChatGPT Business, Enterprise, Healthcare and Edu plans. The Free and Plus plans cannot use skills, and so cannot use InterviewKit. There is no workaround. If you are on Free or Plus, this page is not for you; if you use Codex, which works on every ChatGPT plan, see [Use InterviewKit in Codex](codex.md) instead.

These steps come from the host's docs, read 2026-12-23, not tested. If a menu looks different, check the linked OpenAI pages at the bottom first.

## Who can use it

OpenAI's help page says: "Skills are available to eligible ChatGPT Business, Enterprise, Healthcare, and Edu users, subject to workspace settings and product availability." Free and Plus are not on that list.

On a company or school plan, your workspace admin decides who may use skills and who may upload them. The settings are called "Enable skills" and "Enable skill uploading". OpenAI's plugins page says uploading is off by default on Enterprise. If you cannot find the upload option in the steps below, ask your admin to turn it on for you.

This comes from [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) and [Plugins in ChatGPT](https://help.openai.com/articles/20001256), read 2026-12-23.

InterviewKit itself is free.

## What you need before you start

- **A computer, to build the upload file once.** After that, you use InterviewKit in ChatGPT.
- **Python 3.9 or newer.** Python is a free programming language; you only use it to run one command that packs InterviewKit into a zip file. To check whether you have it, open a terminal (on a Mac, the Terminal app; on Windows, PowerShell) and run:

  ```bash
  python3 --version
  ```

  You should see something like `Python 3.12.1`. If the command is not found, install Python from https://www.python.org/downloads/ and try again. On Windows, if `python3` is not found after installing, type `py` instead of `python3` in the commands below.

## Install

1. **Get a copy of the InterviewKit project.** Open https://github.com/archish9/InterviewKit, choose the green Code button, then Download ZIP. Double-click the downloaded file to unzip it. You now have a folder called something like `InterviewKit-main`. (This download is the whole project. It is not the file you upload; you make that in the next step.) If you use git, you can run this instead:

   ```bash
   git clone https://github.com/archish9/InterviewKit
   ```

2. **Build the upload file.** In a terminal, go into the project folder. For example, if it is in your Downloads folder:

   ```bash
   cd ~/Downloads/InterviewKit-main
   ```

   Then run:

   ```bash
   python3 scripts/build_zips.py
   ```

   You should see two lines, each the full location of a new file. Both are in a new folder called `dist/` inside the project. The one you need is `dist/interviewkit-skill.zip`. The other one is for Claude, and you can ignore it.

3. **Open your skills.** In ChatGPT, choose Plugins in the sidebar. In the Plugin Directory, choose the Skills tab.

4. **Upload the skill.** Choose Add, then Upload from your computer, and pick `interviewkit-skill.zip` from the `dist/` folder. ChatGPT checks the upload before it can be used. Most skills are ready as soon as that check ends. If yours is marked Needs Review, open it and read what ChatGPT says before you use it.

5. **Check it is there.** On the Skills page, look under Installed. You should see InterviewKit.

OpenAI says that availability, installation and syncing can differ between ChatGPT on the web, the desktop app and mobile. If you uploaded InterviewKit in one place and do not see it in another, upload it there too.

## Start it

Open a new chat. Type `@interviewkit`, pick InterviewKit from the list that appears, then type what you want after it. For example:

```text
@interviewkit prep me for a junior data analyst interview
```

OpenAI's plugins page says you can pick a plugin or skill directly with an `@` mention. ChatGPT can also use a skill by itself when it fits, so asking for interview prep in plain words may work too. Both are from the host's docs, read 2026-12-23, not tested.

## Example prompts

Copy one, change the parts in angle brackets, and send it. Anything in angle brackets, like `<link 1>`, is a placeholder for your own details. When a prompt mentions a file, attach the file to the same message first, the way you attach any file in ChatGPT.

### A role only

```text
@interviewkit prep me for a junior data analyst interview
```

What comes back first: one short message asking for what you left out. Here that is the stack, meaning the tools the job uses, such as SQL or Python.

### Your own links

```text
@interviewkit make me an interview study guide for a mid-level backend engineer working in Python. Use these pages as sources:
<link 1>
<link 2>
```

What comes back first: a plan that groups your links into small steps and proposes an order, then a stop while it waits for you.

### Rewrite a document you have, saved to a new file

Attach your prep document, then send:

```text
@interviewkit rewrite the interview prep document I attached so I can learn from it. Give me the result as a new file and leave my original alone.
```

What comes back first: a question about the role, level and stack, because this prompt names none. Your original is never changed.

### Add your resume

Attach your resume, then send:

```text
@interviewkit prep me for a senior data engineer interview, Python and Spark. My resume is attached. Include the part about me.
```

What comes back first: a plan, then a stop. Later the guide gets a part about you, built only from what your resume says. Anything it cannot find there, such as how you measured a result, is left as a note like `*add: …*` for you to fill in. It never makes up your history.

### Add a job description

Attach your resume and the job description, or paste the job description into the message, then send:

```text
@interviewkit map my resume to this job description and build me an interview prep guide. Both are attached.
```

What comes back first: a question about the role, level and stack, then a plan. The table that sets each requirement of the job against your resume, rated strong, partial, weak or gap, comes later, not in the first reply.

### Continue

In the same chat, just type:

```text
continue
```

What comes back first: the next few answers, then another stop.

In a new chat, ChatGPT does not remember the old one. Attach the guide and its progress notes (both are explained below), then send:

```text
@interviewkit continue my interview prep run. The guide and its progress notes are attached.
```

What comes back first: a short report of where the run had stopped, then the next few answers.

More prompts, for other situations, are in [the prompt book](prompts.md). Its examples use file paths; here you attach the file instead.

## What happens first

A run goes the same way every time.

1. **It asks what is missing.** InterviewKit needs three things: the role (for example data analyst), the level (junior, mid-level, senior) and the stack. If your message left any out, it asks for all of them in one message. It does not guess.
2. **It tells you what it is going to do,** in one line. For example, build a new guide, or rewrite yours.
3. **It shows you a plan and waits.** This is the planning step. It lists the sources it will read, grouped into small steps. If you gave no links, it searches the web and proposes some. It writes no answers yet. Read the plan, then reply `continue`, or ask for changes.
4. **It writes a few answers, then stops.** Each stop has a short report: what it added, anything it could not check, and how to go on. Read what it wrote, then reply `continue` for the next few. It never starts the next step until you say so.
5. **It gives you two files:** the guide, and a second file of progress notes (a file whose name ends in `.manifest.md`, for example `kafka-consumer-groups.manifest.md`). The progress notes record what is done and where to pick up. Download both and keep them together, so you can carry on in a new chat. If ChatGPT shows the progress notes in its reply instead of as a file, copy them into a file of your own.

It only writes what it found in a source. If it cannot check a fact, it leaves the fact out or marks it unverified, rather than guess.

To see what a finished guide looks like, open [a real guide InterviewKit made](sample-output/kafka-consumer-groups.md).

## If it does not start

- **There is no Skills tab, or no Upload from your computer.** Your plan or your workspace does not allow it. On Free and Plus, skills are not offered. On a company or school plan, ask your admin to turn on "Enable skills" and "Enable skill uploading".
- **The upload is refused.** Make sure you picked `interviewkit-skill.zip` from the `dist/` folder, not the project zip you downloaded from GitHub.
- **The skill is marked Blocked.** ChatGPT's check stopped it, and a blocked skill cannot be used. Ask your admin, and see [troubleshooting](troubleshooting.md).
- **`@interviewkit` does not appear when you type `@`.** Check that InterviewKit is under Installed on the Skills page, in the same place (web, desktop or mobile) where you are chatting. Then ask for it by name: "Use the InterviewKit skill to…".
- **It stops after the plan and seems to do nothing.** That is the planning step, waiting for you. Reply `continue`.

For anything else, see [troubleshooting](troubleshooting.md).

## Other ways to install

None. In ChatGPT, uploading the skill is the only way this page describes.

---

Source: [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) and [Plugins in ChatGPT](https://help.openai.com/articles/20001256), read 2026-12-23. From the host's docs, read 2026-12-23, not tested.
