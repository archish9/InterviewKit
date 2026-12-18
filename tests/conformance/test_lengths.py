from check_doc import check_lengths, word_counts
from conftest import make_entry


def test_body_over_600_words_is_reported():
    entry = make_entry(body_words=650, ready_words=90)
    assert any("600" in v for v in check_lengths(entry))


def test_body_in_target_range_is_clean():
    assert check_lengths(make_entry(body_words=300, ready_words=90)) == []


def test_interview_ready_over_150_words_is_reported():
    assert any("150" in v for v in check_lengths(make_entry(body_words=300, ready_words=170)))


def test_body_between_target_and_ceiling_is_a_warning_not_a_violation():
    violations = check_lengths(make_entry(body_words=520, ready_words=90))
    assert violations and all(v.startswith("warn:") for v in violations)


def test_ready_between_target_and_ceiling_is_a_warning():
    violations = check_lengths(make_entry(body_words=300, ready_words=130))
    assert violations and all(v.startswith("warn:") for v in violations)


def test_word_counts_excludes_closing_block_from_body():
    body_words, ready_words = word_counts(make_entry(body_words=300, ready_words=90))
    assert 300 <= body_words < 340
    assert ready_words == 90


def test_fenced_code_and_table_rows_are_not_counted():
    code = "\n".join("x = compute(a, b, c)  # many tokens here" for _ in range(200))
    rows = "\n".join("| a | b | c |" for _ in range(100))
    body = (
        "**In plain words.** Short prose.\n\n"
        f"**How it works.** Example:\n\n```python\n{code}\n```\n\n"
        f"| h1 | h2 |\n|---|---|\n{rows}\n\n"
        '**Interview-ready answer.** "Short."\n'
    )
    entry = make_entry(body=body)
    assert word_counts(entry)[0] < 20
    assert check_lengths(entry) == []
