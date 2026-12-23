# Part A: the resume half

Part A is the personal half of a guide. Everything else in a guide is subject knowledge you research. Part A is the one thing you cannot research, because its facts live only in the user's own history. It exists **only when a resume is supplied**; with no resume, produce the subject-knowledge parts alone and do not invent a Part A.

Entry format, anchors and length limits live in `references/answer-template.md`. The manifest and its lifecycle live in `references/manifest-format.md`. Sourcing and the citation gate live in `references/research-policy.md`. Preservation when rewriting lives in `references/rewrite-mode.md`. Follow those; this file adds only what is specific to Part A.

## 1. The rule that outranks everything: never fabricate

**Only the user knows their history. You do not.** A fabricated metric, date, title, employer, team size or outcome is worse than a gap, because the user will repeat it in an interview as if it were theirs.

- Every fact in Part A must come from the resume text you read, or from something the user told you in this conversation. Nothing else.
- Where the answer exists only in the user's head (what they did during a gap, how a figure was measured, what a project's resolution rate was), write a truthful prompt or an `*add: …*` placeholder. Example form: `*add: resolution rate, and how it was measured*`. Leave the placeholder in the guide for the user to fill.
- **The rule covers narrative as well as figures.** Anything the resume does not state takes `*add: …*` unless the user has told you. Narrative is the easy place to slip, so the cases include, for example: motivation or "why this field", reasons for moving or leaving a job or switching careers, decisions and trade-offs, team size, the user's own contribution within a team project, the problem a project solved, its result, stakeholders, what you learned, why you chose this project, and the Situation, Task and Action of any STAR story. This list is illustrative, not closed: if it is not on the resume or from the user, it is a placeholder. An intro, an angle or a deep-dive may not assert a passion, a motive, a reason or an outcome the user has not given. For an employment gap, tell the user to prepare a truthful one-liner (whatever is actually true) and never pick the reason yourself.
- Do not fill a gap "helpfully" with a plausible figure, a typical industry number, or a reasonable-sounding story. A plausible guess is the dangerous case, so the more natural it feels, the more firmly you stop.
- Do not smooth a resume's inconsistency by choosing one version. Surface it as a red flag and ask.
- Illustrations in this file and in any guide you write must be obviously generic and schematic (`Company X`, `Role Y`, `*add: …*`). Never write example content that reads as a real person's history.

## 2. Reading the resume

Use the local-document probe in `references/research-policy.md`. Part A needs month-level dates and exact titles, so the consequence here is strict: **a resume you cannot read in full is asked for, never inferred.** If no read path works, or the text came back garbled, truncated or partial, ask the user to paste the resume text. Never infer dates, titles or employers from a filename, a partial read, a job description or a profile page. A resume you have not fully read produces no Part A until the user pastes it.

## 3. The five sections

1. **Intro at 60 seconds and at 2 minutes.** Two spoken versions of "tell me about yourself", built only from resume facts, in the user's first person. Where an intro needs a motive (why this field, why this move), put `*add: …*` there; do not write one.
2. **Resume red-flag Q&A.** One entry per flag found (section 5), each a question an interviewer would raise.
3. **Project cheat-sheet table.** One row per project: name, role, stack, scale, outcome. Cells the resume does not support hold `*add: …*`.
4. **Project deep-dives with likely follow-ups.** One per significant project: problem, your part, decisions and trade-offs, result, then likely follow-ups. Whatever the resume does not state about the problem, your part, decisions, trade-offs or result is an `*add: …*` prompt.
5. **Behavioural questions in STAR form.** Situation, Task, Action, Result, drawn from resume events. A resume line gives at most an outcome, so the Situation, Task and Action are `*add: …*` prompts and the Result is too, unless the resume or the user supplied each.

## 4. Part A's own block set

Part A entries are exempt from the mandatory blocks of the entry format in `references/answer-template.md`: they need no `**Interview-ready answer.**` paragraph, since a first-person answer to "what did you do during the gap" cannot be written by you. Use these blocks instead, where they fit:

- `**Your actual timeline:**` the dated facts from the resume, restated plainly, so the user sees what the interviewer sees.
- `**Say this:**` suggested wording, built only from supplied facts, with `*add: …*` where a fact is missing. Do not join two facts with a because, so, in-order-to or "which led me to" clause unless the user supplied that link; an invented connective asserts a motive even when each fact is real.
- `**Your angle:**` how to order and emphasise the supplied facts (what to lead with, what to own). The angle structures facts; it may not assert a reason, motive or outcome the user has not given, and those take `*add: …*`.
- `**Likely follow-ups:**` the next questions, each answerable only by the user.

Some entries are correctly plain prose, or only a truthful prompt for the user to answer.

**The exemption is exactly two things, and no more:**

1. The mandatory blocks of the entry format.
2. The four-digit-year clause of the citation gate, because those years are the user's own resume dates and have no web source.

Part A is **not** exempt from anything else. Money, percentage, version and other numeric claims are still gated by `references/research-policy.md`; a figure on the resume is sourced to the resume by saying so, and any outside claim you add needs a link. Part A is not exempt from no-fabrication (section 1), from the length limits in `references/answer-template.md` (cite its ceiling; do not copy a number from memory), or from the manifest: record Part A entries, their anchors and any open placeholders per `references/manifest-format.md`. Every unfilled `*add: …*` is an Open item, so the user can see what remains.

## 5. Red-flag detection

Scan the resume by reading it, date by date and line by line. Each class has a rule you can apply. For every hit, write one entry: the question as an interviewer would ask it, `**Your actual timeline:**`, and a prompt for the user's real answer.

1. **Employment gap over three months.** Order roles by start date. For each adjacent pair, compare the earlier role's end month with the next role's start month. A difference over three months is a flag. Also check the span after the latest role ends against today's date, unless the role is marked current. If only years are given with no months, you cannot rule a gap in or out: ask for months.
2. **Title mismatch.** Compare the headline title (in the header or summary) with the titles in the experience section, especially the latest. Any difference in level or function (headline "Senior Engineer", latest title "Engineer II") is a flag. Compare the same employer's title across places it appears.
3. **Unusually long or short tenure.** Compute each role's length in months. This is a prompt, not a verdict: the thresholds are screening heuristics with no source, and a hit means *ask the user*, not "this is a red flag". Short: under about a year, especially two or more consecutive. Long: a role more than double the median length of the other roles. A role the resume marks as fixed-term (internship, contract) is exempt: do not ask about its length alone. A short role not marked fixed-term is asked about. With only one role there is no median, so skip the long-tenure test. Short tenures are often contracts, layoffs or acquisitions and the resume cannot say which, so ask and never guess the reason.
4. **Career switch.** Compare the function of adjacent roles (for example, one discipline to another, or industry to industry). A change of function or domain is a flag. Interviewers ask what motivated it and what transfers.
5. **Metric with no stated measurement.** Every number on the resume (a percentage, a count, a money figure, a latency, a scale) is flagged as "this will be questioned; know how it was measured". Check whether the resume states the baseline, the method, and the period. Where it does not, add `*add: how this was measured, and against what baseline*`. Never supply the measurement yourself.
6. **Dates in the future.** Compare every date with today's date. A start or end date after today, other than a clearly marked expected graduation or future role, is a flag: it is most likely a typo, and the user must say which. Do not correct it yourself.

If a scan finds no hit in a class, say so in your reply rather than inventing a flag to fill the section.

## 6. Before you finish

Read your Part A once against the resume. Every date, title, employer, number and outcome must appear in the resume or in what the user said. Anything that does not is removed or replaced with `*add: …*`. Then list the placeholders and unresolved flags for the user in your reply.
