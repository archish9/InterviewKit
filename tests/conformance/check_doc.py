"""Dev-time conformance checker for interview-prep guide markdown.

Mechanically encodes the guide format so authored documents can be verified
instead of reviewed by eye. Layout (later checks extend the sections below):

  1. Parsing        - parse_entries / Entry
  2. Block checks   - check_blocks
  3. Length limits  - word_counts / check_lengths
  (anchor, term-order and citation checks land after length limits)

Format: an entry is a `### Q. <question>` heading, optionally preceded by an
`<a id="slug"></a>` line. Its answer opens with `**In plain words.**`, closes
with `**Interview-ready answer.**`, with one or more bold-headed blocks in
between. Part A entries (personal/resume content) are exempt.

Known limit: whether the middle blocks actually cover mechanism and practical
consequence is semantic and not machine-checkable. The structural rule
enforced is only that at least one bold-headed middle block exists. Middle
headings are free-form; no heading name is special-cased.

A 'block' is any line starting with a `**Bold**` lead; a paragraph opening with
inline bold emphasis is therefore treated as a block heading (heuristic).

Fenced code blocks (``` ... ```) are ignored when finding entries, headings
and bold-headed blocks, so documents that document this format pass.
"""
import re
from dataclasses import dataclass, field

OPENING = "In plain words"
CLOSING = "Interview-ready answer"

_FENCE = re.compile(r"^\s*```")
_ANCHOR = re.compile(r'^\s*<a id="([^"]+)"></a>\s*$')
_Q_HEADING = re.compile(r"^### Q\.\s*(.*?)\s*$")
_H3 = re.compile(r"^### ")
_H1_H2 = re.compile(r"^#{1,2} +(.*?)\s*$")
_BOLD_LEAD = re.compile(r"^\*\*([^*]+?)\*\*")


@dataclass
class Entry:
    anchor: str | None
    question: str
    body: str
    part: str
    middle_headings: list[str] = field(default_factory=list)
    line_no: int = 0


# --- 1. Parsing -------------------------------------------------------------

def _bold_leads(body: str) -> list[str]:
    """Bold lead texts (e.g. 'In plain words.') starting a line, outside fences."""
    leads, in_fence = [], False
    for line in body.splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = _BOLD_LEAD.match(line)
        if m:
            leads.append(m.group(1).strip())
    return leads


def _norm(lead: str) -> str:
    return lead.rstrip(".:").strip().lower()


def _middle_headings(body: str) -> list[str]:
    leads = _bold_leads(body)
    norms = [_norm(x) for x in leads]
    start = norms.index(OPENING.lower()) + 1 if OPENING.lower() in norms else 0
    end = len(leads) - 1 - norms[::-1].index(CLOSING.lower()) if CLOSING.lower() in norms else len(leads)
    return [x for x in leads[start:end] if _norm(x) not in (OPENING.lower(), CLOSING.lower())]


def parse_entries(markdown: str) -> list[Entry]:
    lines = markdown.splitlines()
    entries: list[Entry] = []
    part = ""
    current: dict | None = None
    in_fence = False

    def close() -> None:
        nonlocal current
        if current is not None:
            body = "\n".join(current["lines"]).strip("\n")
            entries.append(Entry(
                anchor=current["anchor"], question=current["question"], body=body,
                part=current["part"], middle_headings=_middle_headings(body),
                line_no=current["line_no"],
            ))
            current = None

    pending_anchor: str | None = None
    for i, line in enumerate(lines):
        if _FENCE.match(line):
            in_fence = not in_fence
            if current is not None:
                current["lines"].append(line)
            continue
        if in_fence:
            if current is not None:
                current["lines"].append(line)
            continue

        am = _ANCHOR.match(line)
        if am:
            nxt = next((l for l in lines[i + 1:] if l.strip()), "")
            if _Q_HEADING.match(nxt):
                close()
                pending_anchor = am.group(1)
                continue
        qm = _Q_HEADING.match(line)
        if qm:
            close()
            current = {"anchor": pending_anchor, "question": qm.group(1), "part": part,
                       "line_no": i + 1, "lines": []}
            pending_anchor = None
            continue
        if _H3.match(line):
            close()
            pending_anchor = None
            continue
        hm = _H1_H2.match(line)
        if hm:
            close()
            part = hm.group(1)
            pending_anchor = None
            continue
        if current is not None:
            current["lines"].append(line)
    close()
    return entries


# --- 2. Block structure -----------------------------------------------------

def check_blocks(entry: Entry, part_a: bool) -> list[str]:
    """Return violation strings for mandatory-block structure; [] when clean."""
    if part_a:
        return []
    where = f"line {entry.line_no} '{entry.question}'"
    norms = [_norm(x) for x in _bold_leads(entry.body)]
    violations: list[str] = []
    o, c = OPENING.lower(), CLOSING.lower()

    if o not in norms:
        violations.append(f"{where}: missing opening block '**{OPENING}.**'")
    elif norms[0] != o:
        violations.append(f"{where}: '**{OPENING}.**' must be the first block")
    if c not in norms:
        violations.append(f"{where}: missing closing block '**{CLOSING}.**'")
    elif norms[-1] != c:
        violations.append(f"{where}: '**{CLOSING}.**' must be the last block")
    if not entry.middle_headings:
        violations.append(f"{where}: no bold-headed middle block between the opening and closing blocks")
    return violations


# --- 3. Length limits -------------------------------------------------------

# Target ranges: only the maximum is enforced (warn above it). The minimums are
# informational documentation of the measured range; short answers do not warn.
BODY_TARGET = (250, 450)
BODY_CEILING = 600
READY_TARGET = (60, 120)
READY_CEILING = 150

_TABLE_ROW = re.compile(r"^\s*\|")


def _counted_lines(body: str) -> list[str]:
    """Lines that count toward length: prose only, not fenced code or table rows."""
    kept, in_fence = [], False
    for line in body.splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence or _TABLE_ROW.match(line):
            continue
        kept.append(line)
    return kept


def word_counts(entry: Entry) -> tuple[int, int]:
    """(body_words, interview_ready_words). Body runs from the opening block up
    to, excluding, the closing block; fenced code and table rows are not counted."""
    body_lines: list[str] = []
    ready_lines: list[str] = []
    in_ready = False
    for line in _counted_lines(entry.body):
        m = _BOLD_LEAD.match(line)
        if m and _norm(m.group(1)) == CLOSING.lower():
            in_ready = True
            line = line[m.end():]
        (ready_lines if in_ready else body_lines).append(line)
    return len(" ".join(body_lines).split()), len(" ".join(ready_lines).split())


def check_lengths(entry: Entry) -> list[str]:
    """Violations at the ceilings; 'warn:' strings above target, below ceiling."""
    where = f"line {entry.line_no} '{entry.question}'"
    body_words, ready_words = word_counts(entry)
    out: list[str] = []
    for label, n, (_, hi), ceiling in (
        ("answer body", body_words, BODY_TARGET, BODY_CEILING),
        ("interview-ready answer", ready_words, READY_TARGET, READY_CEILING),
    ):
        if n > ceiling:
            out.append(f"{where}: {label} is {n} words, over the {ceiling}-word ceiling; split into narrower sub-questions")
        elif n > hi:
            out.append(f"warn: {where}: {label} is {n} words, above the {hi}-word target")
    return out
