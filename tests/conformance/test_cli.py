from check_doc import check_document, main
from conftest import read_fixture, write_clean_doc, write_violating_doc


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
    manifest = tmp_path / "m.md"
    # same question under a different anchor: an earlier-batch row
    manifest.write_text(
        read_fixture("example.manifest.md").replace("| topic-what-is-x | What is X?", "| earlier-x | What is X?"),
        encoding="utf-8",
    )
    assert check_document(doc, manifest_path=manifest).violations
    assert main([str(doc), "--manifest", str(manifest)]) == 1


def test_post_batch_manifest_rows_for_checked_entries_do_not_self_match(tmp_path):
    doc = write_clean_doc(tmp_path)
    manifest = tmp_path / "m.md"
    manifest.write_text(read_fixture("example.manifest.md"), encoding="utf-8")  # lists topic-what-is-x
    assert not any("near-duplicate" in v for v in check_document(doc, manifest_path=manifest).violations)


def test_malformed_manifest_exits_2_not_1(tmp_path, capsys):
    doc = write_clean_doc(tmp_path)
    manifest = tmp_path / "m.md"
    manifest.write_text(
        read_fixture("example.manifest.md").replace("| URL | Status | Date | Batch |", "| URL | Date | Status | Batch |"),
        encoding="utf-8",
    )
    assert main([str(doc), "--manifest", str(manifest)]) == 2
    assert "Sources" in capsys.readouterr().err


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


def test_citation_gate_ignores_bare_decimals_but_keeps_versions():
    """Calibration: 0.75, 2.5, 3.12 were arithmetic or product names in the real guides."""
    from check_doc import check_citation_gate
    from conftest import make_entry
    for text in ("The ratio is about 0.75 words per token.", "Learning rate 0.1 then 0.01."):
        assert check_citation_gate(make_entry(body=text)) == [], text
    for text in ("Upgrade to v2.0 now.", "Pinned at 1.2.3 today.", "Use Python 3.12 here.",
                 "GPT-4.1 handles it.", "Llama 3.3 is open."):
        assert check_citation_gate(make_entry(body=text)) != [], text


def test_part_a_skips_only_years_in_citation_gate(tmp_path):
    """Part A years are resume dates; money, percentages and versions are still gated."""
    def doc(text):
        path = tmp_path / "a.md"
        path.write_text(
            "<!-- INDEX:START -->\n- [Q](#q)\n<!-- INDEX:END -->\n\n# Part A: You\n\n"
            f'<a id="q"></a>\n### Q. Why?\n\n{text}\n', encoding="utf-8")
        return path
    assert main([str(doc("I started in 2014.")), "--part-a", "Part A"]) == 0
    for claim in ("I earned $90,000.", "I cut cost 40%.", "I ran Python 3.12."):
        assert main([str(doc(claim)), "--part-a", "Part A"]) == 1, claim
    assert any("2014" in v for v in check_document(doc("I started in 2014.")).violations)


def test_empty_part_a_prefix_is_rejected(tmp_path):
    import pytest
    with pytest.raises(SystemExit):
        main([str(write_clean_doc(tmp_path)), "--part-a", ""])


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


def test_clean_guide_with_all_sources_failed_manifest_fails(tmp_path, capsys):
    doc = write_clean_doc(tmp_path)
    manifest = tmp_path / "m.md"
    manifest.write_text(read_fixture("all_sources_failed.manifest.md"), encoding="utf-8")
    # The manifest records no entries, so only the guide's own entries could contradict it:
    # add a Questions row for batch 1, as a batch that wrongly emitted entries would.
    manifest.write_text(manifest.read_text().replace(
        "<!-- questions: none -->", "| topic-what-is-x | What is X? | 1 | 62 | seed | |"), encoding="utf-8")
    assert any("every source failed" in v for v in check_document(doc, manifest_path=manifest).violations)
    assert main([str(doc), "--manifest", str(manifest)]) == 1
    assert "every source failed" in capsys.readouterr().out


def test_all_failed_manifest_with_unrecognised_status_only_warns_when_logged(tmp_path):
    doc = write_clean_doc(tmp_path)
    manifest = tmp_path / "m.md"
    manifest.write_text(read_fixture("all_sources_failed.manifest.md").replace(
        "| failed |", "| failed (403) |"), encoding="utf-8")
    report = check_document(doc, manifest_path=manifest)
    assert any("unrecognised" in w for w in report.warnings)
    assert not any("unrecognised" in v for v in report.violations)


def test_original_flag_runs_the_preservation_comparison(tmp_path, capsys):
    doc = write_clean_doc(tmp_path)
    original = tmp_path / "orig.md"
    original.write_text("Led a team of 12 in March 2019, cut cost 40%. *add: your number*\n", encoding="utf-8")
    assert main([str(doc), "--original", str(original)]) == 1
    out = capsys.readouterr().out
    assert "placeholder lost in rewrite" in out and "metric lost in rewrite" in out
    faithful = tmp_path / "same.md"
    faithful.write_text(doc.read_text(encoding="utf-8"), encoding="utf-8")
    assert main([str(doc), "--original", str(faithful)]) == 0
