from check_doc import check_blocks, parse_entries
from conftest import read_fixture


def test_conformant_entry_has_no_block_violations():
    entries = parse_entries(read_fixture("conformant_entry.md"))
    assert check_blocks(entries[0], part_a=False) == []


def test_missing_interview_ready_block_is_reported():
    entries = parse_entries(read_fixture("missing_closing_block.md"))
    violations = check_blocks(entries[0], part_a=False)
    assert any("Interview-ready answer" in v for v in violations)


def test_entry_with_no_middle_heading_is_reported():
    md = '### Q. What is X?\n\n**In plain words.** A thing.\n\n**Interview-ready answer.** "A thing."\n'
    violations = check_blocks(parse_entries(md)[0], part_a=False)
    assert any("middle" in v.lower() for v in violations)


def test_part_a_entry_is_exempt_from_mandatory_blocks():
    md = '### Q. What did you do in 2015?\n\n**Say this:** Keep it short.\n'
    assert check_blocks(parse_entries(md)[0], part_a=True) == []


def test_parse_entries_extracts_fields():
    entry = parse_entries(read_fixture("conformant_entry.md"))[0]
    assert entry.anchor == "topic-what-is-x"
    assert entry.question == "What is X?"
    assert entry.part == "Part B: Concepts"
    assert entry.line_no == 4
    assert entry.middle_headings == ["How it works.", "Why it matters in practice."]


def test_specific_middle_headings_are_valid():
    md = (
        "### Q. What is X?\n\n**In plain words.** A.\n\n"
        "**Work through the arithmetic.** 2+2.\n\n"
        '**Interview-ready answer.** "A."\n'
    )
    entry = parse_entries(md)[0]
    assert entry.middle_headings == ["Work through the arithmetic."]
    assert check_blocks(entry, part_a=False) == []


def test_part_is_nearest_preceding_h1_or_h2():
    md = "# Guide\n\n## Part A: Me\n\n### Q. One?\n\nbody\n\n## Part B: Concepts\n\n### Q. Two?\n\nbody\n"
    one, two = parse_entries(md)
    assert one.part == "Part A: Me"
    assert two.part == "Part B: Concepts"


def test_entry_ends_at_next_heading_and_anchor_is_not_in_prior_body():
    md = '### Q. One?\n\nbody one\n\n<a id="two"></a>\n### Q. Two?\n\nbody two\n'
    one, two = parse_entries(md)
    assert one.anchor is None
    assert "<a id" not in one.body
    assert two.anchor == "two"


def test_fenced_code_is_not_parsed_as_entry_or_block():
    md = (
        "## Format\n\nSchematic:\n\n```markdown\n"
        "### Q. <question>\n\n**In plain words.** <text>\n\n**Interview-ready answer.** <text>\n```\n"
    )
    assert parse_entries(md) == []


def test_fenced_bold_lead_inside_entry_is_not_a_block():
    md = (
        "### Q. What is X?\n\n**In plain words.** A.\n\n```\n**Fake block.** nope\n```\n\n"
        '**Interview-ready answer.** "A."\n'
    )
    entry = parse_entries(md)[0]
    assert entry.middle_headings == []
    # a fenced "block" is content, so the middle is not empty; only the heading warning fires
    out = check_blocks(entry, part_a=False)
    assert not any("empty middle" in v for v in out)
    assert any(v.startswith("warn:") and "middle" in v for v in out)


def test_block_before_opening_is_reported():
    md = (
        "### Q. What is X?\n\n**Stray.** first.\n\n**In plain words.** A.\n\n"
        '**How it works.** B.\n\n**Interview-ready answer.** "A."\n'
    )
    violations = check_blocks(parse_entries(md)[0], part_a=False)
    assert any("must be the first block" in v for v in violations)


def test_block_after_closing_is_reported():
    md = (
        "### Q. What is X?\n\n**In plain words.** A.\n\n**How it works.** B.\n\n"
        '**Interview-ready answer.** "A."\n\n**Afterthought.** late.\n'
    )
    violations = check_blocks(parse_entries(md)[0], part_a=False)
    assert any(v.startswith("warn:") and "last block" in v for v in violations)


def test_make_entry_derives_middle_headings_from_body_override():
    from conftest import make_entry

    body = (
        "**In plain words.** A.\n\n**Custom heading.** B.\n\n"
        '**Interview-ready answer.** "A."\n'
    )
    assert make_entry(body=body).middle_headings == ["Custom heading."]


def test_empty_middle_is_a_violation():
    md = '### Q. What is X?\n\n**In plain words.** A.\n\n**Interview-ready answer.** "A."\n'
    out = check_blocks(parse_entries(md)[0], part_a=False)
    assert any("empty middle" in v and not v.startswith("warn:") for v in out)


def test_unlabeled_middle_is_a_warning_not_a_violation():
    """Calibration: 51% of the AI guide's well-formed entries have plain-paragraph middles."""
    md = (
        '### Q. What is X?\n\n**In plain words.** A.\n\nA plain paragraph that teaches.\n\n'
        '**Interview-ready answer.** "A."\n'
    )
    out = check_blocks(parse_entries(md)[0], part_a=False)
    assert out and all(v.startswith("warn:") for v in out)


def test_optional_block_after_closing_does_not_fail_the_document(tmp_path):
    from check_doc import main
    from conftest import conformant_entry_text
    path = tmp_path / "d.md"
    path.write_text(
        "<!-- INDEX:START -->\n- [X](#topic-what-is-x)\n<!-- INDEX:END -->\n\n## Part B\n\n"
        + conformant_entry_text() + "\n**Try it.** Predict the output.\n",
        encoding="utf-8",
    )
    assert main([str(path)]) == 0
