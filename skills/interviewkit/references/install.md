# Installing the skill

Where to put the skill on each host and how to start it. Read this when the user asks how to install or run it, or when a host cannot find it. Every route below was read from the host's own documentation on 2026-12-23; each carries its URL. For Claude Code and Codex, the terminal plugin commands and the triggers were also tested on 2026-12-23 (the marketplace was added from a test copy of the project, before it was published); their in-session forms and on-screen messages are from the docs, not run. The Claude.ai, ChatGPT and Antigravity routes are from the host's docs, read 2026-12-23, not tested. Hosts change these layouts, so if a route fails, check the linked page before anything else.

The unit to install is the whole `interviewkit` folder (`SKILL.md` plus its `references/` folder). Do not install `SKILL.md` alone: the router points at eight files in `references/` and is not enough by itself. The plugin routes and both upload zips carry the whole folder.

The upload zips are built from a copy of the repository with `python3 scripts/build_zips.py`, which writes both into `dist/`. It needs Python 3.9 or newer and nothing else.

## Claude Code (terminal commands and triggers tested 2026-12-23)

Sources: https://code.claude.com/docs/en/plugins/install and https://code.claude.com/docs/en/skills

Plugin route (recommended):

- Inside a Claude Code session (from the docs, not run): `/plugin marketplace add archish9/InterviewKit`, then `/plugin install interviewkit@interviewkit`. The docs say the install summary ends with "Plugin is now active." or "Run /reload-plugins to apply.".
- From a terminal (tested 2026-12-23): `claude plugin marketplace add archish9/InterviewKit`, then `claude plugin install interviewkit@interviewkit`. Observed output: "Successfully added marketplace: interviewkit" and "Successfully installed plugin: interviewkit@interviewkit (scope: user)". The docs say a session that is already open loads it after `/reload-plugins`, and a new session loads it at start.
- Invoke (tested 2026-12-23 with `claude -p`): `/interviewkit:interviewkit` followed by the request. The short `/interviewkit` also started it, because no other skill has that name. A request that matches the description also loads it.
- Remove: `claude plugin uninstall interviewkit@interviewkit`, then `claude plugin marketplace remove interviewkit`.

Hand-copied skill (no plugin):

- Personal, every project: `~/.claude/skills/interviewkit/SKILL.md`
- One project, shared by committing it: `.claude/skills/interviewkit/SKILL.md`
- Invoke: `/interviewkit`, or just ask; Claude loads the skill when the request matches its description.
- Bundled files: supported. The docs say a skill folder may hold extra files that `SKILL.md` references and Claude loads when needed.

## Claude.ai (from the host's docs, read 2026-12-23, not tested)

Sources: https://claude.com/docs/plugins/build , https://claude.com/docs/plugins/platform-support.md and https://support.claude.com/en/articles/12512180-use-skills-in-claude

- Package: upload `interviewkit-claude-plugin.zip`, written to `dist/interviewkit-claude-plugin.zip` by the build script. It holds `.claude-plugin/plugin.json` at the zip root and the skill folder beside it, which is the layout the plugin docs ask for. It has no top-level `bin/` folder, which the docs say would stop the upload.
- Upload: the plugin guide says "go to your plugins (https://claude.ai/customize/plugins/yours), select Add > Upload plugin, and select the zip", and that "The plugin then appears on your own account." The same page is reached from the sidebar: Plugins (or claude.ai/plugins), or Customize, then Plugins. The largest file Upload plugin accepts is 200 MB.
- Check: the plugin guide's testing steps for claude.ai say "Open a chat and ask Claude which skills it has from plugins." Look for InterviewKit in the answer. The answer is a quick check, not proof: if InterviewKit is missing from it, confirm the plugin is on the plugins page.
- Plans: the Help Center lists skills on Free, Pro, Max, Ultra, Team and Enterprise. On Team and Enterprise an Owner controls what members can add.
- Requirements: code execution and file creation switched on. On individual plans that is Settings, then Capabilities, "Code execution and file creation" (called "Create and edit files" in the updated layout). On Team and Enterprise it is an Owner setting under Organization settings, then Plugins & skills, then the Policy tab.
- Sync: the platform-support page says a plugin installed on a claude.ai account also appears in Claude Code as a synced plugin at the next session start. (The 2026-12-18 notes said custom skills do not sync; that was about a skill upload, not a plugin.)
- Invoke: if typing `/` offers `/interviewkit`, use it. Otherwise ask for InterviewKit by name; the Help Center says naming a skill makes Claude more likely to use it, and that Claude otherwise picks a skill from the request.
- Can it read bundled reference files? The plugin docs say a skill's `references/` folder holds documentation Claude reads when needed, and that skills load in chat. So the router-plus-references layout is expected to work. This was not tested in a live Claude.ai session.
- Fallback if references are not read (a reply that ignores the entry format, cites no reference, or says it cannot open files), or if code execution is off and the skill cannot run: paste two things directly into the start of the conversation, then ask for the guide.
  1. The section of `SKILL.md` titled "The seven non-negotiable rules".
  2. The entry format section of `references/answer-template.md` (the section titled "Entry format").
  With only those two the model can write correct entries, but it will not have the manifest, research, gap-fill, rewrite, resume or JD procedures. Say so to the user, and keep each batch small.

## ChatGPT (from the host's docs, read 2026-12-23, not tested)

Sources: https://help.openai.com/en/articles/20001066-skills-in-chatgpt and https://help.openai.com/articles/20001256

- Plans: "Skills are available to eligible ChatGPT Business, Enterprise, Healthcare, and Edu users, subject to workspace settings and product availability." Free and Plus are not on that list, so they cannot use skills. There is no workaround.
- Admin control: on Enterprise and Edu, workspace admins decide who may use and upload skills (Permissions & roles: "Enable skills", "Enable skill uploading"). The plugins page says plugin uploading is off by default for Enterprise. If the upload option is missing, the user's admin has not allowed it.
- Package: upload `interviewkit-skill.zip`, written to `dist/interviewkit-skill.zip` by the build script. It holds the `interviewkit` folder itself, so `interviewkit/SKILL.md` sits inside the archive.
- Upload: Plugins in the sidebar, then the Skills tab in the Plugin Directory, then Add, then Upload from your computer. ChatGPT scans the upload first; most are available right after the scan, some are marked Needs Review or Blocked.
- Invoke: type `@interviewkit` before the request. The plugins page documents the `@` mention for selecting a plugin or skill; ChatGPT can also pick a skill by itself when it fits.
- Surfaces: the skills page says availability, installation and syncing can differ by product and surface, and that skills in ChatGPT and Codex may need to be managed separately. A skill uploaded in one place (web, desktop or mobile) may not appear in another; upload it again there.
- The 2026-12-18 notes had no ChatGPT section. This section is new.

## Codex (terminal commands and trigger tested 2026-12-23)

Sources: https://learn.chatgpt.com/docs/plugins and https://learn.chatgpt.com/docs/build-skills (the page https://developers.openai.com/codex/skills redirects there)

Plugin route (recommended):

- From a terminal (tested 2026-12-23 with Codex CLI 0.177.4): `codex plugin marketplace add archish9/InterviewKit`, then `codex plugin add interviewkit@interviewkit`. Observed output: "Added marketplace `interviewkit` ..." and "Added plugin `interviewkit` from marketplace `interviewkit`.".
- Inside Codex (from the docs, not run): run `/plugins` to open the plugin browser and install it there. The docs say to start a new session before using it.
- Invoke (tested 2026-12-23 with `codex exec`): `$interviewkit` followed by the request. The docs say Codex may also pick the skill by itself when the task matches.
- Remove: `codex plugin remove interviewkit@interviewkit` (in the 2026-12-23 test the bare name failed: it needs the `@interviewkit` part), then `codex plugin marketplace remove interviewkit`.

Hand-copied skill (no plugin):

- Repository: `.agents/skills/interviewkit/` in the working directory, or in any parent directory up to the repository root.
- Personal: `$HOME/.agents/skills/interviewkit/`
- Admin: `/etc/codex/skills`
- Invoke: in the Codex CLI or IDE extension, run `/skills` or type `$interviewkit`.
- Format: `SKILL.md` needs `name` and `description`, which this one has. Optional `scripts/`, `references/` and `assets/` folders are supported, so the layout carries over unchanged. An optional `agents/openai.yaml` is not needed.

## Antigravity (from the host's docs, read 2026-12-23, not tested; global path inconsistent)

Source: https://antigravity.google/docs/skills.md

- Workspace (recommended, the same in the App, the CLI and the IDE): `<workspace-root>/.agents/skills/interviewkit/`. The older `.agent/skills` spelling is still supported.
- Global, App and CLI: `~/.agents/skills/interviewkit/`
- Global, App, CLI and IDE: `~/.gemini/config/skills/interviewkit/`. In the App it takes precedence over `~/.agents/skills/`. The IDE does not list `~/.agents/skills/`, and still supports the legacy `~/.gemini/antigravity/skills/`. The CLI also reads `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/`, which the App does not. So the global path differs by product. If a global install is not found, use the workspace location.
- Invoke: in the App type `/interviewkit`. In the CLI each skill becomes a slash command. On mobile and web, type `/` in the composer. Naming the skill in the prompt also works, and the agent reads a skill on its own when its description fits.
- Bundled files: the docs say files in `references/` are loaded on demand when `SKILL.md` indicates they are needed, so the layout carries over.
- Changed since 2026-12-18: the docs now list the IDE under `~/.gemini/config/skills/interviewkit/` too, and name the CLI's two extra paths.

## Any other host

If a host has no skill folder, use its nearest instruction file: put the "seven non-negotiable rules" and the "Entry format" section where the host loads standing instructions (for example an `AGENTS.md` or a rules file), and keep the `references/` folder somewhere the model can open by path. This is a general fallback, not a documented install for a named host.
