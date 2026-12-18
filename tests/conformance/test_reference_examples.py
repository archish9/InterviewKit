"""Worked examples embedded in the skill's reference files must pass the checker.

Each reference that documents the format carries a worked example; one test per
reference asserts it satisfies every rule that reference states. Later tasks
append their own tests below, using REFERENCES and `check_reference`.
"""
from pathlib import Path

from check_doc import check_document

REFERENCES = Path(__file__).resolve().parents[2] / "skills" / "interview-prep" / "references"


def check_reference(name: str):
    return check_document(REFERENCES / name)


def test_answer_template_worked_example_is_conformant():
    # the example embedded in the reference must itself pass every rule it states
    report = check_reference("answer-template.md")
    assert report.violations == []
    assert report.warnings == []
    assert report.entry_count == 1


def test_gap_fill_reference_states_the_six_step_procedure():
    # content cues only: gap-fill.md is prose guidance, not a worked guide
    text = (REFERENCES / "gap-fill.md").read_text(encoding="utf-8").lower()
    for cue in ["term inventory", "terms table", "foundational", "before first use",
                "origin", "required_terms", "load-bearing", "(see [", "5a",
                "references/answer-template.md", "references/manifest-format.md",
                "references/research-policy.md", "overflow", "open items", "cap"]:
        assert cue.lower() in text, cue
    for banned in ["tests/", "check_doc.py", "../", "conftest", "fixtures", "index:start", "index:end"]:
        assert banned not in text, banned


def test_part_a_reference_lists_all_six_red_flag_classes():
    # cues tied to each class's detection rule, not bare class names
    text = (REFERENCES / "part-a-resume.md").read_text(encoding="utf-8").lower()
    for cue in ["over three months", "adjacent pair", "today's date", "ask for months",
                "title mismatch", "headline title", "median", "consecutive", "fixed-term",
                "change of function or domain", "no stated measurement", "baseline", "how it was measured",
                "future", "do not correct it yourself"]:
        assert cue in text, cue
    for banned in ["tests/", "check_doc", "../", "conftest", "fixtures", "index:start", "index:end"]:
        assert banned not in text, banned


def test_part_a_reference_requires_asking_when_resume_is_unreadable():
    text = (REFERENCES / "part-a-resume.md").read_text(encoding="utf-8").lower()
    assert "paste" in text and ("never infer" in text or "do not infer" in text)
    assert "references/research-policy.md" in text
    assert "local-document probe" in text


def test_part_a_reference_forbids_fabrication_and_bounds_the_exemption():
    text = (REFERENCES / "part-a-resume.md").read_text(encoding="utf-8").lower()
    for cue in ["never fabricate", "team size", "exactly two things", "motive",
                "the problem a project solved", "stakeholders", "because, so, in-order-to",
                "situation, task and action", "never pick the reason",
                "is **not** exempt from anything else"]:
        assert cue in text, cue


JD = "jd-mapping.md"
BANNED_PATHS = ["tests/", "check_doc", "../", "conftest", "fixtures", "index:start", "index:end"]


def _jd_text() -> str:
    return (REFERENCES / JD).read_text(encoding="utf-8").lower()


def test_jd_reference_defines_the_mapping_table_and_bridge_lines():
    text = _jd_text()
    for cue in ["requirement", "evidence", "gap", "bridge line"]:
        assert cue in text
    for banned in BANNED_PATHS:
        assert banned not in text, banned


def test_jd_reference_bounds_bridge_lines():
    # each cue guards one clause of the bridge-line rule
    text = _jd_text()
    for cue in ["never claims experience the resume does not support",
                "because, so, in-order-to",          # no invented connective
                "including, for example",            # open enumeration
                "is not on the list",                # closed-list reasoning forbidden
                "what you would truthfully say",
                "a colon, a dash", "bare juxtaposition", "no claimed transferability",
                "no claimed plan", "*add: how "]:
        assert cue in text, cue


def test_jd_reference_defines_each_strength_rating_by_resume_evidence():
    text = _jd_text()
    for cue in ["strong:", "partial:", "weak:", "gap:",
                "a rating is a judgment", "never raised", "when in doubt, rate lower",
                "stated on the resume", "dated role or project", "naming only the tool is not strong",
                "never above weak", "decided by the resume's own words", "closed list"]:
        assert cue in text, cue


def test_jd_reference_reads_jd_by_probe_and_never_infers():
    text = _jd_text()
    for cue in ["references/research-policy.md", "local-document probe", "paste",
                "never infer", "filename", "references/part-a-resume.md"]:
        assert cue in text, cue


def test_jd_reference_makes_the_rest_of_the_guide_jd_aware():
    text = _jd_text()
    for cue in ["deep-dive", "depth", "likely probe", "references/answer-template.md",
                "references/manifest-format.md"]:
        assert cue in text, cue


def test_jd_reference_leaves_rows_unrated_without_a_resume_and_names_gaps():
    text = _jd_text()
    for cue in ["unrated, awaiting resume", "no bridge line is written",
                "put a denial in their mouth", "not rated weak to avoid naming it",
                "told by the user"]:
        assert cue in text, cue
