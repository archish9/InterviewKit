# Use InterviewKit in Codex

InterviewKit turns the job you are preparing for into a study guide that teaches each topic in plain words before it gives you the answer to say in the interview. This page shows you how to add it to Codex, OpenAI's coding assistant that runs in your terminal, and how to start your first guide. It takes about five minutes.

Two words you will see below. A **skill** is a set of written instructions that an AI assistant loads when it needs them. InterviewKit is a skill. A **plugin** is a package that installs skills for you. You install InterviewKit as a plugin, so you never have to copy files by hand.

## Who can use it

Anyone who can use Codex. OpenAI's help page says Codex is included across ChatGPT plans, including Free and Go, with usage limits that vary by plan ([Using Codex with your ChatGPT plan](https://help.openai.com/articles/11369540), read 2026-12-23). Installing a plugin can also depend on your workspace settings if your account belongs to a company or school.

InterviewKit itself is free.

## What you need before you start

- **The Codex CLI, installed and signed in.** "CLI" means the version you use by typing in a terminal. If you do not have it yet, follow OpenAI's [Codex CLI page](https://learn.chatgpt.com/docs/codex/cli). On a Mac or Linux the installer is:

  ```bash
  curl -fsSL https://chatgpt.com/codex/install.sh | sh
  ```

  Then run `codex` in a terminal and choose Sign in with ChatGPT. The Codex CLI page has the Windows steps.
- **An internet connection.** Codex downloads InterviewKit from its public GitHub page, and InterviewKit reads web pages while it builds your guide.

## Install

You type these steps in a terminal, not inside Codex. Each one is a single line.

1. Tell Codex where InterviewKit lives. A **marketplace** is a list of plugins that someone publishes. InterviewKit's list lives in its GitHub project, `archish9/InterviewKit`, and holds one plugin. Run:

   ```bash
   codex plugin marketplace add archish9/InterviewKit
   ```

   In the 2026-12-23 test we saw a line that starts "Added marketplace `interviewkit`".

2. Install the plugin. The name `interviewkit@interviewkit` means "the plugin called interviewkit, from the marketplace called interviewkit". Run:

   ```bash
   codex plugin add interviewkit@interviewkit
   ```

   In the 2026-12-23 test we saw "Added plugin `interviewkit` from marketplace `interviewkit`."

3. Go to the folder where you want your guide to be saved, for example your Documents folder, and start a new Codex session there:

   ```bash
   cd ~/Documents
   ```

   ```bash
   codex
   ```

   You should see Codex's message box, waiting for you to type. OpenAI's docs say to start a new session after installing before you use a plugin, so do not reuse a session that was already open. If it asks whether to trust this folder, say yes.

If you would rather pick from a list than type commands, OpenAI's docs say you can do step 2 inside Codex instead: run `/plugins` to open the plugin browser, find InterviewKit under its marketplace, and install it there. You still need step 1 first. This browser route was not run by us.

Steps 1 and 2 were tested on 2026-12-23 with Codex CLI 0.177.4. In that test the marketplace was added from a test copy of the project, before it was published.

**Updating.** To get a newer version of InterviewKit later, remove it and install it again with the same commands. To remove it, run `codex plugin remove interviewkit@interviewkit`, then `codex plugin marketplace remove interviewkit`. Then repeat steps 1 and 2. Both removal commands were tested on 2026-12-23.

## Start it

Type `$interviewkit`, a space, and then what you want, in your own words. For example:

```text
$interviewkit prep me for a junior data analyst interview
```

`$interviewkit` was tested on 2026-12-23, sent as a single message from the terminal with `codex exec`: Codex read InterviewKit's instructions and answered as InterviewKit. OpenAI's docs say you can also run `/skills` and pick it from the list, or simply ask for interview prep in plain words: Codex may pick InterviewKit by itself when your request matches what it is for. `$interviewkit` is the same whether you installed the plugin or copied the folder by hand.

If Codex asks for your approval before it reads a web page or saves a file, approve it, or it cannot build your guide.

## Example prompts

Copy one, change the parts in angle brackets, and send it. Anything in angle brackets, like `<path to your file>`, is a placeholder for your own details. A path is where a file sits on your computer, for example `~/Documents/my-prep.md`.

### A role only

```text
$interviewkit prep me for a junior data analyst interview
```

What comes back first: one short message asking for what you left out. Here that is the stack, meaning the tools the job uses, such as SQL or Python.

### Your own links

```text
$interviewkit make me an interview study guide for a mid-level backend engineer working in Python. Use these pages as sources:
<link 1>
<link 2>
```

What comes back first: a plan that groups your links into small steps and proposes an order, then a stop while it waits for you.

### Rewrite a document you have, saved to a new file

```text
$interviewkit rewrite my interview prep document so I can learn from it. The file is <path to your file>. Save the result as a new file and leave my original alone.
```

What comes back first: a question about the role, level and stack, because this prompt names none. Your original file is never changed. The new one is saved next to it, with `.rewritten` added before `.md`.

### Add your resume

```text
$interviewkit prep me for a senior data engineer interview, Python and Spark. My resume is at <path to your resume>. Include the part about me.
```

What comes back first: a plan, then a stop. Later the guide gets a part about you, built only from what your resume says. Anything it cannot find there, such as how you measured a result, is left as a note like `*add: …*` for you to fill in. It never makes up your history.

### Add a job description

```text
$interviewkit map my resume to this job description and build me an interview prep guide. Resume: <path to your resume>. Job description: <path to the job description>.
```

What comes back first: a question about the role, level and stack, then a plan. The table that sets each requirement of the job against your resume, rated strong, partial, weak or gap, comes later, not in the first reply.

### Continue

In the same session, just type:

```text
continue
```

What comes back first: the next few answers, then another stop.

In a new session, Codex does not remember the old one, so tell it where the files are:

```text
$interviewkit continue my interview prep run. The guide is at <path to the guide> and its progress notes are at <path to the progress notes>.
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

- **`$interviewkit` does nothing special.** Make sure you started a new session after installing. Then run `/skills` and look for InterviewKit in the list.
- **The plugin seems missing.** Run `/plugins` inside Codex and check that InterviewKit is installed and turned on. In the plugin browser, Space turns an installed plugin on or off.
- **The marketplace step fails.** Check your internet connection and the spelling: `archish9/InterviewKit`.
- **It starts, but treats your message as an ordinary question.** Start your message with `$interviewkit`, and mention interview prep or a study guide.
- **It stops after the plan and seems to do nothing.** That is the planning step, waiting for you. Reply `continue`.

The `/skills` and `/plugins` checks come from OpenAI's docs.

For anything else, see [troubleshooting](troubleshooting.md).

## Other ways to install

You can copy the skill's folder into a folder Codex reads skills from, instead of using the plugin. You start it the same way, with `$interviewkit`, and you update it by copying again. This route comes from OpenAI's skills docs and was not run by us on 2026-12-23.

1. Get a copy of the InterviewKit project. Either open https://github.com/archish9/InterviewKit, choose the green Code button, then Download ZIP, and double-click the downloaded file to unzip it; or, if you use git, run:

   ```bash
   git clone https://github.com/archish9/InterviewKit
   ```

2. In a terminal, go into the project folder (for example `cd ~/Downloads/InterviewKit-main`, or `cd InterviewKit` if you used git), and copy the skill into your personal skills folder:

   ```bash
   mkdir -p ~/.agents/skills
   cp -r skills/interviewkit ~/.agents/skills/
   ```

   Nothing is printed when this works. The folder now sits at `$HOME/.agents/skills/interviewkit/`, and Codex finds it in every project.

3. Start Codex and run `/skills`. You should see InterviewKit in the list.

Two other places work too:

- For one project only, copy the folder to `.agents/skills/interviewkit/` inside that project. Codex looks there in the folder you start it in, and in each parent folder up to the top of the project.
- On a shared machine, an administrator can put skills in `/etc/codex/skills`.

Always copy the whole `interviewkit` folder, with the `references` folder inside it. The main file on its own is not enough.

## Remove it

Type the full name, with `@interviewkit`. In the 2026-12-23 test, the short name alone gave an error.

```bash
codex plugin remove interviewkit@interviewkit
```

```bash
codex plugin marketplace remove interviewkit
```

---

Source: [Plugins](https://learn.chatgpt.com/docs/plugins), [Build skills](https://learn.chatgpt.com/docs/build-skills), [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) and [Using Codex with your ChatGPT plan](https://help.openai.com/articles/11369540), read 2026-12-23. Tested on 2026-12-23 with Codex CLI 0.177.4: the two terminal install commands (with the marketplace added from a test copy of the project), and `$interviewkit`, sent with `codex exec`. The plugin browser, the new-session advice and the `/skills` list are from OpenAI's docs and were not run by us.
