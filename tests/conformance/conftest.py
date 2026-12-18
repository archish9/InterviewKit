"""Shared helpers for the conformance tests (imported by later tasks too)."""
from pathlib import Path

from check_doc import Entry, _middle_headings

FIXTURES = Path(__file__).parent / "fixtures"


def read(path) -> str:
    return Path(path).read_text(encoding="utf-8")


def read_fixture(name: str) -> str:
    return read(FIXTURES / name)


def parse_frontmatter(markdown: str) -> dict:
    """Parse simple `key: value` YAML frontmatter delimited by `---` lines."""
    lines = markdown.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip().strip("\"'")
    return data


def _words(n: int) -> str:
    return " ".join(["word"] * n)


def conformant_entry_text(anchor: str = "topic-what-is-x") -> str:
    return (
        f'<a id="{anchor}"></a>\n'
        "### Q. What is X?\n\n"
        "**In plain words.** X is a thing that does a job.\n\n"
        "**How it works.** X maps an input to an output by a fixed rule.\n\n"
        "**Why it matters in practice.** Knowing X predicts failures early.\n\n"
        '**Interview-ready answer.** "X maps inputs to outputs by a fixed rule."\n'
    )


def make_entry(**overrides) -> Entry:
    """A conformant Entry; override anchor, question, body, body_words, ready_words."""
    body_words = overrides.pop("body_words", None)
    ready_words = overrides.pop("ready_words", None)
    body = overrides.pop("body", None)
    if body is None:
        mechanism = _words(body_words) if body_words is not None else "X maps an input to an output."
        ready = _words(ready_words) if ready_words is not None else "X maps inputs to outputs."
        body = (
            "**In plain words.** X is a thing that does a job.\n\n"
            f"**How it works.** {mechanism}\n\n"
            "**Why it matters in practice.** Knowing X predicts failures early.\n\n"
            f'**Interview-ready answer.** "{ready}"\n'
        )
    fields = dict(
        anchor="topic-what-is-x",
        question="What is X?",
        body=body,
        part="Part B: Concepts",
        line_no=1,
    )
    fields.update(overrides)
    if "middle_headings" not in fields:
        fields["middle_headings"] = _middle_headings(fields["body"])
    return Entry(**fields)


def write_clean_doc(tmp_path) -> Path:
    path = Path(tmp_path) / "clean.md"
    path.write_text("<!-- INDEX:START -->\n- [What is X?](#topic-what-is-x)\n<!-- INDEX:END -->\n\n"
        "## Part B: Concepts\n\n" + conformant_entry_text(),
        encoding="utf-8",
    )
    return path


def write_violating_doc(tmp_path) -> Path:
    path = Path(tmp_path) / "violating.md"
    path.write_text(
        "## Part B: Concepts\n\n### Q. What is X?\n\n**In plain words.** A thing.\n",
        encoding="utf-8",
    )
    return path
