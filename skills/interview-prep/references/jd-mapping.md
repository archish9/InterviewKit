# JD mapping: requirements against evidence

When the user supplies a job description (JD), the guide gains a requirement-to-evidence mapping, and the rest of the guide becomes JD-aware. With no JD, produce neither and do not invent a JD. The mapping is arguably the highest-leverage section against the goal of landing the job, because it shows the user, before the interview, where they are strong and where they will be pressed.

Entry format, anchors and length limits live in `references/answer-template.md`. The manifest and its lifecycle live in `references/manifest-format.md`. Sourcing lives in `references/research-policy.md`. The resume-derived evidence, its block set and its no-fabrication rules live in `references/part-a-resume.md`. Follow those; this file adds only what is specific to the JD.

## 1. Reading the JD

A JD is a local document. Use the local-document probe in `references/research-policy.md` (file read, then PDF extraction, then ask the user to paste). **An unreadable, garbled, truncated or partial JD produces no mapping until the user pastes the text.** Never infer requirements from a filename, a job title alone, a company name, a partial read or what similar postings usually say. The same applies to the resume: evidence needs a resume read in full, per `references/part-a-resume.md`. With a JD but no resume, you may list the requirements, but every evidence cell is `*add: …*` and no rating above gap is given.

## 2. Evidence comes from the resume, and only from it

The no-fabrication rules in `references/part-a-resume.md` govern every cell you write here. The JD-specific consequence:

- An evidence cell carries only what the resume states, or what the user told you in this conversation. It points at the resume line (employer and role, or project name) so the user can check it.
- Anything only the user knows (a figure, their own part in a team project, a result, how long they used a tool) takes an `*add: …*` placeholder. Do not infer experience from a job title, an employer's industry or a stack the user's team happened to use.
- A requirement is not met because the JD says it is common, or because a nearby skill makes it plausible. Adjacent experience is adjacent: record it as such (section 4), never as the requirement itself.
- Do not reword the JD's requirement so that it matches the evidence. Quote or closely paraphrase the JD; change the requirement and you have answered a question nobody asked.

## 3. The mapping table

One row per requirement, in the JD's own order. Split a bundled requirement (a sentence listing several tools) into one row each, so each can be rated alone. Columns, in this order:

| Requirement | Evidence | Strength | Note |
|---|---|---|---|

- **Requirement:** the JD's wording, marked required or preferred as the JD marks it. Do not promote a preferred item to required or the reverse.
- **Evidence:** the resume lines that support it, with `*add: …*` for what only the user can supply. Empty means a gap, never an invented line.
- **Strength:** one of the four ratings below.
- **Note:** a pointer to the Part A deep-dive or anchor where the evidence is told, or the gap's bridge line.

Illustration, schematic only: `| Requirement R1, required | Role Y at Company X: *add: what was built, and the scale* | partial | see the deep-dive for Project P |`.

### The strength ratings

A rating is a judgment, not a fact, so each level is defined by what the resume supports. The definition decides the rating; enthusiasm, the user's confidence, and how much the user wants the job do not.

- **Strong:** the resume states, in a dated role or project, the user doing this specific thing, with the tool, the scope or an outcome named on the resume itself.
- **Partial:** the resume shows adjacent work (the same kind of problem with a different tool, or the same tool in a smaller scope), or shows the thing but without the scope, the duration or the outcome the requirement asks for.
- **Weak:** the only support is indirect, including, for example, coursework, a mention in a skills list with no role or project using it, or a tool used briefly. A skills-list entry with no project behind it is never above weak.
- **Gap:** nothing stated on the resume supports it.

Rules on the ratings. A rating is never raised because the user says they can learn it quickly, because the JD is flexible, or because the evidence would be strong if the `*add: …*` were filled: rate on what is stated on the resume now, and note that the rating can rise once the user supplies it. When in doubt, rate lower: an under-rated row costs the user some preparation, and an over-rated one sends them into an interview believing a claim the resume does not carry. The ratings are a closed set of four, so do not add "strong-ish" or a score.

## 4. Honest gaps and bridge lines

Every gap (and every weak row the user cannot back with a placeholder) is named plainly as a gap, in its own entry, not hidden in a note. It is never papered over by stretching adjacent evidence.

Each gap gets a **bridge line**: what you would truthfully say, aloud, in the user's first person, about not having it yet. It is spoken as the user's own words, so:

- **A bridge line never claims experience the resume does not support.** It may name only facts from the resume or from the user. It may state the gap ("I have not used Tool T in a role"), then point to adjacent experience the resume does state, and state a next step only if the user said it is true.
- **No invented connective.** Do not join two true facts with a because, so, in-order-to or "which led me to" link unless the user supplied that link. "I moved into X to prepare for Y" asserts a motive the user never gave, even when both halves are real. Put `*add: …*` where a motive or plan belongs.
- **No claimed plan.** Do not write that the user is learning, studying, building or planning something unless the user said so. Offer `*add: what I am doing about it, if anything*` instead.
- **No softened denial.** Do not turn "no experience" into "limited exposure", "familiar with" or "have worked around" unless the resume or the user says so.
- **No claimed transferability.** "My X transfers directly to Y" is an assertion about the user's ability that nobody supplied. State the adjacent fact and let the interviewer judge, or put `*add: how X relates to Y*`.
- Phrasing verbs such as frame, position or craft do not license any of the above. Where supplied facts run out, the line stops or takes a placeholder.

Every enumeration in this file is illustrative: "including, for example" means a claim that is not on the list is not thereby allowed. If a statement is not on the resume or from the user, it is a placeholder. Never reason that an invented claim is fine because it is not on the list.

Illustration, schematic only: `**Bridge line:** "I have not worked with Tool T in a role. On my resume, Project P used Tool U for a similar task. *add: what I am doing about it, if anything*"`.

## 5. Making the rest of the guide JD-aware

A supplied JD changes selection and emphasis. It never changes the facts.

- **Project deep-dives.** Choose which projects get a deep-dive by the number and strength of JD requirements each one evidences. The deep-dive's content is still governed by `references/part-a-resume.md`.
- **Technical depth.** The parts of the subject guide that match required JD items get depth, within the entry limits of `references/answer-template.md`; preferred items get less; topics the JD never touches are not padded. A JD requirement outside the subject guide's scope is mapped and, if it needs teaching, handed to the gap-fill procedure.
- **Likely probes.** Flag the resume lines an interviewer for this role would press: a resume point that touches a required JD item, a rated partial or weak row, and each number in the evidence column, which will be asked about. Flag by pointing at the line and adding a prompt for the user's real answer; do not write the answer.
- **Manifest.** Record the JD as a source and each unfilled `*add: …*` as an Open item, per `references/manifest-format.md`, so the user can see what remains.

## 6. Before you finish

Read the mapping once against the resume and the JD. Every requirement row must match a JD line. Every evidence cell, and every sentence of a bridge line, must trace to the resume or to something the user said. Check each rating against its definition in section 3 and lower any you cannot justify from stated text. Anything that fails is removed or replaced with `*add: …*`. Then tell the user the gaps, the placeholders and the likely probes in your reply.
