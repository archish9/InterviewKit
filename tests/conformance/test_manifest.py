import pytest

from check_doc import check_term_order, parse_entries, parse_manifest
from conftest import read_fixture


def test_manifest_fixture_parses_all_six_sections():
    m = parse_manifest(read_fixture("example.manifest.md"))
    assert m.header["mode"] in {"build", "rewrite", "rewrite+extend"}
    assert m.sources and m.questions and m.terms and m.batches


def test_manifest_terms_feed_term_order_check():
    m = parse_manifest(read_fixture("example.manifest.md"))
    known = {q["anchor"] for q in m.questions}
    entries = parse_entries(read_fixture("conformant_entry.md"))
    assert check_term_order(entries, m.terms, known, required_terms=["X"]) == []


def test_within_section_resume_position_round_trips():
    m = parse_manifest(read_fixture("example.manifest.md"))
    assert "resume" in " ".join(m.batches[-1].keys()).lower()
    assert m.batches[-1]["resume_position"]


def test_column_orders_are_fixed():
    m = parse_manifest(read_fixture("example.manifest.md"))
    assert list(m.sources[0]) == ["url", "status", "date", "batch"]
    assert list(m.questions[0]) == ["anchor", "question", "batch", "word_count", "origin", "split_from"]
    assert list(m.batches[0]) == ["number", "scope", "status", "date", "resume_position"]


def test_terms_record_first_use_separately():
    m = parse_manifest(read_fixture("example.manifest.md"))
    assert m.terms["X"] == "what-is-x"
    assert m.terms_first_used["X"] == "what-is-x"


def test_escaped_pipe_in_a_cell_is_kept():
    md = read_fixture("example.manifest.md").replace("What is X?", r"What is X \| Y?")
    assert any(q["question"] == "What is X | Y?" for q in parse_manifest(md).questions)


def test_empty_tabled_section_parses_to_empty_list():
    md = read_fixture("example.manifest.md")
    start = md.index("## Questions")
    end = md.index("## Terms")
    md = md[:start] + "## Questions\n\n<!-- questions: none -->\n\n" + md[end:]
    assert parse_manifest(md).questions == []


def test_empty_table_with_header_only_is_empty_list():
    md = read_fixture("example.manifest.md")
    start = md.index("## Open items")
    m = parse_manifest(md[:start] + "## Open items\n\n<!-- open items: none -->\n")
    assert m.open_items == []


def test_missing_section_is_an_error():
    md = read_fixture("example.manifest.md").replace("## Terms", "## Glossary")
    with pytest.raises(ValueError, match="Terms"):
        parse_manifest(md)


def test_wrong_column_order_is_an_error():
    md = read_fixture("example.manifest.md").replace("| URL | Status | Date | Batch |", "| URL | Date | Status | Batch |")
    with pytest.raises(ValueError, match="Sources"):
        parse_manifest(md)


def test_check_document_passes_manifest_anchors_to_term_order(tmp_path):
    from check_doc import check_document
    from conftest import write_clean_doc
    manifest = tmp_path / "m.md"
    manifest.write_text(read_fixture("example.manifest.md"), encoding="utf-8")
    report = check_document(write_clean_doc(tmp_path), manifest_path=manifest)
    # "failure mode" is taught at how-x-fails (earlier batch, known anchor): no stale-row warning.
    assert not any("failure mode" in w for w in report.warnings + report.violations)
