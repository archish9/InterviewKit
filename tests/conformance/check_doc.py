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
between. Part A entries (personal/resume content) are exempt from the mandatory-block
rules and, in the citation gate, from the four-digit-year clause only; their money,
percentage and version claims are still gated.

Known limit: whether the middle blocks actually cover mechanism and practical
consequence is semantic and not machine-checkable. The only structural
violation is an empty middle; a middle with no bold-headed block, or an
optional block after the closing answer, is reported as a warning. Middle
headings are free-form; no heading name is special-cased.

A 'block' is any line starting with a `**Bold**` lead; a paragraph opening with
inline bold emphasis is therefore treated as a block heading (heuristic).

Fenced code blocks (``` ... ```) are ignored when finding entries, headings
and bold-headed blocks, so documents that document this format pass.
"""
import argparse
import re
import sys
from pathlib import Path
from dataclasses import dataclass, field

OPENING = "In plain words"
CLOSING = "Interview-ready answer"

_FENCE = re.compile(r"^\s*```")
_ANCHOR = re.compile(r'^\s*<a id="([^"]+)"></a>\s*$')
_Q_HEADING = re.compile(r"^#{2,3} Q[.:]\s*(.*?)\s*$")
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
    # Every enclosing h1/h2 heading (outermost first). `part` is only the nearest one,
    # which misses an h1 `# Part A` containing h2 sections.
    ancestors: list[str] = field(default_factory=list)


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
    h1 = ""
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
                ancestors=[h for h in (current["h1"], current["part"]) if h],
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
                       "line_no": i + 1, "lines": [], "h1": h1}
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
            if line.startswith("# "):
                h1 = part
            pending_anchor = None
            continue
        if current is not None:
            current["lines"].append(line)
    close()
    return entries


# --- 2. Block structure -----------------------------------------------------

def _middle_is_empty(body: str) -> bool:
    """True when no non-blank line sits between the opening paragraph and the closing block."""
    in_fence, seen_open, past_open_para = False, False, False
    for line in body.splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
            lead = None
        else:
            m = None if in_fence else _BOLD_LEAD.match(line)
            lead = _norm(m.group(1)) if m else None
        if not seen_open:
            seen_open = lead == OPENING.lower()
            continue
        if lead == CLOSING.lower():
            break
        if not past_open_para:
            past_open_para = not line.strip() and not in_fence
            continue
        if line.strip():
            return False
    return True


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
        violations.append(f"warn: {where}: '**{CLOSING}.**' is not the last block (optional blocks after it are tolerated)")
    if o in norms and c in norms and _middle_is_empty(entry.body):
        violations.append(f"{where}: empty middle: nothing between the opening and closing blocks")
    elif not entry.middle_headings:
        violations.append(f"warn: {where}: middle has no bold-headed block (a heading is not required, but the middle must cover mechanism and consequence)")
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

def check_term_order(
    entries: list[Entry],
    terms_table: dict[str, str],
    known_anchors: frozenset[str] | set[str] = frozenset(),
    required_terms: tuple[str, ...] | list[str] = (),
) -> list[str]:
    """A term must be taught at or before its first use.

    `terms_table` maps a term to the anchor of the entry that teaches it. Per term:
      1. Teaching anchor among `entries`: any entry positioned before it that
         uses the term (case-insensitive, whole word) is a violation, unless
         that entry's body links to the teaching anchor (`](#anchor)`): a
         navigable forward reference, reported as a `warn:`. The link test is
         entry-wide, so any link to that anchor in the body softens every
         early use of the term in that entry; the anchor must still match.
      2. Teaching anchor not among `entries` but in `known_anchors` (the guide's
         anchors from the manifest): taught in an earlier batch, so earlier in
         the document. No violation.
      3. Anchor in neither: a stale manifest row. Reported as a `warn:`.
    `required_terms` lists terms that must have a Terms row (e.g. from a
    glossary or the batch plan); one that an entry uses but `terms_table`
    lacks is a violation. The function cannot discover untabled terms itself.
    """
    out = []
    for term, anchor in terms_table.items():
        teach = next((i for i, e in enumerate(entries) if e.anchor == anchor), None)
        if teach is None:
            if anchor not in known_anchors:
                out.append(f"warn: term '{term}': teaching anchor '{anchor}' is in neither the checked entries nor the manifest's questions")
            continue
        pattern = re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE)
        for e in entries[:teach]:
            if pattern.search(e.question) or pattern.search(e.body):
                if f"](#{anchor})" in e.body:
                    out.append(
                        f"warn: line {e.line_no} '{e.question}': forward reference to '{term}', "
                        f"linked to its teaching entry '#{anchor}' (reorder if possible)"
                    )
                else:
                    out.append(
                        f"line {e.line_no} '{e.question}': uses '{term}' before it is taught in '#{anchor}'"
                    )
    tabled = {t.lower() for t in terms_table}
    for term in required_terms:
        if term.lower() in tabled:
            continue
        pattern = re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE)
        for e in entries:
            if pattern.search(e.question) or pattern.search(e.body):
                out.append(f"line {e.line_no} '{e.question}': uses '{term}', which has no row in the Terms table")
                break
    return out


_MD_LINK = re.compile(r"\[[^\]]*\]\([^)\s]+\)")
_CLAIM = re.compile(
    r"\bv\d+(?:\.\d+)+\b"              # v-prefixed version: v2.0, v2.0.1
    r"|\b\d+\.\d+\.\d+\b"               # three-part version: 1.2.3
    r"|\b[A-Z][A-Za-z]*[- ]\d+\.\d+\b"   # named two-part version: Python 3.12, GPT-4.1, Llama 3.3 (bare 0.75 is arithmetic)
    r"|[$\u20ac\u00a3]\s?\d"             # currency amount
    r"|\d+(?:\.\d+)?\s?%"                # percentage, whole figure: 40%, 12.5%
)
_YEAR = r"\b(?:19|20)\d{2}\b"              # four-digit year
_CLAIM_WITH_YEAR = re.compile(_CLAIM.pattern + "|" + _YEAR)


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


def _norm_claim(claim: str) -> str:
    return re.sub(r"\s+", "", claim.lower())


def check_citation_gate(entry: Entry, years: bool = True) -> list[str]:
    """Flag paragraphs with a claim-like number and no link.

    Claims: v-prefixed versions (v2.0), three-part versions (1.2.3), named
    two-part versions (Python 3.12, GPT-4.1, Llama 3.3), currency amounts,
    percentages, and, when `years` is True, four-digit years. Bare decimals
    such as 0.75 are arithmetic, not claims. Pass `years=False` for Part A
    entries, whose years are the user's own resume dates.

    A markdown link in the same paragraph, or in the first line of the next
    paragraph, satisfies the gate. Small incidental numbers ("3 steps") are
    not claims.

    The closing `**Interview-ready answer.**` paragraph needs no link of its own
    (speech carries none), but each claim in it must also appear in an earlier
    body paragraph that is linked; a claim found only in the speech is flagged.
    Paragraphs after the closing block (`**Try it.**`) are gated as usual.
    """
    out = []
    pattern = _CLAIM_WITH_YEAR if years else _CLAIM
    cited: set[str] = set()      # claims in linked paragraphs seen so far
    for text, following in _paragraphs(entry.body):
        plain = _MD_LINK.sub("", text)
        linked = bool(_MD_LINK.search(text) or _MD_LINK.search(following))
        if text.startswith(f"**{CLOSING}"):
            for m in pattern.finditer(plain):
                if _norm_claim(m.group(0)) not in cited:
                    out.append(
                        f"line {entry.line_no} '{entry.question}': '{m.group(0).strip()}' in the "
                        "spoken answer is not cited in the body above it"
                    )
            continue
        match = pattern.search(plain)
        if match and not linked:
            out.append(
                f"line {entry.line_no} '{entry.question}': '{match.group(0).strip()}' "
                "in a paragraph with no inline link"
            )
        if linked:
            cited.update(_norm_claim(m.group(0)) for m in pattern.finditer(plain))
    return out


_STOPWORDS = frozenset(
    "a an the is are was were be do does did what why how when which who whom whose "
    "of in on at to for with and or it its this that these those can i you we vs versus "
    "s t d m re ve ll been about "
    # question-frame words: shared by every 'difference between X and Y' question
    "difference differences between differ explain".split()
)
DUP_OVERLAP = 0.8   # |A&B| / min(|A|,|B|): catches a question contained in a longer one
DUP_JACCARD = 0.3   # |A&B| / |A|B|: with the overlap bound this caps the length ratio;
                    # 0.3 lets a 1-word question match one with up to 2 extra words


_IRREGULAR_NT = (("can't", "can"), ("won't", "will"), ("shan't", "shall"))
_NT = re.compile(r"n['\u2019]t\b")


def _content_words(question: str) -> frozenset[str]:
    """Lowercase, strip the `n't` of a negative contraction (so `couldn't` is `could`
    and `wasn't` is `was`, whatever the verb), split on non-alphanumerics, drop stopwords."""
    text = question.lower().replace("\u2019", "'")
    for irregular, plain in _IRREGULAR_NT:
        text = text.replace(irregular, plain)
    words = _NON_ALNUM.sub(" ", _NT.sub("", text)).split()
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


# --- 7. Manifest ---------------------------------------------------------------

# Column orders are an interface shared with references/manifest-format.md.
MANIFEST_HEADER_FIELDS = ("subject", "role", "seniority", "stack", "jd_path", "mode", "output_path", "cv_path")
MANIFEST_COLUMNS = {
    "Sources": ("url", "status", "date", "batch"),
    "Questions": ("anchor", "question", "batch", "word_count", "origin", "split_from"),
    "Terms": ("term", "taught_at", "first_used_at"),
    "Batches": ("number", "scope", "status", "date", "resume_position"),
}
MANIFEST_SECTIONS = ("Run header", "Sources", "Questions", "Terms", "Batches", "Open items")


@dataclass
class Manifest:
    header: dict = field(default_factory=dict)
    sources: list = field(default_factory=list)
    questions: list = field(default_factory=list)
    terms: dict = field(default_factory=dict)             # term -> anchor that teaches it
    terms_first_used: dict = field(default_factory=dict)  # term -> anchor of first use
    batches: list = field(default_factory=list)
    open_items: list = field(default_factory=list)


def _split_row(line: str) -> list[str]:
    inner = line.strip()
    inner = inner[1:-1] if inner.endswith("|") and len(inner) > 1 else inner[1:]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", inner)]


def _norm_col(name: str) -> str:
    return re.sub(r"[\s-]+", "_", name.strip().lower())


def _table_rows(section: str, lines: list[str], columns: tuple[str, ...]) -> list[dict]:
    """Rows of the section's table as dicts keyed by `columns`; no table means no rows."""
    table = [ln for ln in lines if ln.lstrip().startswith("|")]
    if not table:
        return []
    got = tuple(_norm_col(c) for c in _split_row(table[0]))
    if got != columns:
        raise ValueError(f"manifest section '{section}': columns {got} must be exactly {columns}")
    if len(table) > 1 and not all(re.fullmatch(r":?-+:?", c) for c in _split_row(table[1])):
        raise ValueError(f"manifest section '{section}': the row after the column names must be a separator like | --- | --- |")
    rows = []
    for ln in table[2:]:
        cells = _split_row(ln)
        if len(cells) > len(columns):
            raise ValueError(f"manifest section '{section}': row has {len(cells)} cells, expected {len(columns)}: {ln}")
        cells += [""] * (len(columns) - len(cells))   # a dropped trailing empty cell is a likely hand-edit
        rows.append(dict(zip(columns, cells)))
    return rows


def parse_manifest(markdown: str) -> Manifest:
    """Parse a manifest (see references/manifest-format.md) into a Manifest.

    Sections are `##` headings; fenced code is ignored. Sections 2-5 are tables
    whose columns must match MANIFEST_COLUMNS exactly (header text is
    case-insensitive, spaces and hyphens read as underscores). A section with no
    table, or a header-only table, yields an empty list: an empty tabled
    section is a normal state (`<!-- questions: none -->`). Every section
    must be present. `.terms` maps term -> teaching anchor, the shape
    check_term_order takes.
    """
    sections: dict[str, list[str]] = {}
    current = None
    in_fence = False
    for line in markdown.splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
            continue
        m = None if in_fence else re.match(r"##\s+(.+?)\s*$", line)
        if m:
            current = next((s for s in MANIFEST_SECTIONS if s.lower() == m.group(1).lower()), None)
            if current:
                sections[current] = []
        elif current and not in_fence:
            sections[current].append(line)
    for name in MANIFEST_SECTIONS:
        if name not in sections:
            raise ValueError(f"manifest is missing section '{name}'")

    out = Manifest()
    header_rows = _table_rows("Run header", sections["Run header"], ("field", "value"))
    out.header = {_norm_col(r["field"]): r["value"] for r in header_rows}
    missing = [f for f in MANIFEST_HEADER_FIELDS if f not in out.header]
    if missing:
        raise ValueError(f"manifest section 'Run header' is missing fields {missing}")
    out.sources = _table_rows("Sources", sections["Sources"], MANIFEST_COLUMNS["Sources"])
    out.questions = _table_rows("Questions", sections["Questions"], MANIFEST_COLUMNS["Questions"])
    for r in _table_rows("Terms", sections["Terms"], MANIFEST_COLUMNS["Terms"]):
        out.terms[r["term"]] = r["taught_at"]
        out.terms_first_used[r["term"]] = r["first_used_at"]
    out.batches = _table_rows("Batches", sections["Batches"], MANIFEST_COLUMNS["Batches"])
    out.open_items = [
        re.sub(r"^\s*[-*]\s+", "", ln).strip() for ln in sections["Open items"] if re.match(r"\s*[-*]\s+\S", ln)
    ]
    return out


_FAILED_STATUSES = {"failed", "unreachable"}
_KNOWN_STATUSES = _FAILED_STATUSES | {"proposed", "pending", "fetched"}
_URL_TOKEN = re.compile(r"https?://[^\s)>\]]+")


def check_failed_batch(manifest: Manifest) -> list[str]:
    """A batch whose every source failed emits no entries and logs every failure.

    Fails closed. For each batch number whose sources are all failed or
    unreachable: no Questions row may carry that batch number, and each failed
    URL must appear, as an exact URL token, in an Open items line. A failed or
    unreachable source with a blank Batch cell cannot be attributed to a batch,
    so it is itself a problem. A status outside the documented set (a typo, or
    'failed (403)') is reported as a 'warn:' and counts as failed, so it cannot
    hide an all-failed batch. Pending
    or proposed sources with no batch, and batches with a read source, are not
    judged here. A batch with no Sources rows is not judged either.
    """
    problems = []
    by_batch: dict[str, list[dict]] = {}
    for s in manifest.sources:
        status = s["status"].strip().lower()
        batch = s["batch"].strip()
        if status not in _KNOWN_STATUSES:
            problems.append(f"warn: source {s['url']}: unrecognised status '{s['status']}'; counted as failed")
        if status in _FAILED_STATUSES and not batch:
            problems.append(f"source {s['url']} is {status} but has no batch number; its failure cannot be checked")
        if batch:
            by_batch.setdefault(batch, []).append(s)
    logged = {u.rstrip(".,;:") for item in manifest.open_items for u in _URL_TOKEN.findall(item)}
    for batch, srcs in by_batch.items():
        # Unrecognised statuses count as failed: when it cannot classify, the check assumes the worst.
        if any(s["status"].strip().lower() in _KNOWN_STATUSES - _FAILED_STATUSES for s in srcs):
            continue
        for q in manifest.questions:
            if q["batch"].strip() == batch:
                problems.append(f"batch {batch}: every source failed but entry '{q['anchor']}' was emitted")
        for s in srcs:
            if s["url"].strip() not in logged:
                problems.append(f"batch {batch}: failed source '{s['url']}' is not logged under Open items")
    return problems


# --- 6. Document runner and CLI ---------------------------------------------

@dataclass
class Report:
    violations: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    entry_count: int = 0

    def add(self, messages: list[str]) -> None:
        for m in messages:
            if m.startswith("warn:"):
                self.warnings.append(m[len("warn:"):].strip())
            else:
                self.violations.append(m)


_PLACEHOLDER = re.compile(r"\*add:[^*\n]*\*")
_MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
_MONTH_YEAR = re.compile(
    r"\b(" + "|".join(m + r"[a-z]*" for m in _MONTHS) + r")\.?,?\s+((?:19|20)\d{2})\b", re.I
)
_PERCENT = re.compile(r"\d[\d,]*(?:\.\d+)?\s?%")
# A number with its unit or multiplier attached ("200ms", "10x", "8GB", "40k", "2.5M", "30-day" -> "30").
# `(?<![\w.#])` skips digits inside identifiers ("B.1.2", "topic-2"); p95/p99 are kept whole.
_BARE_NUMBER = re.compile(r"\bp\d{2,3}\b|(?<![\w.#])\d(?:[\d,]*\d)?(?:\.\d+)?[A-Za-z\u00b5\u00d7]*")
_LIST_MARKER = re.compile(r"^\s*\d+[.)]\s", re.M)
_ANCHOR_TAG = re.compile(r'<a id="[^"]*"></a>')
_LINK_TARGET = re.compile(r"\]\(#[^)]*\)")


def _preservable(text: str) -> tuple[set[str], set[str], set[str]]:
    """(placeholders, dates, metrics) in `text`. Dates: month-year and bare years.
    Metrics: percentages and other numbers. Anchors, link targets and list markers
    are structure the rewrite is allowed to add, so they are blanked first."""
    placeholders = {" ".join(m.split()) for m in _PLACEHOLDER.findall(text)}
    text = _PLACEHOLDER.sub(" ", text)
    text = _ANCHOR_TAG.sub(" ", text)
    text = _LINK_TARGET.sub("]", text)
    text = _LIST_MARKER.sub("", text)
    dates = {f"{m[:3].lower()} {y}" for m, y in _MONTH_YEAR.findall(text)}
    text = _MONTH_YEAR.sub(" ", text)
    metrics = {re.sub(r"[\s,]", "", m) for m in _PERCENT.findall(text)}
    text = _PERCENT.sub(" ", text)
    for n in _BARE_NUMBER.findall(text):
        n = n.replace(",", "").replace("\u00d7", "x")
        (dates if re.fullmatch(r"(?:19|20)\d{2}", n) else metrics).add(n)
    return placeholders, dates, metrics


def check_preservation(original: str, rewritten: str) -> list[str]:
    """Compare a rewrite with its original; report personal content lost or invented.

    Reports: an `*add: ...*` placeholder in one text and not the other; a date or
    any other number in the original and not the rewrite (lost; false positives are
    accepted, a silently lost measurement cannot be recovered); a number, percentage or
    date in the rewrite and not the original (invented). Month names compare by
    their first three letters, so "December 2016" matches "Dec 2016". Set-based:
    it cannot see a number moved to the wrong entry, so read the diff too.
    """
    o_ph, o_dates, o_met = _preservable(original)
    r_ph, r_dates, r_met = _preservable(rewritten)
    out = []
    out += [f"placeholder lost in rewrite: {p}" for p in sorted(o_ph - r_ph)]
    out += [f"placeholder not in original: {p}" for p in sorted(r_ph - o_ph)]
    out += [f"date lost in rewrite: {d}" for d in sorted(o_dates - r_dates)]
    out += [f"metric lost in rewrite: {m}" for m in sorted(o_met - r_met)]
    out += [f"invented date: {d}" for d in sorted(r_dates - o_dates)]
    out += [f"invented metric: {m}" for m in sorted(r_met - o_met)]
    return out


def check_document(path, manifest_path=None, part_a_sections=()) -> Report:
    """Run every check on one document.

    `part_a_sections`: an entry is Part A (block rules waived) when its `part`
    heading starts with any of these strings. `manifest_path` lists questions
    from outside the guide (a manifest file, see parse_manifest). With a manifest, term order runs
    against its Terms table, known anchors being its Questions anchors.

    A manifest also brings check_failed_batch: a batch whose every source
    failed must have emitted no entries. So a conformant document can still
    fail when given a manifest, because the manifest is where "we never
    actually read anything" is recorded. Its 'warn:' lines stay warnings.
    """
    markdown = Path(path).read_text(encoding="utf-8")
    entries = parse_entries(markdown)
    report = Report(entry_count=len(entries))
    for e in entries:
        part_a = any(h.startswith(s) for h in (*e.ancestors, e.part) for s in part_a_sections)
        report.add(check_blocks(e, part_a))
        report.add(check_lengths(e))
        # Part A years are the user's own resume dates; its money, % and versions stay gated.
        report.add(check_citation_gate(e, years=not part_a))
    report.add(check_anchors(entries))
    report.add(check_index(markdown, entries))
    manifest = parse_manifest(Path(manifest_path).read_text(encoding="utf-8")) if manifest_path else Manifest()
    # `entries` is the whole guide, so any manifest row whose anchor is in it is skipped, earlier
    # batches included: the guide's own entries are already compared pairwise. Rows whose
    # anchor is absent from the guide are the ones that stand for outside questions.
    here = {e.anchor for e in entries}
    report.add(check_duplicate_questions(entries, [q["question"] for q in manifest.questions if q["anchor"] not in here]))
    report.add(check_failed_batch(manifest))
    if manifest.terms:
        report.add(check_term_order(entries, manifest.terms, {q["anchor"] for q in manifest.questions}))
    return report


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Check an interview-prep guide against the format rules.")
    parser.add_argument("doc")
    parser.add_argument("--manifest", help="manifest file, read after this batch's rows are written; Questions rows whose anchor is in the checked guide are skipped (the guide's entries are already compared with each other)")
    parser.add_argument("--part-a", action="append", default=[], metavar="PREFIX",
                        help="heading prefix of a Part A section (repeatable); exempt from block rules")
    parser.add_argument("--original", metavar="PATH",
                        help="the document being rewritten; also runs the preservation comparison "
                             "(lost placeholders, dates, metrics; invented ones) of the checked doc against it")
    args = parser.parse_args(argv)
    if any(not p.strip() for p in args.part_a):
        parser.error("--part-a needs a non-empty heading prefix (an empty one matches every entry)")
    try:
        report = check_document(args.doc, args.manifest, tuple(args.part_a))
    except ValueError as exc:   # malformed manifest: not the same as a failing document
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.original:
        try:
            original = Path(args.original).read_text(encoding="utf-8")
        except OSError as exc:
            print(f"error: cannot read --original: {exc}", file=sys.stderr)
            return 2
        report.add(check_preservation(original, Path(args.doc).read_text(encoding="utf-8")))
    for w in report.warnings:
        print(f"warning: {w}")
    for v in report.violations:
        print(f"violation: {v}")
    print(f"{report.entry_count} entries, {len(report.violations)} violations, {len(report.warnings)} warnings")
    return 1 if report.violations else 0


if __name__ == "__main__":
    sys.exit(main())
