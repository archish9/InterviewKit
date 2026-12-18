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


def _exact(body_words: int = 300, ready_words: int = 90):
    body = (
        "**In plain words.** " + " ".join(["w"] * (body_words - 3)) + "\n\n"
        "**How it works.** \n\n"
        f"**Interview-ready answer.** {' '.join(['r'] * ready_words)}\n"
    )
    return make_entry(body=body)


def _body_n(n: int):
    # opening marker is 3 tokens, "**How it works.**" adds 3 more
    return _exact(n - 3, 90)


def test_body_boundaries():
    assert word_counts(_body_n(450))[0] == 450
    assert check_lengths(_body_n(450)) == []
    assert word_counts(_body_n(451))[0] == 451
    assert all(v.startswith("warn:") for v in check_lengths(_body_n(451)))
    assert check_lengths(_body_n(451))
    assert all(v.startswith("warn:") for v in check_lengths(_body_n(600)))
    assert check_lengths(_body_n(600))
    assert any(not v.startswith("warn:") for v in check_lengths(_body_n(601)))


def test_ready_boundaries():
    assert check_lengths(_exact(300, 120)) == []
    assert all(v.startswith("warn:") for v in check_lengths(_exact(300, 121)))
    assert check_lengths(_exact(300, 121))
    assert all(v.startswith("warn:") for v in check_lengths(_exact(300, 150)))
    assert check_lengths(_exact(300, 150))
    assert any(not v.startswith("warn:") for v in check_lengths(_exact(300, 151)))
