# Use InterviewKit on Claude.ai

InterviewKit turns the job you are preparing for into a study guide that teaches each topic in plain words before it gives you the answer to say in the interview. This page shows you how to add it to Claude in your web browser (claude.ai) or the Claude desktop app, and how to start your first guide. You build one file on your computer, then upload it. It takes about ten minutes.

Two words you will see below. A **skill** is a set of written instructions that an AI assistant loads when it needs them. InterviewKit is a skill. A **plugin** is a package that installs skills for you. You upload InterviewKit to Claude as a plugin.

These steps come from the host's docs, read 2026-12-23, not tested in a live Claude.ai session. If a menu looks different, check the linked Claude pages at the bottom first.

## Who can use it

Anthropic's help page lists skills on the Free, Pro, Max, Ultra, Team and Enterprise plans. On a Team or Enterprise plan, an Owner of your organization decides what members can add, so you may need to ask them.

Two settings must be on, or InterviewKit cannot run:

- **On Free, Pro, Max and Ultra:** go to Settings, then Capabilities, and turn on "Code execution and file creation". In the newer settings layout it is called "Create and edit files".
- **On Team and Enterprise:** an Owner turns on code execution and file creation, and Skills, under Organization settings, then Plugins & skills, then the Policy tab.

This comes from [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), read 2026-12-23.

InterviewKit itself is free.

## What you need before you start

- **A computer, to build the upload file once.** After that, you use InterviewKit in the browser.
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

   You should see two lines, each the full location of a new file. Both are in a new folder called `dist/` inside the project. The one you need is `dist/interviewkit-claude-plugin.zip`. The other one is for ChatGPT, and you can ignore it.

3. **Open your plugins page.** Go to [claude.ai/customize/plugins/yours](https://claude.ai/customize/plugins/yours), the page [Anthropic's plugin guide](https://claude.com/docs/plugins/build) sends you to. You can also reach it from the sidebar: choose Plugins, or, if your sidebar shows Customize instead, choose Customize, then Plugins.

4. **Upload the plugin.** Choose Add, then Upload plugin, and pick `interviewkit-claude-plugin.zip` from the `dist/` folder. Anthropic's guide says that "the plugin then appears on your own account", so look for InterviewKit on your plugins page.

5. **Check that Claude can see it.** In its testing steps for claude.ai, [Anthropic's plugin guide](https://claude.com/docs/plugins/build) says: "Open a chat and ask Claude which skills it has from plugins." Do that, and look for InterviewKit in the answer. Claude's answer is a quick check, not proof: if InterviewKit is missing from it, make sure InterviewKit is still on your plugins page, then see [If it does not start](#if-it-does-not-start). Both steps come from Anthropic's guide, read on 2026-12-23; we have not tried them ourselves.

**Updating.** To get a newer version later, build the zip again with the command in step 2 and upload it again the same way.

If you also use Claude Code with the same account, Anthropic's docs say a plugin you add on claude.ai shows up there too, the next time Claude Code starts.

## Start it

Open a new chat. Type `/` in the message box. If `/interviewkit` is in the list that appears, pick it, then type what you want after it. For example:

```text
/interviewkit prep me for a junior data analyst interview
```

If the list does not offer `/interviewkit`, send the same message anyway, or ask for it by name, for example "Use the InterviewKit skill to prep me for a junior data analyst interview." Anthropic's help page says Claude picks a skill from what you ask for, and that naming the skill makes it more likely to be used. Both ways are from the host's docs, read 2026-12-23, not tested.

## Example prompts

Copy one, change the parts in angle brackets, and send it. Anything in angle brackets, like `<link 1>`, is a placeholder for your own details. When a prompt mentions a file, attach the file to the same message first, the way you attach any file in Claude.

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

Attach your prep document, then send:

```text
/interviewkit rewrite the interview prep document I attached so I can learn from it. Give me the result as a new file and leave my original alone.
```

What comes back first: a question about the role, level and stack, because this prompt names none. Your original is never changed.

### Add your resume

Attach your resume, then send:

```text
/interviewkit prep me for a senior data engineer interview, Python and Spark. My resume is attached. Include the part about me.
```

What comes back first: a plan, then a stop. Later the guide gets a part about you, built only from what your resume says. Anything it cannot find there, such as how you measured a result, is left as a note like `*add: …*` for you to fill in. It never makes up your history.

### Add a job description

Attach your resume and the job description, or paste the job description into the message, then send:

```text
/interviewkit map my resume to this job description and build me an interview prep guide. Both are attached.
```

What comes back first: a question about the role, level and stack, then a plan. The table that sets each requirement of the job against your resume, rated strong, partial, weak or gap, comes later, not in the first reply.

### Continue

In the same chat, just type:

```text
continue
```

What comes back first: the next few answers, then another stop.

In a new chat, Claude does not remember the old one. Attach the guide and its progress notes (both are explained below), then send:

```text
/interviewkit continue my interview prep run. The guide and its progress notes are attached.
```

What comes back first: a short report of where the run had stopped, then the next few answers.

More prompts, for other situations, are in [the prompt book](prompts.md). Its examples use file paths; here you attach the file instead.

## What happens first

A run goes the same way every time.

1. **It asks what is missing.** InterviewKit needs three things: the role (for example data analyst), the level (junior, mid-level, senior) and the stack. If your message left any out, it asks for all of them in one message. It does not guess.
2. **It tells you what it is going to do,** in one line. For example, build a new guide, or rewrite yours.
3. **It shows you a plan and waits.** This is the planning step. It lists the sources it will read, grouped into small steps. If you gave no links, it searches the web and proposes some. It writes no answers yet. Read the plan, then reply `continue`, or ask for changes.
4. **It writes a few answers, then stops.** Each stop has a short report: what it added, anything it could not check, and how to go on. Read what it wrote, then reply `continue` for the next few. It never starts the next step until you say so.
5. **It gives you two files:** the guide, and a second file of progress notes (a file whose name ends in `.manifest.md`, for example `kafka-consumer-groups.manifest.md`). The progress notes record what is done and where to pick up. Download both and keep them together, so you can carry on in a new chat. If Claude shows the progress notes in its reply instead of as a file, copy them into a file of your own.

It only writes what it found in a source. If it cannot check a fact, it leaves the fact out or marks it unverified, rather than guess.

To see what a finished guide looks like, open [a real guide InterviewKit made](sample-output/kafka-consumer-groups.md).

## If it does not start

- **The upload is refused.** Make sure you picked `interviewkit-claude-plugin.zip` from the `dist/` folder, not the project zip you downloaded from GitHub. If you changed files inside the project, build the zip again with the command in step 2.
- **Claude says it cannot run code or create files.** Turn on code execution and file creation, as described in [Who can use it](#who-can-use-it). Without it, the skill cannot run.
- **InterviewKit is uploaded but Claude ignores it.** Check that its switch is on in your list of plugins. Then start a new chat and name it: "Use the InterviewKit skill to…".
- **Claude answers, but not in InterviewKit's format.** InterviewKit keeps most of its detailed instructions in extra files inside the plugin, which Claude is meant to read when it needs them. Whether Claude.ai reads them was not tested. You can tell they are not being read if a reply ignores the answer format, cites no sources, or says it cannot open files. Then use this fallback. In the project folder you downloaded, open the `skills` folder, then `interviewkit`. Paste two pieces of text at the start of a new chat, then ask for your guide:
  1. From the file `SKILL.md`, the section titled "The seven non-negotiable rules".
  2. From the file `answer-template.md`, inside the `references` folder, the section titled "Entry format".

  With only those two, Claude can write answers the right way, but it will not have InterviewKit's steps for research, rewriting, your resume or the job description. Ask for a few answers at a time.
- **It stops after the plan and seems to do nothing.** That is the planning step, waiting for you. Reply `continue`.

For anything else, see [troubleshooting](troubleshooting.md).

## Other ways to install

None. On Claude.ai, uploading the plugin is the only way this page describes. If you use Claude Code as well, see [Use InterviewKit in Claude Code](claude-code.md).

---

Source: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [Plugin structure and testing](https://claude.com/docs/plugins/build) and [Plugin feature support across platforms](https://claude.com/docs/plugins/platform-support.md), read 2026-12-23. From the host's docs, read 2026-12-23, not tested.
