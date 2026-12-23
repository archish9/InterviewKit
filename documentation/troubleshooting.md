# When something goes wrong

Each entry below starts with what you see, then says why it happens and what to do. Find the one that matches, or skim the headings.

A few words used on this page. InterviewKit is a **skill**: a set of written instructions your AI assistant loads when it needs them. Some assistants install it as a **plugin**, a package that installs skills for you. Your **assistant** is the app you chat with, such as Claude Code, Claude.ai, ChatGPT, Codex or Antigravity. InterviewKit works in small **steps**: it writes a few answers, then stops and waits for you to say `continue`. The first step is **the planning step**, which only shows a plan. As it works, it keeps **progress notes**: a second file, saved next to your guide with a name that starts the same way, recording what is done and where to pick up.

Where this page suggests something InterviewKit's own instructions do not cover, it says "you can try".

## InterviewKit does not trigger

**What you see.** You ask for interview prep and get an ordinary answer. InterviewKit does not start, or "trigger".

**Why.** InterviewKit is not added to your assistant, only part of it was added, or it is added but switched off. InterviewKit is a whole folder: a main file called `SKILL.md` plus a `references` folder beside it. The main file on its own is not enough. Your wording can matter too: your assistant decides whether to start InterviewKit by comparing your request with what InterviewKit says it is for.

**What to do.**

1. Follow the install steps again on your assistant's page: [Claude Code](claude-code.md), [Claude.ai](claude-web.md), [ChatGPT](chatgpt-web.md), [Codex](codex.md) or [Antigravity](antigravity.md). Each page links to the assistant's own help pages, which change from time to time.
2. Where your assistant has an on/off switch for skills or plugins, check that InterviewKit's is on.
3. Start your message with your assistant's start word, as shown in [the prompt book](prompts.md#how-to-start-interviewkit-in-your-assistant), and mention interview prep or a study guide.

## The slash command does not appear

**What you see.** You type your assistant's start word, or the `/` that should list it, and InterviewKit is not offered. In Claude Code, Claude.ai and Antigravity the start word is a **slash command**, a word that begins with `/`. ChatGPT uses `@interviewkit` and Codex uses `$interviewkit` instead, so the same problem looks slightly different there.

**Why.** Usually InterviewKit was not added in the place your assistant looks, or your assistant has not noticed it yet. On Claude.ai, the list may simply not offer skills by name.

**What to do.** Check the one for your assistant:

- **Claude Code, `/interviewkit:interviewkit`.** Type `/plugin` and open the Installed tab. If InterviewKit is not there, install it again. If it is there but off, turn it on. If you installed it from the terminal while Claude Code was open, type `/reload-plugins` or restart Claude Code. If you copied the folder by hand instead of installing the plugin, look for `/interviewkit`. See [If it does not start in Claude Code](claude-code.md#if-it-does-not-start).
- **Claude.ai, `/interviewkit`.** If the list does not offer it, send your message anyway, or ask by name: "Use the InterviewKit skill to …". Check that InterviewKit's switch is on in your list of plugins, then start a new chat. See [If it does not start on Claude.ai](claude-web.md#if-it-does-not-start).
- **ChatGPT, `@interviewkit`.** Check that InterviewKit is under Installed on the Skills page, in the same place (web, desktop or mobile) where you are chatting. If there is no Skills tab at all, your plan, or your company or school account, does not allow skills. Then ask by name: "Use the InterviewKit skill to …". See [If it does not start in ChatGPT](chatgpt-web.md#if-it-does-not-start).
- **Codex, `$interviewkit`.** Start a new session after installing. Then run `/skills` and look for InterviewKit, and run `/plugins` to check it is installed and turned on. See [If it does not start in Codex](codex.md#if-it-does-not-start).
- **Antigravity, `/interviewkit`.** Check the folder. Inside your workspace (the folder you opened in Antigravity) there should be `.agents`, then `skills`, then `interviewkit`, holding `SKILL.md` and a `references` folder, with no extra `interviewkit` folder in between. Make sure you opened the workspace you copied it into, then reopen it. See [If it does not start in Antigravity](antigravity.md#if-it-does-not-start).

## The assistant cannot fetch pages

**What you see.** InterviewKit says it cannot open a web address you gave it.

**Why.** Some assistants, or some settings, cannot read web pages.

**What InterviewKit does.** It tries a web search that returns the page's real text, then any helper your assistant has that can fetch pages, and then asks you to paste the page. It never writes from a page's title or address alone. More detail: [what you can hand InterviewKit](technical-docs/inputs-and-hosts.md).

**What to do.** When it asks, open the page in your browser, copy its text and paste it into the chat.

## The assistant cannot write files

**What you see.** The guide appears in the reply instead of as a file, and InterviewKit shows its progress notes in full at the end of every step.

**Why.** Your assistant cannot save files, or cannot keep them between conversations. InterviewKit shows the progress notes so you can keep them yourself.

**What to do.** You can try copying the guide and the progress notes into files of your own after each step, since InterviewKit only shows them. To carry on later, paste the progress notes back and say `continue`. Without them, the run starts its plan over. More detail: [batches and resuming](technical-docs/batches-and-resuming.md).

## Reference files are not being read

**What you see.** A reply that ignores InterviewKit's answer format, names no sources, or says it cannot open files.

**Why.** InterviewKit keeps most of its detailed instructions in extra files, called reference files, in the `references` folder beside `SKILL.md`. Your assistant is meant to open them when it needs them. Some assistants may not. On Claude.ai this was not tested.

**What to do.** Use the fallback on [the Claude.ai page](claude-web.md#if-it-does-not-start). In short: from the InterviewKit project folder, paste two pieces of text at the start of a new chat, then ask for your guide. They are the section titled "The seven non-negotiable rules" from `SKILL.md`, and the section titled "Entry format" from `references/answer-template.md`. That is enough for answers written the right way. But your assistant then lacks InterviewKit's instructions for keeping progress notes, researching, adding missing basic terms, rewriting, and using your resume or a job description, so ask for a few answers at a time.

## The skill is marked Blocked in ChatGPT

**What you see.** After you upload InterviewKit to ChatGPT, it is marked Blocked, and you cannot use it.

**Why.** ChatGPT checks every skill you upload before it can be used. Blocked means that check stopped it, and a blocked skill cannot be used.

**What to do.** Ask your workspace admin. See [If it does not start in ChatGPT](chatgpt-web.md#if-it-does-not-start).

## A source returns 403 or times out

**What you see.** InterviewKit reports that a page failed. "403" is a web page's "access refused" error; a page can also be behind a paywall, need a full browser to show, time out, or no longer exist.

**What InterviewKit does.** It looks for the same material somewhere else, such as an official copy or the documentation the page was summarising. If it finds one, it reads and cites that, and notes both the failed page and the replacement. If not, it leaves the claim out and lists the failure as an open item: something not yet settled, shown in its report at the stop and kept in the progress notes. It never fills the hole from memory.

**What to do.** Read the open items in the report. You can paste the page's text, or give another source for the same topic.

## It shows a plan and then stops

**What you see.** A plan, and nothing else happens.

**Why.** That is the planning step, waiting for you. It is how InterviewKit is meant to work: it writes nothing until you approve the plan.

**What to do.** Reply `continue`, or ask for changes to the plan first.

## A step produced nothing

**What you see.** A step ends with no new answers.

**Why.** There are two reasons. Either it was the planning step, which writes no answers by design. Or every source for that step failed, so InterviewKit wrote nothing rather than write from memory, reported what failed and why, and stopped.

**What to do.** If it was the planning step, reply `continue`. If sources failed, read the list of failures, then give other sources, paste the pages' text, or tell it to drop that topic. More detail: [limits and safety](technical-docs/limits-and-safety.md) and [batches and resuming](technical-docs/batches-and-resuming.md).

## A new conversation has lost the run

**What you see.** In a new conversation, `continue` does nothing, or InterviewKit starts planning from scratch.

**Why.** A new conversation does not remember the old one. The progress notes (a file next to your guide whose name ends in `.manifest.md`, for example `kafka-consumer-groups.manifest.md`) are InterviewKit's memory.

**What to do.** Tell the new conversation where the guide and its progress notes are, or attach both, using the longer prompt in [Resuming a run](prompts.md#resuming-a-run). If your assistant cannot keep files, paste in the progress notes InterviewKit showed you. More detail: [batches and resuming](technical-docs/batches-and-resuming.md).

## It wrote a new file instead of changing mine

**What you see.** You asked for a rewrite, and your original is unchanged while a new file with `.rewritten` in its name appeared next to it.

**Why.** This is a safety rule. InterviewKit never overwrites your file unless your message names that exact file and says to overwrite it. "Rewrite my guide" is not enough.

**What to do.** If you want the original replaced, use the [Rewrite in place](prompts.md#rewrite-in-place) prompt. Even then, InterviewKit saves a copy of your original first.

## The guide says "unverified" or has `*add: …*` notes

**What you see.** Some facts are marked unverified, are missing, or the part about you (the section of questions about your own background) has notes like `*add: …*`.

**Why.** InterviewKit only writes facts it found in a source it read in this run, and never invents numbers or your history. If it cannot check a fact, it leaves it out or marks it unverified. If your resume does not say something, such as how you measured a result, it leaves an `*add: …*` note for you.

**What to do.** Fill in the `*add: …*` notes yourself. For an unverified fact, you can give a source that states it and ask InterviewKit to check it. More detail: [limits and safety](technical-docs/limits-and-safety.md) and [your resume](technical-docs/your-resume.md).

## The guide used a term before teaching it

**What you see.** An answer uses a word, such as a technical term, that the guide has not explained yet.

**Why.** It should not happen. InterviewKit's rule is to teach every term in its own short entry (one question with its answer) before any answer uses it. This is the fourth of [the seven rules](technical-docs/the-seven-rules.md).

**What to do.** You can try naming the term and the answer that uses it, and asking InterviewKit to teach the term first. Its instructions do not spell out this exact request, so treat it as a suggestion.

## It never asked for my role or stack

**What you see.** InterviewKit went straight to a plan without asking for your role, seniority (your level, such as junior or senior) or stack (the tools the job uses).

**Why.** Most often, your prompt already gave all three, so there was nothing to ask. Otherwise, your assistant may not be able to ask questions. Then InterviewKit is meant to say each guess in its report and mark it `assumed` in the run settings at the top of the progress notes, or to stop.

**What to do.** Look at the top of the progress notes for `assumed` values. If any are wrong, you can try telling InterviewKit the right role, seniority and stack before the next step. Its instructions do not describe this correction, so treat it as a suggestion. If your assistant could have asked but did not, it is not following InterviewKit's instructions, so you can try stating all three yourself at the start of your prompt.

## Still stuck

Compare what you got with [what a finished guide looks like](technical-docs/output-format.md), or open [a real guide InterviewKit made](sample-output/kafka-consumer-groups.md). For your assistant's own checks, see its page: [Claude Code](claude-code.md), [Claude.ai](claude-web.md), [ChatGPT](chatgpt-web.md), [Codex](codex.md) or [Antigravity](antigravity.md).
