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
