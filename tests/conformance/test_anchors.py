from check_doc import (
    assign_anchors, check_anchors, check_index, parse_entries, slugify,
)
from conftest import conformant_entry_text, make_entry

EMPTY_INDEX = "<!-- INDEX:START -->\n\n<!-- INDEX:END -->\n\n"


def test_slug_rule_matches_spec():
    assert slugify("What is a token? Is it a word?") == "topic-what-is-a-token-is-it-a-word"


def test_slug_collapses_runs_and_trims():
    assert slugify("  ...Hello,   World!!  ") == "topic-hello-world"


def test_slug_truncates_near_60_chars():
    assert len(slugify("x" * 200)) <= 66


def test_slug_truncation_does_not_split_words_and_leaves_no_trailing_dash():
    s = slugify("alpha " * 30)
    assert len(s) <= 60
    assert not s.endswith("-")
    assert s.split("-")[1:] == ["alpha"] * len(s.split("-")[1:])


def test_slug_short_is_untouched_at_boundary():
    q = "a" * 54  # 'topic-' + 54 = exactly 60
    assert slugify(q) == "topic-" + q


def test_colliding_slugs_get_numeric_suffixes():
    # Review Focus 3: two questions identical in their first 60 characters
    long_a = "How do you design a production retrieval system for the web tier?"
    long_b = "How do you design a production retrieval system for the api tier?"
    assert slugify(long_a) == slugify(long_b)
    anchors = assign_anchors([long_a, long_b])
    assert anchors[0] != anchors[1]
    assert anchors[1].endswith("-2")


def test_third_collision_gets_dash_three():
    anchors = assign_anchors(["Same?", "Same?", "Same?"])
    assert anchors == ["topic-same", "topic-same-2", "topic-same-3"]


def test_colliding_entries_both_reachable_from_index():
    qs = ["How do you design a production retrieval system for the web tier?",
          "How do you design a production retrieval system for the api tier?"]
    anchors = assign_anchors(qs)
    index = "".join(f"- [{q}](#{a})\n" for q, a in zip(qs, anchors))
    md = f"<!-- INDEX:START -->\n{index}<!-- INDEX:END -->\n\n" + "".join(
        conformant_entry_text(a).replace("What is X?", q) + "\n" for q, a in zip(qs, anchors))
    entries = parse_entries(md)
    assert [e.anchor for e in entries] == anchors
    assert check_anchors(entries) == []
    assert check_index(md, entries) == []


def test_duplicate_anchor_in_document_is_reported():
    entries = [make_entry(anchor="topic-a"), make_entry(anchor="topic-a")]
    assert any("duplicate" in v.lower() for v in check_anchors(entries))


def test_missing_anchor_is_reported():
    assert any("anchor" in v.lower() for v in check_anchors([make_entry(anchor=None)]))


def test_distinct_anchors_are_clean():
    assert check_anchors([make_entry(anchor="topic-a"), make_entry(anchor="topic-b")]) == []


def test_entry_missing_from_index_is_reported():
    md = EMPTY_INDEX + conformant_entry_text("topic-a")
    assert any("index" in v.lower() for v in check_index(md, parse_entries(md)))


def test_entry_linked_in_index_is_clean():
    md = "<!-- INDEX:START -->\n- [X](#topic-a)\n<!-- INDEX:END -->\n\n" + conformant_entry_text("topic-a")
    assert check_index(md, parse_entries(md)) == []


def test_link_outside_markers_does_not_count():
    md = "[X](#topic-a)\n" + EMPTY_INDEX + conformant_entry_text("topic-a")
    assert check_index(md, parse_entries(md)) != []


def test_missing_markers_reported():
    md = conformant_entry_text("topic-a")
    assert any("marker" in v.lower() for v in check_index(md, parse_entries(md)))


def test_natural_slug_equal_to_generated_suffix_is_still_unique():
    anchors = assign_anchors(["Same", "Same", "Same 2"])
    assert len(set(anchors)) == 3
    assert anchors[:2] == ["topic-same", "topic-same-2"]


def test_truncation_cut_lands_exactly_on_dash():
    # slug is 62 chars; character at index 60 is '-', so the cut is a word boundary
    s = slugify("a" * 54 + " b")
    assert s == "topic-" + "a" * 54 and len(s) == 60


def test_truncation_cut_lands_mid_word_backs_up():
    s = slugify("a" * 20 + " " + "b" * 40)
    assert s == "topic-" + "a" * 20


def test_truncation_61_char_slug_with_dash_just_inside_cut():
    # 61-char slug; index 59 is '-', index 60 is 'b' -> back up to the dash
    s = slugify("a" * 53 + " b")
    assert s == "topic-" + "a" * 53
