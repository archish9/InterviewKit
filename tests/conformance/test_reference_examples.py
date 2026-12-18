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
