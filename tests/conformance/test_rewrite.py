from check_doc import check_blocks, check_preservation, parse_entries
from conftest import read_fixture


def test_lost_add_placeholder_is_reported():
    original = "**Metric:** *add: resolution rate*\n"
    assert any("placeholder" in v.lower() for v in check_preservation(original, "**Metric:** 92%\n"))


def test_invented_metric_is_reported():
    assert any("metric" in v.lower() for v in check_preservation("Cut setup time.\n", "Cut setup time 40%.\n"))


def test_dropped_date_is_reported():
    assert check_preservation("Dec 2016 - Apr 2025 at Crest.\n", "Several years at Crest.\n") != []


def test_specific_heading_entry_is_already_conformant():
    # Weak by design: no rewrite function exists to call, because a model following the prose
    # does the rewriting. This only guards the fixture. Review Focus 5 (leave a conformant
    # entry alone) is really guarded by section 4a of references/rewrite-mode.md and by the
    # acceptance runs recorded in the task report.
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


def test_numbers_with_attached_units_are_reported():
    cases = [("p95 200ms", "200ms"), ("cut 10x", "10x"), ("a 30-day plan", "30"),
             ("8GB, 40k users", "8GB"), ("8GB, 40k users", "40k"), ("2.5M rows", "2.5M"),
             ("3-4 weeks", "4"), ("p95 under load", "p95")]
    for original, token in cases:
        out = check_preservation(original + "\n", "A rewritten line.\n")
        assert any(token in v and "lost" in v for v in out), (original, out)


def test_multiplier_sign_variants_match():
    assert check_preservation("TTFT 2.07\u00d7 faster.\n", "TTFT 2.07x faster.\n") == []
