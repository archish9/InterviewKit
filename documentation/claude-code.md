# Use InterviewKit in Claude Code

InterviewKit turns the job you are preparing for into a study guide that teaches each topic in plain words before it gives you the answer to say in the interview. This page shows you how to add it to Claude Code, Anthropic's coding assistant that runs in your terminal, and how to start your first guide. It takes about five minutes.

Two words you will see below. A **skill** is a set of written instructions that an AI assistant loads when it needs them. InterviewKit is a skill. A **plugin** is a package that installs skills for you. You install InterviewKit as a plugin, so you never have to copy files by hand.

## Who can use it

Anyone who can use Claude Code. Claude Code needs a Claude Pro, Max, Ultra, Team or Enterprise plan, or an Anthropic Console account. The free Claude plan does not include Claude Code. This comes from Anthropic's [Claude Code setup page](https://code.claude.com/docs/en/setup), read 2026-12-23.

InterviewKit itself is free.

## What you need before you start

- **Claude Code, installed and signed in.** If you do not have it yet, open a terminal and run the command from the [setup page](https://code.claude.com/docs/en/setup). On a Mac or Linux it is:

  ```bash
  curl -fsSL https://claude.ai/install.sh | bash
  ```

  Then open a new terminal window and run:

  ```bash
  claude --version
  ```

  You should see a version number. The setup page has the Windows commands, and a guide for people who have never used a terminal.
- **An internet connection.** Claude Code downloads InterviewKit from its public GitHub page, and InterviewKit reads web pages while it builds your guide.

## Install

You type these steps inside Claude Code. Each one is a single line. These in-app steps, and the messages they describe, come from Anthropic's docs and were not run by us. The terminal commands just after them do the same job and were tested on 2026-12-23, so use those if an in-app step does not behave as described.

1. Open a terminal and go to the folder where you want your guide to be saved, for example your Documents folder:

   ```bash
   cd ~/Documents
   ```

   Then start Claude Code:

   ```bash
   claude
   ```

   You should see Claude Code's message box, waiting for you to type. If it asks whether to trust this folder, say yes.

2. Tell Claude Code where InterviewKit lives. A **marketplace** is a list of plugins that someone publishes. InterviewKit's list lives in its GitHub project, `archish9/InterviewKit`, and holds one plugin. Type:

   ```text
   /plugin marketplace add archish9/InterviewKit
   ```

   To check it worked, Anthropic's docs say to type `/plugin` and look for `interviewkit` on the Marketplaces tab.

3. Install the plugin. The name `interviewkit@interviewkit` means "the plugin called interviewkit, from the marketplace called interviewkit". Type:

   ```text
   /plugin install interviewkit@interviewkit
   ```

   Anthropic's docs say you then see an install summary. If it ends with "Plugin is now active.", you are done. If it says "Run /reload-plugins to apply.", Claude Code runs that for you.

4. Check that it is there. Type `/` on its own and look through the list. Anthropic's docs say a plugin's skills are listed as the plugin name, a colon, then the skill name, so you should see `/interviewkit:interviewkit`.

If you prefer to install from the terminal, without opening Claude Code first, these two commands do the same thing:

```bash
claude plugin marketplace add archish9/InterviewKit
```

```bash
claude plugin install interviewkit@interviewkit
```

In the 2026-12-23 test we saw "Successfully added marketplace: interviewkit" after the first, and "Successfully installed plugin: interviewkit@interviewkit (scope: user)" after the second. "Scope: user" means it works in every folder you open on this computer. Then start Claude Code with `claude`.

These two terminal commands were tested on 2026-12-23. In that test the marketplace was added from a test copy of the project, before it was published.

**Updating.** To get a newer version of InterviewKit later, remove it and install it again with the same commands. To remove it, run `claude plugin uninstall interviewkit@interviewkit`, then `claude plugin marketplace remove interviewkit`. Then repeat the two install commands above. Both removal commands were tested on 2026-12-23.

**Pick one way to install.** Use the plugin steps above or the hand-copy route in [Other ways to install](#other-ways-to-install), not both. With both, there would be two copies of InterviewKit, and what you type to start it would be unclear.

## Start it

Type `/interviewkit:interviewkit`, a space, and then what you want, in your own words. The first `interviewkit` is the plugin's name and the second is the skill's name. For example:

```text
/interviewkit:interviewkit prep me for a junior data analyst interview
```

Both `/interviewkit:interviewkit` and the shorter `/interviewkit` were tested on 2026-12-23, each sent as a single message from the terminal with `claude -p`, and both started InterviewKit. The short one works because no other skill has that name. You can also simply ask for interview prep in plain words, and Claude Code loads InterviewKit when your request matches what it is for.

Which one to type depends on how you installed it:

| You installed it | Type |
| --- | --- |
| As a plugin (the steps above) | `/interviewkit:interviewkit` (or the short `/interviewkit`) |
| By copying the folder yourself (see [Other ways to install](#other-ways-to-install)) | `/interviewkit` |

The first time InterviewKit wants to read a web page or save a file, Claude Code asks your permission. Say yes, or it cannot build your guide.

## Example prompts

Copy one, change the parts in angle brackets, and send it. Anything in angle brackets, like `<path to your file>`, is a placeholder for your own details. A path is where a file sits on your computer, for example `~/Documents/my-prep.md`.

### A role only

```text
/interviewkit:interviewkit prep me for a junior data analyst interview
```

What comes back first: one short message asking for what you left out. Here that is the stack, meaning the tools the job uses, such as SQL or Python.

### Your own links

```text
/interviewkit:interviewkit make me an interview study guide for a mid-level backend engineer working in Python. Use these pages as sources:
<link 1>
<link 2>
```

What comes back first: a plan that groups your links into small steps and proposes an order, then a stop while it waits for you.

### Rewrite a document you have, saved to a new file

```text
/interviewkit:interviewkit rewrite my interview prep document so I can learn from it. The file is <path to your file>. Save the result as a new file and leave my original alone.
```

What comes back first: a question about the role, level and stack, because this prompt names none. Your original file is never changed. The new one is saved next to it, with `.rewritten` added before `.md`.

### Add your resume

```text
/interviewkit:interviewkit prep me for a senior data engineer interview, Python and Spark. My resume is at <path to your resume>. Include the part about me.
```

What comes back first: a plan, then a stop. Later the guide gets a part about you, built only from what your resume says. Anything it cannot find there, such as how you measured a result, is left as a note like `*add: …*` for you to fill in. It never makes up your history.

### Add a job description

```text
/interviewkit:interviewkit map my resume to this job description and build me an interview prep guide. Resume: <path to your resume>. Job description: <path to the job description>.
```

What comes back first: a question about the role, level and stack, then a plan. The table that sets each requirement of the job against your resume, rated strong, partial, weak or gap, comes later, not in the first reply.

### Continue

In the same conversation, just type:

```text
continue
```

What comes back first: the next few answers, then another stop.

In a new conversation, Claude Code does not remember the old one, so tell it where the files are:

```text
/interviewkit:interviewkit continue my interview prep run. The guide is at <path to the guide> and its progress notes are at <path to the progress notes>.
```

What comes back first: a short report of where the run had stopped, then the next few answers.

More prompts, for other situations, are in [the prompt book](prompts.md).

## What happens first

A run goes the same way every time.

1. **It asks what is missing.** InterviewKit needs three things: the role (for example data analyst), the level (junior, mid-level, senior) and the stack. If your message left any out, it asks for all of them in one message. It does not guess.
2. **It tells you what it is going to do,** in one line. For example, build a new guide, or rewrite yours.
3. **It shows you a plan and waits.** This is the planning step. It lists the sources it will read, grouped into small steps. If you gave no links, it searches the web and proposes some. It writes no answers yet. Read the plan, then reply `continue`, or ask for changes.
4. **It writes a few answers, then stops.** Each stop has a short report: what it added, anything it could not check, and how to go on. Read what it wrote, then reply `continue` for the next few. It never starts the next step until you say so.
5. **It keeps two files** in the folder you started in: the guide, and a second file of progress notes (a file next to your guide whose name ends in `.manifest.md`, for example `kafka-consumer-groups.manifest.md`). The progress notes record what is done and where to pick up, so you can stop today and carry on tomorrow.

It only writes what it found in a source. If it cannot check a fact, it leaves the fact out or marks it unverified, rather than guess.

To see what a finished guide looks like, open [a real guide InterviewKit made](sample-output/kafka-consumer-groups.md).

## If it does not start

- **`/interviewkit:interviewkit` is not in the list when you type `/`.** Type `/plugin` and open the Installed tab. If InterviewKit is not listed, go back to step 2 of [Install](#install). If it is listed but turned off, select it and turn it on.
- **You installed it from the terminal while Claude Code was already open.** Type `/reload-plugins`, or close Claude Code and start it again.
- **The marketplace step fails.** Check your internet connection and the spelling: `archish9/InterviewKit`.
- **It starts, but treats your message as an ordinary question.** Start your message with `/interviewkit:interviewkit`, and mention interview prep or a study guide.
- **It stops after the plan and seems to do nothing.** That is the planning step, waiting for you. Reply `continue`.

These checks come from Anthropic's docs.

For anything else, see [troubleshooting](troubleshooting.md).

## Other ways to install

You can copy the skill's folder into Claude Code's skills folder yourself instead of using the plugin. You then start it with `/interviewkit`, and you update it by copying again. This route comes from Anthropic's skills docs and was not run by us on 2026-12-23.

1. Get a copy of the InterviewKit project. Either open https://github.com/archish9/InterviewKit, choose the green Code button, then Download ZIP, and double-click the downloaded file to unzip it; or, if you use git, run:

   ```bash
   git clone https://github.com/archish9/InterviewKit
   ```

2. In a terminal, go into the project folder (for example `cd ~/Downloads/InterviewKit-main`, or `cd InterviewKit` if you used git), and copy the skill:

   ```bash
   mkdir -p ~/.claude/skills
   cp -r skills/interviewkit ~/.claude/skills/
   ```

   Nothing is printed when this works. The skill's main file now sits at `~/.claude/skills/interviewkit/SKILL.md`, and it works in every folder you open.

3. Start Claude Code and type `/`. You should see `/interviewkit` in the list.

To use it in one project only, and share it with everyone who works on that project, copy the folder into the project instead, so the main file sits at `.claude/skills/interviewkit/SKILL.md`.

Always copy the whole `interviewkit` folder, with the `references` folder inside it. The main file on its own is not enough.

## Remove it

```bash
claude plugin uninstall interviewkit@interviewkit
```

```bash
claude plugin marketplace remove interviewkit
```

---

Source: [Install and manage plugins](https://code.claude.com/docs/en/plugins/install), [Skills](https://code.claude.com/docs/en/skills) and [Advanced setup](https://code.claude.com/docs/en/setup), read 2026-12-23. Tested on 2026-12-23: the two terminal install commands (with the marketplace added from a test copy of the project), and both `/interviewkit:interviewkit` and `/interviewkit`, sent with `claude -p`. The steps inside Claude Code, and the on-screen messages they describe, are from Anthropic's docs and were not run by us.
