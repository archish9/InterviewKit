"""Tests for the five beginner host pages and the skill's own install notes."""
import re

from docs_helpers import REPO, DOCS, SKILL_DIR, read, doc, PAGES, HOST_PAGES, code_spans, install_paths, hosts, repo_links

# The trigger each page must name, as a code span. The first one is the one
# its example prompts start with.
TRIGGERS = {
    "claude-code.md": ["/interviewkit:interviewkit", "/interviewkit"],
    "claude-web.md": ["/interviewkit"],
    "chatgpt-web.md": ["@interviewkit"],
    "codex.md": ["$interviewkit"],
    "antigravity.md": ["/interviewkit"],
}

# Where each host's own documentation lives.
HOST_DOC_DOMAINS = {
    "claude-code.md": ("code.claude.com",),
    "claude-web.md": ("claude.com", "support.claude.com"),
    "chatgpt-web.md": ("help.openai.com",),
    "codex.md": ("learn.chatgpt.com", "developers.openai.com"),
    "antigravity.md": ("antigravity.google",),
}

COMMAND_CUES = ("marketplace add", "plugin install", "plugin add", ".zip")

# Words that mean something only after the technical pages explain them.
JARGON = [r"\bbatch 0\b", r"\bmanifest", r"\bpart a\b", r"gap-fill", r"conformance"]

SITUATIONS = ["role only", "your own links", "rewrite a document", "resume",
              "job description", "continue"]

PINNED = ("600 words", "150 words", "4 sources", "12 new entries")
PRIVATE = ("AI_Interview_Master_Guide_ready", "Python Interview")


def _install_md() -> str:
    return read(SKILL_DIR / "references" / "install.md")


def _sections(text: str) -> dict:
    """Map each `## ` heading (parenthetical stripped, as hosts() does) to its body."""
    out, name = {}, None
    for line in text.splitlines():
        if line.startswith("## "):
            name = hosts(line)[0]
            out[name] = ""
        elif name is not None:
            out[name] += line + "\n"
    return out


def _fenced_lines(text: str) -> list:
    return [l.strip() for block in re.findall(r"```[^\n]*\n(.*?)```", text, re.S)
            for l in block.splitlines() if l.strip()]


def _fenced_blocks(text: str) -> list:
    return [b.strip() for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S)]


def _commands(text: str) -> set:
    found = code_spans(text) + _fenced_lines(text)
    return {s.strip() for s in found if any(c in s for c in COMMAND_CUES)}


def _headings(text: str) -> list:
    return [l.lstrip("#").strip().lower() for l in text.splitlines() if re.match(r"#{1,6} ", l)]


def _example_section(text: str) -> str:
    m = re.search(r"^## Example prompts\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    assert m, "no Example prompts section"
    return m.group(1)


def test_install_md_names_the_five_hosts_and_the_fallback():
    assert set(hosts(_install_md())) == set(HOST_PAGES) | {"Any other host"}


def test_every_host_page_is_listed():
    for page in HOST_PAGES.values():
        assert page in PAGES, page
    assert "installation.md" not in PAGES


def test_install_paths_agree_between_skill_and_pages():
    sections = _sections(_install_md())
    for host, page in HOST_PAGES.items():
        assert install_paths(sections[host]) == install_paths(doc(page)), host


def test_install_commands_agree_between_skill_and_pages():
    sections = _sections(_install_md())
    for host, page in HOST_PAGES.items():
        assert _commands(sections[host]) == _commands(doc(page)), host


def test_each_host_page_names_its_trigger():
    for page, triggers in TRIGGERS.items():
        spans = code_spans(doc(page))
        for t in triggers:
            assert t in spans, (page, t)


def test_host_pages_state_who_can_use_it_before_installing():
    for page in HOST_PAGES.values():
        heads = _headings(doc(page))
        who = next(i for i, h in enumerate(heads) if re.search(r"who can use", h))
        inst = next(i for i, h in enumerate(heads) if re.search(r"install", h))
        assert who < inst, page


def test_host_pages_have_the_shared_sections():
    needed = [r"who can use", r"^install$", r"^start it$", r"^example prompts$",
              r"^what happens first$", r"does not start"]
    for page in HOST_PAGES.values():
        h2 = [l[3:].strip().lower() for l in doc(page).splitlines() if l.startswith("## ")]
        missing = [n for n in needed if not any(re.search(n, h) for h in h2)]
        assert missing == [], (page, missing)


def test_host_pages_carry_a_dated_source():
    for page, domains in HOST_DOC_DOMAINS.items():
        t = doc(page)
        assert "2026-12-23" in t, page
        linked = re.findall(r"https://([^/\s)>]+)", t)
        assert any(h == d or h.endswith("." + d) for h in linked for d in domains), page


def test_tested_and_untested_hosts_say_which_they_are():
    for page in ("claude-code.md", "codex.md"):
        assert "Tested on 2026-12-23" in doc(page), page
    for page in ("claude-web.md", "chatgpt-web.md", "antigravity.md"):
        t = doc(page).lower()
        assert "not tested" in t, page
        assert "from the host's docs, read 2026-12-23" in t, page


def test_host_page_prompts_cover_the_situations():
    for page in HOST_PAGES.values():
        section = _example_section(doc(page))
        subheads = " ".join(l.lower() for l in section.splitlines() if l.startswith("### "))
        missing = [s for s in SITUATIONS if s not in subheads]
        assert missing == [], (page, missing)


def test_host_page_prompts_start_with_the_trigger():
    for page, triggers in TRIGGERS.items():
        blocks = _fenced_blocks(_example_section(doc(page)))
        assert len(blocks) >= len(SITUATIONS), page
        for b in blocks:
            assert b == "continue" or b.startswith(triggers[0] + " "), (page, b)


def test_host_page_prompts_say_what_comes_back_first():
    for page in HOST_PAGES.values():
        section = _example_section(doc(page))
        parts = re.split(r"^### ", section, flags=re.M)[1:]
        for part in parts:
            assert "what comes back first" in part.lower(), (page, part.splitlines()[0])


def test_chatgpt_page_says_free_and_plus_cannot_use_it_and_offers_no_workaround():
    t = doc("chatgpt-web.md")
    head = t[:t.index("## Install")]
    assert "Free" in head and "Plus" in head
    assert "no workaround" in head.lower()
    assert "custom gpt" not in t.lower()


def test_untested_hosts_keep_the_caveats():
    assert "differs by product" in doc("antigravity.md").lower()
    web = doc("claude-web.md").lower()
    assert "code execution" in web
    assert "the seven non-negotiable rules" in web and "entry format" in web


# Beginner pages other than the host pages, held to the same plain-words rule.
BEGINNER_PAGES = ("prompts.md", "troubleshooting.md")


def _prose(text: str) -> str:
    """The text a reader reads as words: fenced code blocks and inline code spans removed."""
    text = re.sub(r"```[^\n]*\n.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]+`", "", text)


def test_prose_drops_fenced_blocks_and_code_spans():
    sample = "Keep this.\n\n```text\nmanifest here\n```\n\nA file `x.manifest.md` and more prose.\n"
    out = _prose(sample)
    assert "manifest" not in out
    assert "Keep this." in out and "and more prose." in out


def test_host_pages_teach_before_jargon():
    for page in list(HOST_PAGES.values()) + list(BEGINNER_PAGES):
        t = _prose(doc(page))
        found = [j for j in JARGON if re.search(j, t, re.I)]
        assert found == [], (page, found)


def test_readme_teaches_before_jargon():
    t = _prose(read(REPO / "README.md"))
    found = [j for j in JARGON if re.search(j, t, re.I)]
    assert found == [], found


def _h2_section(text: str, pattern: str) -> str:
    m = re.search(rf"^## [^\n]*{pattern}[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M | re.I)
    assert m, pattern
    return m.group(1)


def test_resuming_pages_name_the_progress_notes_file_once_in_code():
    sections = {
        "prompts.md": _h2_section(doc("prompts.md"), "resuming a run"),
        "troubleshooting.md": _h2_section(doc("troubleshooting.md"), "lost the run"),
    }
    for page in HOST_PAGES.values():
        sections[page] = doc(page)
    for page, text in sections.items():
        assert "`.manifest.md`" in text, page
        assert "`kafka-consumer-groups.manifest.md`" in text, page


def test_troubleshooting_explains_a_blocked_chatgpt_skill():
    section = _h2_section(doc("troubleshooting.md"), "marked blocked in chatgpt")
    low = section.lower()
    for cue in ("what you see", "why", "what to do", "admin"):
        assert cue in low, cue
    assert "chatgpt-web.md" in [l.split("#")[0] for l in repo_links(section)]


def test_prompts_page_shows_each_hosts_trigger():
    # each host has its own table row, naming its trigger and linking its page
    rows = [l for l in doc("prompts.md").splitlines() if l.startswith("|")]
    for page, triggers in TRIGGERS.items():
        mine = [r for r in rows if f"]({page})" in r
                and not any(f"]({other})" in r for other in TRIGGERS if other != page)]
        assert len(mine) == 1, (page, mine)
        assert f"`{triggers[0]}`" in mine[0], (page, triggers[0])


def test_troubleshooting_covers_a_missing_slash_command_for_every_host():
    t = doc("troubleshooting.md")
    m = re.search(r"^## [^\n]*the slash command does not appear[^\n]*\n(.*?)(?=^## |\Z)", t, re.S | re.M | re.I)
    assert m, "no 'the slash command does not appear' section"
    links = [l.split("#")[0] for l in repo_links(m.group(1))]
    for page, triggers in TRIGGERS.items():
        assert page in links, page
        assert f"`{triggers[0]}`" in m.group(1), (page, triggers[0])


def test_host_pages_link_cleanly_and_own_no_pinned_numbers():
    for page in HOST_PAGES.values():
        t = doc(page)
        for target in repo_links(t):
            assert not target.startswith("docs/") and "/docs/" not in target, (page, target)
            assert (DOCS / page).parent.joinpath(target.split("#")[0]).resolve().exists(), (page, target)
        for owned in PINNED:
            assert owned not in t, (page, owned)
        for name in PRIVATE:
            assert name not in t, (page, name)
        assert "troubleshooting.md" in repo_links(t), page


def test_tested_pages_separate_what_was_run_from_what_the_docs_say():
    # Only the terminal commands and the triggers were run on 2026-12-23; the
    # in-app forms and on-screen messages come from the host's docs.
    for page, docs_owner in (("claude-code.md", "Anthropic's docs"), ("codex.md", "OpenAI's docs")):
        t = doc(page)
        assert "not run by us" in t, page
        assert docs_owner in t, page
        assert "All of these steps were tested" not in t, page
    head = _install_md().split("## Claude.ai")[0]
    assert "from the docs, not run" in head
    # no heading claims the whole route was tested
    assert not re.search(r"^## [^\n]*\(tested 2026-12-23\)$", _install_md(), re.M)
