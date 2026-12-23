import re
from pathlib import Path

from conftest import parse_frontmatter, read

SKILL = Path(__file__).resolve().parents[2] / "skills" / "interviewkit" / "SKILL.md"
REFS = ["answer-template", "research-policy", "gap-fill", "rewrite-mode",
        "part-a-resume", "jd-mapping", "manifest-format", "install"]


def text() -> str:
    return read(SKILL)


def test_skill_md_has_name_and_description_frontmatter():
    fm = parse_frontmatter(text())
    assert fm["name"] == "interviewkit"
    assert 0 < len(fm["description"]) <= 1024


def test_description_triggers_on_the_no_url_form():
    d = parse_frontmatter(text())["description"].lower()
    assert "interview" in d and "prep" in d
    assert "even with no url" in d
    assert "prep me for a lead genai engineer interview" in d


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


RULE_CUES = [  # every cue is drawn from the rule's body, never its bold title
    r"the reader is learning the subject from this document",
    r"split it into narrower sub-questions",
    r"never read everything and write everything in one pass",
    r"a term used before its teaching entry is a defect",
    r"never overwrite.*separate output.*personal sections",
    r"could not source is left out or marked unverified",
    r"never fabricate a metric.*\*add: .*placeholder.*timeline",
]


def rule_lines():
    items = re.findall(r"^([1-7])\. (\*\*.*)$", text(), re.M)
    return {int(n): body for n, body in items}


def test_each_rule_carries_its_own_cue_on_its_own_line():
    rules = rule_lines()
    assert sorted(rules) == [1, 2, 3, 4, 5, 6, 7]
    for n, cue in enumerate(RULE_CUES, start=1):
        assert re.search(cue, rules[n], re.I), (n, cue)


def test_self_check_states_the_length_ceilings():
    t = text()
    assert "600 words" in t and "150" in t


def test_rewrite_path_and_chat_only_fallback_are_in_the_router():
    t = text().lower()
    assert "rewrite mode" in t and "references/rewrite-mode.md` first" in t
    assert "paste it back" in t and "batch 0 creates the manifest" in t


def test_checker_is_never_required():
    t = text().lower()
    assert "never required" in t or "no tool is required" in t
    assert "tests/" not in t and "../" not in t


def test_every_reference_named_in_skill_md_exists_on_disk():
    cited = re.findall(r"references/([^\s`)|]+)", text())
    assert all(re.fullmatch(r"[a-z0-9-]+\.md", c) for c in cited), cited
    named = {c[:-3] for c in cited}
    assert named == set(REFS)
    refs_dir = SKILL.parent / "references"
    on_disk = {p.stem for p in refs_dir.glob("*.md")}
    assert on_disk == named, (on_disk ^ named)


def test_old_skill_folder_is_gone():
    assert not (SKILL.parents[1] / "interview-prep").exists()
