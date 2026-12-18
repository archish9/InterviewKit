# Installing the skill

Where to put the skill on each host and how to start it. Read this when the user asks how to install or run it, or when a host cannot find it. Every location below was read from the host's own documentation on 2026-12-18; each carries its URL. Hosts change these layouts, so if a path fails, check the linked page before anything else.

The unit to install is the whole `interview-prep` folder (`SKILL.md` plus its `references/` folder). Do not install `SKILL.md` alone: the router points at eight files in `references/` and is not enough by itself.

## Claude Code (verified 2026-12-18)

Source: https://code.claude.com/docs/en/skills

- Personal, every project: `~/.claude/skills/interview-prep/SKILL.md`
- One project, shared by committing it: `.claude/skills/interview-prep/SKILL.md`
- Invoke: type `/interview-prep`, or just ask; Claude loads the skill when the request matches its description.
- Bundled files: supported. The docs say a skill folder may hold extra files that `SKILL.md` references and Claude loads when needed.

## Claude.ai (verified 2026-12-18, one point unconfirmed)

Sources: https://support.claude.com/en/articles/12512180-use-skills-in-claude.md and https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

- Package: the cited page states only that the folder name must match the skill name and that the folder must contain a SKILL.md. The zip layout is conventional and not stated by that page: zip the `interview-prep` folder itself, so `interview-prep/SKILL.md` sits inside the archive rather than `SKILL.md` at the zip root.
- Upload: Plugins in the sidebar (or claude.ai/plugins), then Add, then Upload plugin. Where the sidebar still says Customize, go to Customize, then Skills, then +, then Create skill, then Upload a skill.
- Requirements: a plan that offers custom skills, and code execution and file creation switched on (Settings, Capabilities, on individual plans; an owner setting on Team and Enterprise). The platform overview says custom skills do not sync across surfaces, so this upload does not reach Claude Code or the API.
- Invoke: ask for interview prep in plain words. The skill's description is what triggers it. Check the skill's switch is on.
- Can it read bundled reference files? The platform documentation says skills run in a virtual machine where Claude reads `SKILL.md` and any file it references with shell commands, loading each file only when needed, and lists claude.ai as supporting custom skills. So the router-plus-references layout is expected to work. What was not verified: the Help Center page does not itself state that reference files are read on demand, and this was not tested in a live Claude.ai session.
- Fallback if references are not read (a reply that ignores the entry format, cites no reference, or says it cannot open files), or if code execution is off and the skill cannot run: paste two things directly into the start of the conversation, then ask for the guide.
  1. The section of `SKILL.md` titled "The seven non-negotiable rules".
  2. The entry format section of `references/answer-template.md` (the section titled "Entry format").
  With only those two the model can write correct entries, but it will not have the manifest, research, gap-fill, rewrite, resume or JD procedures. Say so to the user, and keep each batch small.

## Codex (verified 2026-12-18)

Source: https://learn.chatgpt.com/docs/build-skills (the page https://developers.openai.com/codex/skills redirects there)

- Repository: `.agents/skills/interview-prep/` in the working directory, or in any parent directory up to the repository root.
- Personal: `$HOME/.agents/skills/interview-prep/`
- Admin: `/etc/codex/skills`
- Invoke: in the Codex CLI or IDE extension, run `/skills` or type `$interview-prep`. Codex may also pick the skill by itself when the task matches.
- Format: `SKILL.md` needs `name` and `description`, which this one has. Optional `scripts/`, `references/` and `assets/` folders are supported, so the layout carries over unchanged. An optional `agents/openai.yaml` is not needed.

## Antigravity (verified 2026-12-18, global path inconsistent)

Source: https://antigravity.google/docs/skills.md

- Workspace: `<workspace-root>/.agents/skills/interview-prep/`. The older `.agent/skills` spelling is still supported, and parent folders up to the repository root are also checked.
- Global, shared with other tools: `~/.agents/skills/interview-prep/`
- Global, Antigravity App and CLI: `~/.gemini/config/skills/interview-prep/`. The IDE also lists it as global, with the legacy `~/.gemini/antigravity/skills/` still supported, and the CLI has extra locations of its own, so the global path differs by product. If a global install is not found, use the workspace location, which is the same in all three.
- Invoke: name the skill in the prompt, or in the App type `/interview-prep`. In the CLI each skill becomes a slash command. The agent also reads a skill on its own when its description fits.
- Bundled files: the docs say files in `references/` are loaded on demand when `SKILL.md` indicates they are needed, so the layout carries over.

## Any other host

If a host has no skill folder, use its nearest instruction file: put the "seven non-negotiable rules" and the "Entry format" section where the host loads standing instructions (for example an `AGENTS.md` or a rules file), and keep the `references/` folder somewhere the model can open by path. This is a general fallback, not a documented install for a named host.
