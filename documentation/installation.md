# Installing the skill

This page shows you where to put the `interview-prep` skill on each host, and how to start it. Every location comes from the host's own documentation, which was read on 2026-12-18. Hosts change their layouts, so if a path does not work for you, check the linked page first.

### What you install

Install the whole `interview-prep` folder. That means `SKILL.md` and the `references/` folder next to it. Never `SKILL.md` alone: it points to eight files in `references/`, and on its own it is not enough.

## Claude Code

Source: https://code.claude.com/docs/en/skills

Recommended: put the folder at `~/.claude/skills/interview-prep/SKILL.md`. This makes the skill available in every project you open.

To start it, type `/interview-prep`, or just ask for interview prep. Claude loads the skill when your request matches its description.

Claude Code supports extra files inside a skill folder. The docs say `SKILL.md` can reference them and Claude loads them when needed, so the `references/` folder works as it is.

Other locations: to use the skill in one project only, and share it by committing it, put it at `.claude/skills/interview-prep/SKILL.md` inside that project.

## Claude.ai

Sources: https://support.claude.com/en/articles/12512180-use-skills-in-claude.md and https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

Recommended: upload the skill as a zip file.

1. Zip the `interview-prep` folder itself, so the archive holds `interview-prep/SKILL.md` and not a loose `SKILL.md` at the top. The Help Center page only says that the folder name must match the skill name and that the folder must contain a `SKILL.md`. The zip layout described here is a convention, not something that page states.
2. In the sidebar, open Plugins (or go to claude.ai/plugins), then choose Add, then Upload plugin. If your sidebar still says Customize, go to Customize, then Skills, then the plus button, then Create skill, then Upload a skill.
3. Check that the skill's switch is on.

You need a plan that offers custom skills, with code execution and file creation switched on. On individual plans that is under Settings, then Capabilities. On Team and Enterprise plans an owner controls it. Custom skills do not sync across surfaces, so this upload does not reach Claude Code or the API.

To start it, ask for interview prep in plain words. The skill's description is what triggers it.

One point is unconfirmed. The platform documentation says skills run in a virtual machine where Claude reads `SKILL.md` and any file it references, loading each file only when needed, and it lists claude.ai as supporting custom skills. So the layout is expected to work. But the Help Center page does not itself say that reference files are read on demand, and this was not tested in a live Claude.ai session.

You can tell the references are not being read if a reply ignores the entry format, cites no reference, or says it cannot open files. If code execution is off, the skill cannot run at all. In either case, paste two things at the start of your conversation, then ask for the guide:

1. The section of `SKILL.md` titled "The seven non-negotiable rules".
2. The section titled "Entry format" from `references/answer-template.md`.

With only those two, the model can write correct entries. It will not have the procedures for the manifest, research, gap-fill, rewrite, resume or job description steps, so keep each batch small.

Other locations: this page lists none, because the steps above are an upload rather than a folder path.

## Codex

Source: https://learn.chatgpt.com/docs/build-skills (the page https://developers.openai.com/codex/skills redirects there)

Recommended: for yourself, put the folder at `$HOME/.agents/skills/interview-prep/`.

To start it, in the Codex CLI or IDE extension run `/skills` or type `$interview-prep`. Codex may also pick the skill by itself when the task matches.

`SKILL.md` needs a `name` and a `description`, and this one has both. Codex supports optional `scripts/`, `references/` and `assets/` folders, so the layout carries over unchanged. An optional `agents/openai.yaml` file is not needed.

Other locations:

- For one repository, use `.agents/skills/interview-prep/` in the working directory, or in any parent directory up to the repository root.
- Admin location: `/etc/codex/skills`.

## Antigravity

Source: https://antigravity.google/docs/skills.md

Recommended: put the folder in your project at `<workspace-root>/.agents/skills/interview-prep/`. This location is the same in the App, the CLI and the IDE. Parent folders up to the repository root are also checked.

To start it, name the skill in your prompt, or in the App type `/interview-prep`. In the CLI each skill becomes a slash command. The agent also reads a skill on its own when its description fits.

The docs say files in `references/` are loaded on demand when `SKILL.md` says they are needed, so the layout carries over.

The global path differs by product, which is why the workspace path is the one to start with.

Other locations:

- Global, shared with other tools: `~/.agents/skills/interview-prep/`
- Global, Antigravity App and CLI: `~/.gemini/config/skills/interview-prep/`
- The IDE also lists a global location. The older `~/.gemini/antigravity/skills/` is still supported.
- The older workspace spelling `.agent/skills` still works.
- The CLI has extra locations of its own. If a global install is not found, fall back to the workspace location.

## Any other host

If your host has no skill folder, use its nearest instruction file. Put "The seven non-negotiable rules" and the "Entry format" section where the host loads standing instructions, for example an `AGENTS.md` or a rules file. Keep the `references/` folder somewhere the model can open by path.

This is a general fallback, not a documented install for any named host.

### About the licence

This note applies to every host above, however you install.

The `LICENSE` file lives at the root of the repository: see [LICENSE](../LICENSE). It does not travel with an installed copy of the folder, so copying `interview-prep` on its own leaves the licence behind.
