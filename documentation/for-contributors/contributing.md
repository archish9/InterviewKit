# Contributing

This page tells you how to change the skill or these pages without breaking either. For the reasons behind the design, read [why the skill is built this way](design-decisions.md). For how the files fit together, read [how the skill is built](architecture.md).

## Run the tests

From the root of the repository, run:

```
.venv/bin/python -m pytest tests -q
```

This runs the conformance tests, which hold the skill's router and references to the format, and the documentation tests, which hold these pages to the skill. It also runs the plugin tests in `tests/plugin/`, which check the plugin files and the zip builder. Run it before you commit and again after any change under `skills/` or `documentation/`. [The conformance checker page](conformance-checker.md) describes the first group.

There is no continuous integration in this repository. Nothing runs these tests for you when you push or open a pull request, so the suite runs locally, on your machine, and the only enforcement is you running it. Treat a pass as part of finishing a change, not an extra.

## Releasing a change

Claude Code and Codex keep each installed plugin by its version number. If you change the skill but keep the old number, people who already installed InterviewKit as a plugin may never get your change. So every change to the skill ships with a new version.

When anything under `skills/interviewkit/` changes:

1. Raise `version` in both `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json`, to the same new number (for example from `1.0.0` to `1.0.1`). The test `test_versions_agree` fails if the two differ.
2. Run the tests. `test_skill_changes_come_with_a_new_plugin_version` fails, because the skill no longer matches the fingerprint recorded for any version. Its message prints the new fingerprint.
3. Add one line for the new version to `tests/plugin/skill_releases.json`, with that fingerprint. Leave the older lines as they are: the file is the record of what each version shipped.
4. Run the tests again, then rebuild the upload zips, so Claude web and ChatGPT users get the new skill too:

```
python3 scripts/build_zips.py
```

The fingerprint covers every file in `skills/interviewkit/`, so a change to a reference file counts as a change to the skill. A change to the documentation, the tests or the scripts does not need a new version.

## What the documentation tests check

The documentation tests are in `tests/docs/test_documentation_consistency.py` and `tests/docs/test_host_pages.py`, with shared helpers in `tests/docs/docs_helpers.py`. Together they are the drift test: they fail when a page and the skill stop agreeing. Here is what each kind of failure means and what to do.

| If this fails | It means | Do this |
| --- | --- | --- |
| The licence test | `LICENSE` lost its holder, year or warranty text. | Restore the text. |
| `test_skill_changes_come_with_a_new_plugin_version` (in `tests/plugin/`) | The skill changed but the plugin version did not. | Follow "Releasing a change" above. |
| A page is missing, or the list does not match the files on disk | A page was added, removed or renamed without the list `PAGES` in `docs_helpers.py`. | Add the page to the end of `PAGES`, or remove the entry. Only append. |
| The seven-rules page does not quote a rule | A rule in `SKILL.md` was edited and the quote on [the seven rules page](../technical-docs/the-seven-rules.md) was not. | Copy the rule over word for word, keeping the order. |
| The install paths, install commands or host names disagree | `references/install.md` and a host page (such as [claude-code.md](../claude-code.md)) name different paths, commands or hosts. | See "Adding a host" below. |
| A host page lost a section, a trigger, a caveat or its dated source | A required part of the page was removed, or a beginner page used a term it never explains. | The message names the page and the missing part. Put it back. |
| The shipped example fails the checker, or its pinned body changed | The example guide was edited or the checker's rules moved. | Replace the example only by a deliberate new run, and update its pinned hash with it. |
| A page owns a number it should not | A number belongs to one page and another page repeated it. | Link to the owning page instead of repeating the number. |
| A link does not resolve | A page links to a file that does not exist. | Fix the path. Links are checked relative to the page. |
| A page names a private file, or a path under the private docs folder | Material that is not published has leaked into a page. | Remove it and restate the point in your own words. |
| A page-specific coverage test (troubleshooting symptoms, limits refusals, resume red flags, prompt situations, the example's provenance and manifest repairs) | A page lost an item its test expects. | The message names the missing item. Add it to the page it belongs to. |
| The no-conftest test | A `conftest.py` was added in `tests/docs/`. | Delete it. See below. |
| The contributing page test | This page lost its mention of the drift test or of local-only enforcement. | Put it back. |

When a test fails, read its message first. Most of them name the page and the item that is wrong.

### Do not add a conftest to tests/docs

The documentation tests keep their helpers in `docs_helpers.py`, not in a `conftest.py`. A `conftest.py` in `tests/docs/` shadows the one in `tests/conformance/` and breaks conformance tests that need it. A test fails if you add one. Put shared helpers in `docs_helpers.py` instead.

## Keep the references as the single source

Each detail in the skill has one home, listed in the table at the bottom of `SKILL.md`. The skill opens a reference at the step that needs it and never restates its contents from memory. Your edits should follow the same rule:

- Change a detail in the file that owns it, and nowhere else.
- When another file needs the detail, point to the owner instead of copying it. A copy will drift.
- Do not paste a reference's rules into `SKILL.md` to save a step. The router is short on purpose.
- If you add a reference file, add a row for it to the router's table. The tests check a fixed list of reference names in `tests/conformance/test_skill_md.py`, so add the new file to that list too.

## Do not name host-specific tools in the skill

The skill runs on several hosts, and each names its tools differently. So `SKILL.md` describes what to do, such as fetch a page or write a file, and never names a tool. The test `test_skill_md_names_no_host_specific_tools` fails if `SKILL.md` contains any of these strings:

- `WebFetch`
- `WebSearch`
- `Bash(`
- `mcp__`
- `str_replace_editor`
- `Read tool`
- `Grep`
- `pytest`
- `check_doc`

If you need to say something the list blocks, describe the action instead. Say "fetch a page" and not the name of a tool. The last two strings keep the checker and the test suite out of the router, which also must not point at a `tests/` path or a path that leaves its own folder. The skill must work with nothing but its own folder. [Architecture](architecture.md) explains why.

## Adding a host

Where to install the skill is written twice: once for the skill, in `skills/interviewkit/references/install.md`, and once for readers, on that host's own page in `documentation/`, such as [claude-code.md](../claude-code.md). The tests in `tests/docs/test_host_pages.py` keep them level, and both directions must pass. Every install path, and every install command (a `marketplace add`, `plugin install` or `plugin add` line, or a `.zip` file name), in a host's section of `install.md` must appear on its host page, and every one on the host page must appear in that section. `install.md` must also name exactly the hosts in `HOST_PAGES`, plus "Any other host".

To add a host:

1. Read the host's own documentation, and note the page's URL and the date you read it. If you can, try the install for real, and note what you saw.
2. In `references/install.md`, add a section with a second-level heading, `## Host name`, with the date in parentheses after the name, as `(tested YYYY-MM-DD)` if you tried it, or `(from the host's docs, read YYYY-MM-DD, not tested)` if you did not. Under it, give the source URL, each install path or command, and how to start the skill. Put each path and command in code quotes.
3. Write the host page, `documentation/<host>.md`, for someone who has never heard of InterviewKit. Copy the shape of an existing host page: who can use it, what you need, install, start it, example prompts, what happens first, if it does not start, other ways to install, and a dated source line at the foot. Put each path and command in code quotes, spelled the same as in `install.md`.
4. Add the page to `HOST_PAGES` and `PAGES` in `tests/docs/docs_helpers.py`, and to the trigger and source tables at the top of `tests/docs/test_host_pages.py`. Link the page from the README.
5. Keep "Any other host" as the last section of `install.md`.
6. Run the suite.

The path check looks at code-quoted text that contains `skills` and either starts with a dot or has at least two slashes. Any code-quoted text of that shape in one file must also be in the other. Do not put a path that fits that shape in code quotes unless you mean it as an install path. The command check also reads the lines inside code blocks.

If you could not confirm something, say so on both pages in the same way, and keep the warning the tests look for.
