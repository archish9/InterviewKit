# JD mapping: requirements against evidence

When the user supplies a job description (JD), the guide gains a requirement-to-evidence mapping, and the rest of the guide becomes JD-aware. With no JD, produce neither and do not invent a JD. The mapping shows the user, before the interview, where the resume is strong and where they will be pressed.

Entry format, anchors and length limits live in `references/answer-template.md`. The manifest and its lifecycle live in `references/manifest-format.md`. Sourcing lives in `references/research-policy.md`. The resume-derived evidence, its block set and its no-fabrication rules live in `references/part-a-resume.md`. Follow those; this file adds only what is specific to the JD.

## 1. Reading the JD

A JD is a local document. Use the local-document probe in `references/research-policy.md` (file read, then PDF extraction, then ask the user to paste). **An unreadable, garbled, truncated or partial JD produces no mapping until the user pastes the text.** Never infer requirements from a filename, a job title alone, a company name, a partial read or what similar postings usually say. The same applies to the resume: evidence needs a resume read in full, per `references/part-a-resume.md`. With a JD but no resume (or a resume you could not read in full), list the requirements only. Every row is **unrated, awaiting resume**: the evidence cell is `*add: …*`, the strength is "unrated", and no gap is named and no bridge line is written, because with no resume read you do not know that the user lacks anything, and a bridge line would put a denial in their mouth that may be false. Ask for the resume instead.

## 2. Evidence comes from the resume, and only from it

The no-fabrication rules in `references/part-a-resume.md` govern every cell you write here. The JD-specific consequence:

- An evidence cell carries only what the resume states, or what the user told you in this conversation. It points at the resume line (employer and role, or project name) so the user can check it.
- Anything only the user knows (a figure, their own part in a team project, a result, how long they used a tool) takes an `*add: …*` placeholder. Do not infer experience from a job title, an employer's industry or a stack the user's team happened to use.
- Evidence the user told you in this conversation counts as evidence, and is marked as told by the user rather than stated on the resume. The ratings in section 3 are defined on resume text; told evidence may support a row only as far as the user stated it, and the note says the resume does not yet show it.
- A requirement is not met because the JD says it is common, or because a nearby skill makes it plausible. Adjacent experience is adjacent: record it as such (section 4), never as the requirement itself.
- Do not reword the JD's requirement so that it matches the evidence. Quote or closely paraphrase the JD; change the requirement and you have answered a question nobody asked.

## 3. The mapping table

One row per requirement, in the JD's own order. Split a bundled requirement (a sentence listing several tools) into one row each, so each can be rated alone. Columns, in this order:

| Requirement | Evidence | Strength | Note |
|---|---|---|---|

- **Requirement:** the JD's wording, marked required or preferred as the JD marks it. Do not promote a preferred item to required or the reverse.
- **Evidence:** the resume lines that support it, with `*add: …*` for what only the user can supply. Empty means a gap, never an invented line.
- **Strength:** one of the four ratings below.
- **Note:** a pointer to the Part A deep-dive or anchor where the evidence is told, or, for a gap, a pointer to its gap entry. The bridge line itself lives in the gap entry, not in the note.

Illustration, schematic only: `| Requirement R1, required | Role Y at Company X: *add: what was built, and the scale* | partial | see the deep-dive for Project P |`.

### The strength ratings

A rating is a judgment, not a fact, so each level is defined by what the resume supports. The definition decides the rating; enthusiasm, the user's confidence, and how much the user wants the job do not.

- **Strong:** the resume states, in a dated role or project, the user doing this specific thing, **and** names a scope or an outcome for it. Naming only the tool is not strong.
- **Partial:** the resume states, in a dated role or project, the user doing this specific thing but with no scope and no outcome; or states work the resume itself describes as the same kind of problem with a different tool. Whether work is adjacent is decided by the resume's own words, or by the user saying so, never by your judgment of similarity.
- **Weak:** the only support is indirect, including, for example, coursework, or a mention in a skills list with no dated role or project attached. Text test: if no dated role or project line names the user doing the thing, it is at most weak. A skills-list entry with no project behind it is never above weak.
- **Gap:** nothing stated on the resume supports it.

Rules on the ratings. A rating is never raised because the user says they can learn it quickly, because the JD is flexible, or because the evidence would be strong if the `*add: …*` were filled: rate on what is stated on the resume now, and note that the rating can rise once the user supplies it. When in doubt, rate lower: an under-rated row costs the user some preparation, and an over-rated one sends them into an interview believing a claim the resume does not carry. The rating labels are the one deliberately closed list in this file: use exactly these four, and do not add "strong-ish" or a score.

## 4. Honest gaps and bridge lines

Every row rated gap is named plainly as a gap, in its own entry, not hidden in a note. It is never papered over by stretching adjacent evidence, and a row is not rated weak to avoid naming it: if no dated role or project line names the user doing the thing, and the weak definition's indirect support is also absent, the row is a gap. A weak row gets a bridge line as well, since it is spoken about the same way.

Each gap gets a **bridge line**: what you would truthfully say, aloud, in the user's first person, about not having it yet. It is spoken as the user's own words, so:

- **A bridge line never claims experience the resume does not support.** It may name only facts from the resume or from the user. It may state the gap ("I have not used Tool T in a role"), then name adjacent experience only as a plain resume fact, limited to what the resume or the user already states as adjacent, and state a next step only if the user said it is true.
- **No invented connective.** Do not join two true facts with a link unless the user supplied that link. The forms include, for example, because, so, in-order-to, "which led me to", a colon, a dash, "and so", and bare juxtaposition that makes the second fact read as the reason for, the answer to or the substitute for the first. Where the sequence itself implies a motive or a remedy, break it into separate statements or put `*add: …*` between them. "I moved into X to prepare for Y" asserts a motive the user never gave, even when both halves are real. Put `*add: …*` where a motive or plan belongs.
- **No claimed plan.** Do not write that the user is learning, studying, building or planning something unless the user said so. Offer `*add: what I am doing about it, if anything*` instead.
- **No softened denial.** Do not turn "no experience" into "limited exposure", "familiar with" or "have worked around" unless the resume or the user says so.
- **No claimed transferability or similarity.** "My X transfers directly to Y" and "X is similar to Y" are assertions nobody supplied. State only the bare fact, or put `*add: how X relates to Y*`.
- Phrasing verbs such as frame, position or craft do not license any of the above. Where supplied facts run out, the line stops or takes a placeholder.

Every enumeration in this file is illustrative, apart from the four rating labels: "including, for example" means a claim that is not on the list is not thereby allowed. If a statement is not on the resume or from the user, it is a placeholder. Never reason that an invented claim is fine because it is not on the list.

Illustration, schematic only: `**Bridge line:** "I have not worked with Tool T in a role. *add: how Project P relates to Tool T, if it does* *add: what I am doing about it, if anything*"`.

## 5. Making the rest of the guide JD-aware

A supplied JD changes selection and emphasis. It never changes the facts.

- **Project deep-dives.** Choose which projects get a deep-dive by the number and strength of JD requirements each one evidences. The deep-dive's content is still governed by `references/part-a-resume.md`.
- **Technical depth.** The parts of the subject guide that match required JD items get depth, within the entry limits of `references/answer-template.md`; preferred items get less; topics the JD never touches are not padded. A JD requirement outside the subject guide's scope is mapped and, if it needs teaching, handed to the procedure in `references/gap-fill.md`.
- **Likely probes.** Flag the resume lines an interviewer for this role would press: a resume point that touches a required JD item, a rated partial or weak row, and each number in the evidence column, which will be asked about. Flag by pointing at the line and adding a prompt for the user's real answer; do not write the answer.
- **Manifest.** Record the JD as a source and each unfilled `*add: …*` as an Open item, per `references/manifest-format.md`, so the user can see what remains.

## 6. Before you finish

Read the mapping once against the resume and the JD. Every requirement row must match a JD line. Every evidence cell, and every sentence of a bridge line, must trace to the resume or to something the user said. Check each rating against its definition in section 3 and lower any you cannot justify from stated text. Anything that fails is removed or replaced with `*add: …*`. Then tell the user the gaps, the placeholders and the likely probes in your reply.
