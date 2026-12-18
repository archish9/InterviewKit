import re
from pathlib import Path

from conftest import parse_frontmatter, read

SKILL = Path(__file__).resolve().parents[2] / "skills" / "interview-prep" / "SKILL.md"
REFS = ["answer-template", "research-policy", "gap-fill", "rewrite-mode",
        "part-a-resume", "jd-mapping", "manifest-format", "install"]


def text() -> str:
    return read(SKILL)


def test_skill_md_has_name_and_description_frontmatter():
    fm = parse_frontmatter(text())
    assert fm["name"] == "interview-prep"
    assert 0 < len(fm["description"]) <= 1024


def test_description_triggers_on_the_no_url_form():
    d = parse_frontmatter(text())["description"].lower()
    assert "interview" in d and "prep" in d
    assert "no url" in d or "without" in d or "just a role" in d


def test_skill_md_references_every_reference_file():
    t = text()
    table = [l for l in t.splitlines() if l.startswith("|")]
    for name in REFS:
        assert f"references/{name}.md" in t
        # each file sits in the pointer table, not only in passing prose
        assert any(f"references/{name}.md" in l for l in table), name


def test_skill_md_names_no_host_specific_tools():
    t = text()
    for tool in ["WebFetch", "WebSearch", "Bash(", "mcp__", "str_replace_editor",
                 "Read tool", "Grep", "pytest", "check_doc"]:
        assert tool not in t


def test_skill_md_states_the_batch_caps_verbatim():
    t = text()
    assert "4 sources" in t and "12 new entries" in t


def test_seven_rules_are_inline_and_distinct():
    t = text()
    cues = [
        r"zero knowledge",
        r"split",
        r"staged batches",
        r"before the answer that uses",
        r"rewrite mode",
        r"research, never guess|never guess",
        r"\*add: ",
    ]
    for c in cues:
        assert re.search(c, t, re.I), c
    numbered = re.findall(r"^[1-7]\. \*\*", t, re.M)
    assert len(numbered) == 7


def test_checker_is_never_required():
    t = text().lower()
    assert "never required" in t or "no tool is required" in t
    assert "tests/" not in t and "../" not in t
