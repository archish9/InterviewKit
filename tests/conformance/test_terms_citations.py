from check_doc import check_citation_gate, check_duplicate_questions, check_term_order
from conftest import make_entry

PREFILL = {"prefill": "topic-prefill-vs-decode"}


def _user():
    return make_entry(
        anchor="topic-latency", question="Why is the first token slow?",
        body="**In plain words.** The wait comes from prefill work.\n\n"
             "**How it works.** The model reads the prompt first.\n\n"
             "**Interview-ready answer.** \"Prefill dominates time to first token.\"\n",
    )


def _teacher():
    return make_entry(
        anchor="topic-prefill-vs-decode", question="What is prefill versus decode?",
        body="**In plain words.** Prefill reads the prompt; decode writes the reply.\n\n"
             "**How it works.** Prefill runs in parallel.\n\n"
             "**Interview-ready answer.** \"Prefill reads, decode writes.\"\n",
    )


entries = [_user(), _teacher()]
entries_in_right_order = [_teacher(), _user()]


def test_term_used_before_it_is_taught_is_reported():
    violations = check_term_order(entries, PREFILL)
    assert any("prefill" in v for v in violations)


def test_term_taught_before_use_is_clean():
    assert check_term_order(entries_in_right_order, PREFILL) == []


def test_term_taught_in_earlier_batch_with_known_anchor_is_clean():
    assert check_term_order([_user()], PREFILL, known_anchors={"topic-prefill-vs-decode"}) == []


def test_unknown_teaching_anchor_is_a_warning_not_a_violation():
    out = check_term_order([_user()], PREFILL)
    assert len(out) == 1 and out[0].startswith("warn:") and "topic-prefill-vs-decode" in out[0]


def test_term_used_with_no_terms_row_is_a_violation():
    out = check_term_order([_user()], {}, required_terms=["prefill"])
    assert len(out) == 1 and not out[0].startswith("warn:") and "no row" in out[0]


def test_required_term_with_a_row_or_unused_is_clean():
    assert check_term_order([_teacher()], PREFILL, known_anchors={"topic-prefill-vs-decode"}, required_terms=["prefill"]) == []
    assert check_term_order([_user()], {}, required_terms=["nonexistent"]) == []


def test_term_match_is_whole_word():
    e = make_entry(anchor="a", question="Q?", body="**In plain words.** Prefilled caches.\n")
    assert check_term_order([e, _teacher()], PREFILL) == []


def test_uncited_version_number_is_reported():
    entry = make_entry(body="Llama 3.1 was released in July 2024.")
    assert check_citation_gate(entry) != []


def test_cited_version_number_is_clean():
    entry = make_entry(body="Llama 3.1 shipped in July 2024. [Meta](https://ai.meta.com/blog/)")
    assert check_citation_gate(entry) == []


def test_link_on_following_line_is_accepted():
    body = "It costs $5 per million tokens.\n[Pricing](https://example.com/p)\n"
    assert check_citation_gate(make_entry(body=body)) == []


def test_link_in_other_paragraph_does_not_cover_claim():
    body = "It costs $5 per million tokens.\n\nUnrelated.\n\n[x](https://example.com)\n"
    assert check_citation_gate(make_entry(body=body)) != []


def test_percentage_is_reported():
    assert check_citation_gate(make_entry(body="Accuracy rose by 12% overall.")) != []


def test_incidental_small_number_is_not_flagged():
    body = "There are 3 steps and about 2 layers involved, so keep 1 copy."
    assert check_citation_gate(make_entry(body=body)) == []


def test_number_inside_code_fence_is_ignored():
    body = "Example:\n```\nversion 3.1.4 in 2024\n```\n"
    assert check_citation_gate(make_entry(body=body)) == []


def test_duplicate_question_across_batches_is_reported():
    es = [make_entry(question="What is a token?")]
    assert check_duplicate_questions(es, ["What is a token? Is it a word?"]) != []


def test_duplicate_within_document_is_reported():
    es = [make_entry(question="How does KV caching work?"),
          make_entry(question="How does KV caching actually work?")]
    assert check_duplicate_questions(es, []) != []


def test_distinct_questions_are_clean():
    es = [make_entry(question="What is a token?"), make_entry(question="How does KV caching work?")]
    assert check_duplicate_questions(es, ["What is prefill versus decode?"]) == []


def test_duplicate_with_extra_content_words_still_reported():
    # brief case plus an extra word: must clear the Jaccard bound with margin
    es = [make_entry(question="What is a token?")]
    assert check_duplicate_questions(es, ["What is a token? Is it a word or a subword?"]) != []


def test_question_diluted_below_boundary_is_not_reported():
    # 1 shared word of 5 content words: Jaccard 0.2, below DUP_JACCARD 0.3
    es = [make_entry(question="What is a token?")]
    q = "What is a token? Is it a word, a subword, a character, or a byte?"
    assert check_duplicate_questions(es, [q]) == []


def test_contraction_is_not_a_content_word():
    # "What's" must tokenise to stopwords what+s; if it became the content word
    # "whats" the overlap would be 0.5 and this pair would be missed.
    es = [make_entry(question="What's a token?")]
    assert check_duplicate_questions(es, ["What is a token word?"]) != []


def test_negative_contraction_is_not_a_content_word():
    es = [make_entry(question="Isn't a token?")]
    assert check_duplicate_questions(es, ["What is a token word?"]) != []


def test_hub_term_does_not_match_distinct_longer_question():
    es = [make_entry(question="What is a token?")]
    assert check_duplicate_questions(es, ["How does a token budget affect latency?"]) == []


# Paragraph-next, not literal next line: real guides put the link line after a
# blank line below the claim it supports.
def test_link_must_be_first_line_of_next_paragraph():
    near = "It costs $5 per million tokens.\n\n[Pricing](https://example.com/p)\n"
    far = "It costs $5 per million tokens.\n\nSee below.\n[Pricing](https://example.com/p)\n"
    assert check_citation_gate(make_entry(body=near)) == []
    assert check_citation_gate(make_entry(body=far)) != []


def _linked_user():
    return make_entry(
        anchor="topic-latency", question="Why is the first token slow?",
        body="**In plain words.** The wait comes from prefill (see [prefill](#topic-prefill-vs-decode)).\n\n"
             "**How it works.** The model reads the prompt first.\n\n"
             "**Interview-ready answer.** \"The wait is the prompt phase.\"\n",
    )


def test_linked_forward_reference_warns_but_does_not_violate():
    out = check_term_order([_linked_user(), _teacher()], PREFILL)
    assert out and all(m.startswith("warn:") for m in out)
    assert any("forward reference" in m for m in out)


def test_unlinked_early_use_still_violates():
    out = check_term_order([_user(), _teacher()], PREFILL)
    assert out and not any(m.startswith("warn:") for m in out)


def test_link_to_a_different_anchor_does_not_excuse_early_use():
    e = _linked_user()
    e.body = e.body.replace("#topic-prefill-vs-decode", "#topic-other")
    out = check_term_order([e, _teacher()], PREFILL)
    assert out and not any(m.startswith("warn:") for m in out)


def test_figure_in_spoken_answer_already_cited_above_is_clean():
    body = (
        "**In plain words.** Caching cuts cost.\n\n"
        "**How it works.** Cached input is billed at 10% of the base rate "
        "([pricing](https://example.com/p)).\n\n"
        "**Interview-ready answer.** \"Cached input costs about 10% of the base rate.\"\n"
    )
    assert check_citation_gate(make_entry(body=body)) == []
    # the same figure uncited in the body is still caught
    assert check_citation_gate(make_entry(body=body.replace(" ([pricing](https://example.com/p))", ""))) != []


def test_percentage_capture_reports_the_whole_figure():
    out = check_citation_gate(make_entry(body="**How it works.** Cost fell 40% overall.\n\n**Interview-ready answer.** \"x\"\n"))
    assert out and "'40%'" in out[0]


def test_negative_contraction_stem_is_stripped_for_any_verb():
    for neg, plain in (("couldn't", "could"), ("wasn't", "was"), ("hasn't", "has")):
        es = [make_entry(question=f"Why {neg} the cache warm?")]
        assert check_duplicate_questions(es, [f"Why {plain} the cache warm?"]) != [], neg


def test_uncited_figure_in_block_after_the_closing_answer_is_still_gated():
    body = (
        "**In plain words.** x.\n\n**How it works.** y.\n\n"
        "**Interview-ready answer.** \"x.\"\n\n"
        "**Try it.** Costs rose 40% in 2024.\n"
    )
    out = check_citation_gate(make_entry(body=body))
    assert out and any("'40%'" in m for m in out)


def test_figure_only_in_the_spoken_answer_is_flagged():
    body = (
        "**In plain words.** x.\n\n**How it works.** y ([p](https://e.com)).\n\n"
        "**Interview-ready answer.** \"Costs 40% in 2024 and $5 more.\"\n"
    )
    out = check_citation_gate(make_entry(body=body))
    assert any("'40%'" in m for m in out) and any("'2024'" in m for m in out) and any("'$5'" in m for m in out)
