from check_doc import check_blocks, check_preservation, parse_entries
from conftest import read_fixture


def test_lost_add_placeholder_is_reported():
    original = "**Metric:** *add: resolution rate*\n"
    assert any("placeholder" in v.lower() for v in check_preservation(original, "**Metric:** 92%\n"))


def test_invented_metric_is_reported():
    assert any("metric" in v.lower() for v in check_preservation("Cut setup time.\n", "Cut setup time 40%.\n"))


def test_dropped_date_is_reported():
    assert check_preservation("Dec 2016 - Apr 2025 at Crest.\n", "Several years at Crest.\n") != []


def test_already_conformant_entry_is_unchanged_by_rewrite():
    # Review Focus 5
    src = read_fixture("already_conformant_source.md")
    assert check_blocks(parse_entries(src)[0], part_a=False) == []
    assert "**How it works.**" not in src   # it uses specific middle headings, and must keep them


def test_faithful_rewrite_reports_nothing():
    original = "Dec 2016 - Apr 2025 at Crest, cut cost 30%. *add: latency*\n"
    rewritten = "**In plain words.** December 2016 to Apr 2025 at Crest; cost cut 30%. *add: latency*\n"
    assert check_preservation(original, rewritten) == []


def test_lost_percentage_and_invented_date_are_reported():
    out = check_preservation("Cut cost 30%.\n", "Cut cost in 2019.\n")
    assert any("30%" in v and "lost" in v for v in out) and any("2019" in v for v in out)


def test_list_markers_anchors_and_links_are_not_numbers():
    rewritten = '<a id="topic-q-2"></a>\n1. one\n2. two\nsee [x](#topic-q-2)\n'
    assert check_preservation("one\ntwo\n", rewritten) == []


def test_lost_bare_numbers_and_units_are_reported():
    cases = [
        ("Kala has 492 tests.\n", "Kala has a test suite.\n", "492"),
        ("TTFT improved 2.07\u00d7.\n", "TTFT improved.\n", "2.07"),
        ("Cut 116.8 s to 29.6 s.\n", "Cut per-token latency sharply.\n", "116.8"),
        ("Cut 116.8 s to 29.6 s.\n", "Cut per-token latency sharply.\n", "29.6"),
    ]
    for original, rewritten, token in cases:
        assert any(token in v and "lost" in v for v in check_preservation(original, rewritten)), token
