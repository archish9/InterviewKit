"""Dev-time conformance checker for interview-prep guide markdown.

Mechanically encodes the guide format so authored documents can be verified
instead of reviewed by eye. Layout (later checks extend the sections below):

  1. Parsing        - parse_entries / Entry
  2. Block checks   - check_blocks
  3. Length limits  - word_counts / check_lengths
  4. Anchors+index  - slugify / assign_anchors / check_anchors / check_index
  5. Terms, citations, duplicates - check_term_order / check_citation_gate /
                      check_duplicate_questions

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


# --- 4. Anchors and index ---------------------------------------------------

ANCHOR_PREFIX = "topic-"
ANCHOR_MAX = 60
INDEX_START = "<!-- INDEX:START -->"
INDEX_END = "<!-- INDEX:END -->"
_NON_ALNUM = re.compile(r"[^a-z0-9]+")
_INDEX_LINK = re.compile(r"\]\(#([^)\s]+)\)")


def slugify(question: str) -> str:
    """`topic-` + question lowercased, each run of non-alphanumerics collapsed
    to one `-`, trimmed, truncated near 60 characters.

    Truncation rule: if the slug exceeds 60 characters, cut at 60; when that
    splits a word (the next character is alphanumeric) and an earlier `-`
    exists past the prefix, back up to that `-` so no word is split. Trailing
    `-` is stripped. A single over-long word is hard-cut at 60. Result is
    therefore always <= 60 characters before any collision suffix."""
    body = _NON_ALNUM.sub("-", question.lower()).strip("-")
    slug = ANCHOR_PREFIX + body
    if len(slug) > ANCHOR_MAX:
        cut = slug[:ANCHOR_MAX]
        if slug[ANCHOR_MAX] != "-":
            head, sep, _ = cut.rpartition("-")
            if sep and len(head) > len(ANCHOR_PREFIX):
                cut = head
        slug = cut.rstrip("-")
    return slug


def assign_anchors(questions: list[str]) -> list[str]:
    """Slugs in document order; a repeat gets `-2`, then `-3`, and so on."""
    taken: set[str] = set()
    out: list[str] = []
    for q in questions:
        base = slugify(q)
        anchor, n = base, 1
        while anchor in taken:
            n += 1
            anchor = f"{base}-{n}"
        taken.add(anchor)
        out.append(anchor)
    return out


def check_anchors(entries: list[Entry]) -> list[str]:
    """Missing and duplicate anchors across the document."""
    violations: list[str] = []
    first: dict[str, Entry] = {}
    for e in entries:
        where = f"line {e.line_no} '{e.question}'"
        if not e.anchor:
            violations.append(f"{where}: missing <a id=\"...\"></a> anchor")
        elif e.anchor in first:
            violations.append(
                f"{where}: duplicate anchor '{e.anchor}' (first used at line {first[e.anchor].line_no})")
        else:
            first[e.anchor] = e
    return violations


def check_index(markdown: str, entries: list[Entry]) -> list[str]:
    """Every anchored entry needs a `](#anchor)` link between the index markers."""
    start = markdown.find(INDEX_START)
    end = markdown.find(INDEX_END, start + len(INDEX_START)) if start != -1 else -1
    if start == -1 or end == -1:
        return [f"index markers {INDEX_START} / {INDEX_END} not found"]
    linked = set(_INDEX_LINK.findall(markdown[start + len(INDEX_START):end]))
    return [
        f"line {e.line_no} '{e.question}': not in index (no link to '#{e.anchor}')"
        for e in entries if e.anchor and e.anchor not in linked
    ]


# --- 5. Terms, citations, duplicates ----------------------------------------

def check_term_order(entries: list[Entry], terms_table: dict[str, str]) -> list[str]:
    """A term must be taught at or before its first use.

    `terms_table` maps a term to the anchor of the entry that teaches it. Any
    entry positioned before that entry whose question or body uses the term
    (case-insensitive, whole word) is reported.
    """
    out = []
    for term, anchor in terms_table.items():
        teach = next((i for i, e in enumerate(entries) if e.anchor == anchor), None)
        if teach is None:
            out.append(f"term '{term}': teaching entry '{anchor}' not found")
            continue
        pattern = re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE)
        for e in entries[:teach]:
            if pattern.search(e.question) or pattern.search(e.body):
                out.append(
                    f"line {e.line_no} '{e.question}': uses '{term}' before it is taught in '#{anchor}'"
                )
    return out


_MD_LINK = re.compile(r"\[[^\]]*\]\([^)\s]+\)")
_CLAIM = re.compile(
    r"\bv?\d+\.\d+(?:\.\d+)*\b"      # version-like: 3.1, v2.0.1
    r"|[$\u20ac\u00a3]\s?\d"             # currency amount
    r"|\d\s?%"                            # percentage
    r"|\b(?:19|20)\d{2}\b"               # four-digit year
)


def _paragraphs(body: str) -> list[tuple[str, str]]:
    """(paragraph text, first line of the next paragraph), fenced code skipped."""
    paras, cur, in_fence = [], [], False
    for line in body.splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.strip():
            cur.append(line)
        elif cur:
            paras.append(cur)
            cur = []
    if cur:
        paras.append(cur)
    return [
        ("\n".join(p), paras[i + 1][0] if i + 1 < len(paras) else "")
        for i, p in enumerate(paras)
    ]


def check_citation_gate(entry: Entry) -> list[str]:
    """Flag paragraphs with a version, currency amount, percentage or year and no link.

    A markdown link in the same paragraph, or on the line right after it,
    satisfies the gate. Small incidental numbers ("3 steps") are not claims.
    """
    out = []
    for text, following in _paragraphs(entry.body):
        match = _CLAIM.search(_MD_LINK.sub("", text))
        if match and not _MD_LINK.search(text) and not _MD_LINK.search(following):
            out.append(
                f"line {entry.line_no} '{entry.question}': '{match.group(0).strip()}' "
                "in a paragraph with no inline link"
            )
    return out


# Contraction stems (isn, don, ...) are deliberately a partial list; see review notes.
_STOPWORDS = frozenset(
    "a an the is are was were be do does did what why how when which who whom whose "
    "of in on at to for with and or it its this that these those can i you we vs versus "
    "s t d m re ve ll don doesn didn isn aren wasn weren about".split()
)
DUP_OVERLAP = 0.8   # |A&B| / min(|A|,|B|): catches a question contained in a longer one
DUP_JACCARD = 0.3   # |A&B| / |A|B|: with the overlap bound this caps the length ratio;
                    # 0.3 lets a 1-word question match one with up to 2 extra words


def _content_words(question: str) -> frozenset[str]:
    words = _NON_ALNUM.sub(" ", question.lower()).split()
    return frozenset(w for w in words if w not in _STOPWORDS)


def check_duplicate_questions(entries: list[Entry], manifest_questions: list[str]) -> list[str]:
    """Report entry pairs, and entry-vs-manifest pairs, that look like the same question.

    Questions are lowercased, stripped of punctuation and stopwords, then
    compared as word sets. A pair is reported when overlap coefficient >=
    DUP_OVERLAP (0.8) AND Jaccard >= DUP_JACCARD (0.3). Tune the two module
    constants to trade false positives against misses.

    Caller contract: `manifest_questions` must hold only questions from EARLIER
    batches, never the questions of the entries being checked; otherwise every
    entry matches itself.
    """
    def similar(a: frozenset[str], b: frozenset[str]) -> bool:
        common = len(a & b)
        return bool(a and b) and (
            common / min(len(a), len(b)) >= DUP_OVERLAP and common / len(a | b) >= DUP_JACCARD
        )

    sets = [_content_words(e.question) for e in entries]
    out = []
    for i, e in enumerate(entries):
        for j in range(i + 1, len(entries)):
            if similar(sets[i], sets[j]):
                out.append(
                    f"line {entries[j].line_no} '{entries[j].question}': near-duplicate of "
                    f"'{e.question}' (line {e.line_no})"
                )
        for q in manifest_questions:
            if similar(sets[i], _content_words(q)):
                out.append(f"line {e.line_no} '{e.question}': near-duplicate of earlier question '{q}'")
    return out
