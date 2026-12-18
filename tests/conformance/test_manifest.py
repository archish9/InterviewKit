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
    assert m.terms["X"] == "topic-what-is-x"
    assert m.terms_first_used["X"] == "topic-what-is-x"


def test_escaped_pipe_in_a_cell_is_kept():
    md = read_fixture("example.manifest.md").replace("What is X?", r"What is X \| Y?")
    assert any(q["question"] == "What is X | Y?" for q in parse_manifest(md).questions)


def test_empty_tabled_section_parses_to_empty_list():
    md = read_fixture("example.manifest.md")
    start = md.index("## Questions")
    end = md.index("## Terms")
    md = md[:start] + "## Questions\n\n<!-- questions: none -->\n\n" + md[end:]
    assert parse_manifest(md).questions == []


def test_header_only_table_is_empty_list():
    md = read_fixture("example.manifest.md")
    start, end = md.index("## Questions"), md.index("## Terms")
    header_only = "## Questions\n\n| Anchor | Question | Batch | Word count | Origin | Split from |\n| --- | --- | --- | --- | --- | --- |\n\n"
    assert parse_manifest(md[:start] + header_only + md[end:]).questions == []


def test_open_items_none_marker_is_empty_list():
    md = read_fixture("example.manifest.md")
    start = md.index("## Open items")
    assert parse_manifest(md[:start] + "## Open items\n\n<!-- open items: none -->\n").open_items == []


def test_missing_header_field_is_an_error():
    md = read_fixture("example.manifest.md").replace("| mode | build |\n", "")
    with pytest.raises(ValueError, match="mode"):
        parse_manifest(md)


def test_short_row_is_padded_but_long_row_raises():
    md = read_fixture("example.manifest.md")
    short = md.replace("| topic-what-is-x | What is X? | 1 | 62 | seed | |", "| topic-what-is-x | What is X? | 1 | 62 | seed")
    assert parse_manifest(short).questions[0]["split_from"] == ""
    long = md.replace("| topic-what-is-x | What is X? | 1 | 62 | seed | |", "| topic-what-is-x | What is X? | 1 | 62 | seed | | extra |")
    with pytest.raises(ValueError, match="Questions"):
        parse_manifest(long)


def test_missing_separator_row_is_an_error_not_silent_row_loss():
    md = read_fixture("example.manifest.md").replace("| --- | --- | --- | --- |\n| https://example.com/what-is-x", "| https://example.com/what-is-x", 1)
    with pytest.raises(ValueError, match="Sources"):
        parse_manifest(md)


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
    # "failure mode" is taught at topic-how-x-fails (earlier batch, known anchor): no stale-row warning.
    assert not any("failure mode" in w for w in report.warnings + report.violations)


def test_reference_inline_example_matches_fixture_and_parses():
    import re
    from conftest import read, FIXTURES
    ref = read(FIXTURES.parents[2] / "skills/interview-prep/references/manifest-format.md")
    example = re.search(r"```markdown\n(.*?)```", ref, re.S).group(1)
    assert example == read_fixture("example.manifest.md")
    parse_manifest(example)


from check_doc import check_failed_batch


def test_batch_with_all_sources_failed_must_emit_no_entries():
    # Review Focus 1
    m = parse_manifest(read_fixture("all_sources_failed.manifest.md"))
    violations = check_failed_batch(m)
    assert violations == []            # the fixture is the CORRECT behaviour:
    assert m.open_items                # every failure logged
    assert not m.questions             # and nothing written to the guide


def test_batch_claiming_entries_with_all_sources_failed_is_reported():
    m = parse_manifest(read_fixture("all_sources_failed.manifest.md").replace(
        "<!-- questions: none -->", "| topic-x | What is X? | 1 | 300 | seed | - |"))
    assert check_failed_batch(m) != []


def test_failure_missing_from_open_items_is_reported():
    m = parse_manifest(read_fixture("all_sources_failed.manifest.md"))
    m.open_items = []
    assert any("Open items" in v for v in check_failed_batch(m))


def test_batch_with_one_fetched_source_may_emit_entries():
    m = parse_manifest(read_fixture("example.manifest.md"))
    assert check_failed_batch(m) == []   # batch 1 has a fetched source and entries


def _failed():
    return parse_manifest(read_fixture("all_sources_failed.manifest.md"))


def test_failed_source_with_blank_batch_is_reported():
    m = _failed()
    m.sources[0]["batch"] = ""
    assert any("no batch" in v for v in check_failed_batch(m))


def test_unrecognised_status_warns():
    m = _failed()
    m.sources[0]["status"] = "failed (403)"
    out = check_failed_batch(m)
    assert any(v.startswith("warn:") and "unrecognised" in v for v in out)
    # it counts as failed: the batch is still judged all-failed
    m.questions.append({"anchor": "a", "question": "Q?", "batch": "1", "word_count": "1",
                        "origin": "seed", "split_from": ""})
    assert any("every source failed" in v for v in check_failed_batch(m))


def test_open_item_url_match_is_exact_not_substring():
    m = _failed()
    m.sources[0]["url"] = "https://example.com/paywalled"
    m.open_items = ["Failed fetch: https://example.com/paywalled-2 (403)",
                    "Failed fetch: https://example.com/gone (404)"]
    assert any("paywalled" in v for v in check_failed_batch(m))
    m.open_items[0] = "Failed fetch: https://example.com/paywalled (403)."
    assert check_failed_batch(m) == []


def test_substitute_source_row_makes_batch_not_all_failed():
    m = _failed()
    m.sources.append({"url": "https://example.com/official", "status": "fetched",
                      "date": "2026-12-18", "batch": "1"})
    m.questions.append({"anchor": "a", "question": "Q?", "batch": "1", "word_count": "100",
                        "origin": "seed", "split_from": ""})
    assert check_failed_batch(m) == []
