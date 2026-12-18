# Supplying a job description

A job description lets the skill add a table that sets each requirement against the evidence on your resume. It shows you, before the interview, where your resume is strong and where you will be pressed.

Hand the job description in the same way as any other file; see [inputs and hosts](inputs-and-hosts.md). If it cannot be read in full, the skill asks you to paste the text and adds no table until you do. It never infers requirements from a job title, a company name or what similar postings usually say. Without a job description, there is no table and none is invented.

## The table

There is one row per requirement, in the order the job description gives them. A sentence listing several tools becomes one row per tool, so each can be rated alone. The columns are:

| Column | What it holds |
|---|---|
| Requirement | The job description's own wording, marked required or preferred as the job description marks it. |
| Evidence | The resume lines that support it, plus `*add: …*` for anything only you can say. |
| Strength | One of four ratings. |
| Note | A pointer to the project deep-dive where the evidence is told, or to the gap entry. |

A schematic row:

| Requirement | Evidence | Strength | Note |
|---|---|---|---|
| Requirement R1, required | Role Y at Company X: *add: what was built, and the scale* | partial | see the deep-dive for Project P |

The evidence column holds only what your resume states or what you told the skill. Whatever you tell the skill counts as evidence, but it is marked as told by you rather than stated on the resume, and it supports a row only as far as you stated it. The note says the resume does not yet show it. So fill placeholders only with what is true. The skill does not infer experience from a job title or an employer's industry, and it does not reword a requirement so that your evidence fits.

## The four ratings

The rating follows what the resume states now. Your confidence, how much you want the job, and a promise to learn quickly do not raise it.

- **Strong.** The resume states, in a dated role or project, that you did this specific thing, and names a scope or an outcome. Naming only the tool is not enough.
- **Partial.** The resume states, in a dated role or project, that you did this specific thing but gives no scope and no outcome. It also covers work the resume itself describes as the same kind of problem with a different tool. Whether work counts as adjacent is decided by the resume's own words, or by you saying so, never by the skill's own judgment of similarity.
- **Weak.** The only support is indirect, such as coursework or a skills-list entry with no dated role or project behind it.
- **Gap.** Nothing on the resume supports it.

When the skill is unsure, it rates lower. A low rating costs you some extra preparation. A high one could send you into an interview believing something your resume does not carry. A rating can rise once you fill in the placeholders.

## Honest gaps and bridge lines

A gap is named plainly, in its own entry. It is not hidden in a note, and it is not covered by stretching nearby experience. A weak row gets the same treatment, because you would speak about it the same way.

Each gap and each weak row gets a **bridge line**: what you could truthfully say aloud about not having it yet. A schematic one:

> "I have not worked with Tool T in a role. *add: how Project P relates to Tool T, if it does* *add: what I am doing about it, if anything*"

A bridge line may not:

- claim experience your resume does not support;
- say you are learning, studying or building something unless you told the skill so;
- soften a denial, so "no experience" does not become "limited exposure";
- say your experience "transfers" or is "similar" unless you supplied that;
- join two true facts with "because", "so" or "which led me to" unless you supplied the link.

Where the facts you gave run out, the line stops or takes a placeholder.

## A job description but no resume

The skill lists the requirements, and every row comes back **unrated, awaiting your resume**. The evidence cell is a placeholder, the strength is "unrated", no gap is recorded and no bridge line is written. Without a resume read in full, the skill does not know you lack anything, and a bridge line would put a denial in your mouth that you never made. It asks for the resume instead. To supply one, see [your resume](your-resume.md).

## What else the job description changes

It changes selection and emphasis, never facts. Projects that evidence more of the required items get deep-dives. Subject topics that match required items get more depth, within the ceilings in [the output format](output-format.md). Preferred items get less, and topics the job description never touches are not padded. The skill also points at the resume lines an interviewer for this role is likely to press, such as every number in the evidence column, and leaves you to supply the answer. The job description is recorded as a source in [the manifest](manifest.md), and each unfilled placeholder is listed as an open item.

For what the skill refuses to do, see [limits and safety](limits-and-safety.md).
