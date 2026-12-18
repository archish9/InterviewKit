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


def test_term_whose_teaching_entry_is_missing_is_reported():
    assert any("topic-prefill-vs-decode" in v for v in check_term_order([_user()], PREFILL))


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
    es = [make_entry(question="What is a token?"), make_entry(question="What's a token")]
    assert check_duplicate_questions(es, []) != []


def test_distinct_questions_are_clean():
    es = [make_entry(question="What is a token?"), make_entry(question="How does KV caching work?")]
    assert check_duplicate_questions(es, ["What is prefill versus decode?"]) == []
