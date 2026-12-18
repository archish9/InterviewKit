from check_doc import check_document, main
from conftest import write_clean_doc, write_violating_doc


def test_cli_exits_nonzero_on_violating_document(tmp_path):
    assert main([str(write_violating_doc(tmp_path))]) == 1


def test_cli_exits_zero_on_clean_document(tmp_path):
    assert main([str(write_clean_doc(tmp_path))]) == 0


def test_check_document_reports_entry_count_and_violations(tmp_path):
    report = check_document(write_violating_doc(tmp_path))
    assert report.entry_count == 1
    assert report.violations


def test_part_a_flag_exempts_matching_sections(tmp_path):
    path = tmp_path / "a.md"
    path.write_text(
        "<!-- INDEX:START -->\n- [Tell](#tell-me)\n<!-- INDEX:END -->\n\n## Part A: You\n\n<a id=\"tell-me\"></a>\n### Q. Tell me about yourself\n\nJust prose.\n",
        encoding="utf-8",
    )
    assert main([str(path)]) == 1
    assert main([str(path), "--part-a", "Part A"]) == 0


def test_manifest_questions_flag_duplicates(tmp_path):
    doc = write_clean_doc(tmp_path)
    manifest = tmp_path / "m.txt"
    manifest.write_text("What is X?\n", encoding="utf-8")
    assert check_document(doc, manifest_path=manifest).violations
    assert main([str(doc), "--manifest", str(manifest)]) == 1


def test_parse_accepts_h2_and_colon_question_headings():
    """Calibration: the AI guide uses `## Q.` (128), `### Q.` (77) and `### Q:` (9)."""
    from check_doc import parse_entries
    md = (
        "## Part B\n\n## Q. C.1 Two-hash question?\n\nbody\n\n"
        "### Q: Colon question?\n\nbody\n\n### Q. Three-hash?\n\nbody\n\n"
        "## Questions to ask THEM\n\nnot an entry\n"
    )
    entries = parse_entries(md)
    assert [e.question for e in entries] == ["C.1 Two-hash question?", "Colon question?", "Three-hash?"]
    assert {e.part for e in entries} == {"Part B"}


def test_part_a_h1_covers_its_h2_subsections(tmp_path):
    """Calibration: the AI guide's `# Part A` h1 contains h2 sections (red-flag questions etc.)."""
    path = tmp_path / "a.md"
    path.write_text(
        "<!-- INDEX:START -->\n- [Q](#q)\n<!-- INDEX:END -->\n\n# Part A: You\n\n## Red flags\n\n"
        '<a id="q"></a>\n### Q. Why so long?\n\nProse only.\n',
        encoding="utf-8",
    )
    assert main([str(path)]) == 1
    assert main([str(path), "--part-a", "Part A"]) == 0


def test_citation_gate_ignores_bare_decimals_but_keeps_v_and_three_part_versions():
    """Calibration: 0.75, 2.5, 3.12 were arithmetic or product names in the real guides."""
    from check_doc import check_citation_gate
    from conftest import make_entry
    for text in ("The ratio is about 0.75 words per token.", "Learning rate 0.1 then 0.01.", "Use Python 3.12 here."):
        assert check_citation_gate(make_entry(body=text)) == [], text
    for text in ("Upgrade to v2.0 now.", "Pinned at 1.2.3 today."):
        assert check_citation_gate(make_entry(body=text)) != [], text


def test_citation_gate_skipped_for_part_a(tmp_path):
    """Calibration: Part A holds resume dates ('starting in 2014') that are not citable claims."""
    body = (
        "<!-- INDEX:START -->\n- [Q](#q)\n<!-- INDEX:END -->\n\n# Part A: You\n\n"
        '<a id="q"></a>\n### Q. Why?\n\nI started in 2014.\n'
    )
    path = tmp_path / "a.md"
    path.write_text(body, encoding="utf-8")
    assert main([str(path), "--part-a", "Part A"]) == 0
    assert any("2014" in v for v in check_document(path).violations)


def test_difference_between_frame_is_not_a_duplicate():
    """Calibration: the Python guide's 'What's the difference between X and Y?' questions
    were all flagged as duplicates of each other on the frame words alone."""
    from check_doc import check_duplicate_questions
    from conftest import make_entry
    qs = ["What is the difference between list and tuples in Python?",
          "What’s the difference between ‘is’ and ‘==’?",
          "What’s the difference between set and frozenset?"]
    assert check_duplicate_questions([make_entry(question=q) for q in qs], []) == []
    assert check_duplicate_questions([make_entry(question="What is a token?")], ["What is a token? Is it a word?"]) != []
