# Supplying your resume

A resume lets the skill add Part A to your guide. Part A is the personal half: the things you will be asked about yourself, as opposed to the subject. The skill can research a subject. It cannot research your history, because only you know it. So the one rule on this page outranks every other: the skill never makes up a fact about you.

## If you do not supply a resume

There is no Part A, and the same is true of a resume the skill could not read in full. The skill produces the subject-knowledge parts of the guide on their own and invents no background for you. It will not guess at one from your job title, your name or the role you are preparing for. If you add a resume later, Part A can be added then.

## How to hand it in

Give the skill the file, or paste the text. How a file is handed in, and what the skill does when your tool cannot read it, is covered in [inputs and hosts](inputs-and-hosts.md).

Part A needs exact titles and month-level dates, so the skill is strict about one thing: it needs to read the whole resume. If the file is garbled, cut short or only partly readable, it asks you to paste the text. It does not fill in dates, titles or employers from a filename, a job description or a profile page. Until it has read the full resume, there is no Part A.

## What Part A contains

1. **An introduction at 60 seconds and at 2 minutes.** Two spoken versions of "tell me about yourself", in your own first person, built only from facts on your resume.
2. **Answers to the questions your resume invites.** One entry per red flag found (see below).
3. **A project cheat-sheet table.** One row per project: name, role, stack, scale and outcome.
4. **Project deep-dives.** One per significant project: the problem, your part, the decisions and trade-offs, the result, and the follow-up questions likely to come next.
5. **Behavioural questions in Situation, Task, Action, Result form,** drawn from events on your resume. A resume line gives at most an outcome, so expect these to come back largely as `*add: …*` prompts for you to fill in, not as written stories.

Part A entries do not use the full entry layout described in [the output format](output-format.md). The skill cannot write your first-person answer to "what did you do during that gap", so these entries use different blocks where they fit: your actual timeline, suggested wording to say, an angle (what to lead with), and the follow-up questions only you can answer. Some entries are plain prose, or only a question put to you.

## The `*add: …*` placeholders

Wherever your resume does not say something, the skill leaves a placeholder for you to fill in. A schematic example:

> Role Y at Company X: *add: what you built, and the scale*

The skill never fills one in. A plausible guess is the dangerous case, because you might repeat it in an interview as if it were true. So the skill does not supply a figure, a typical industry number or a reasonable-sounding story.

The rule covers wording as well as numbers. If it is not on your resume and you have not told the skill, it gets a placeholder. That includes your motive for a move, your reason for leaving a job, why you chose a project, how big the team was, what you personally contributed, and what the result was. It also applies to how facts are joined: the skill does not link two true facts with "because" or "which led me to" unless you supplied that link, since the link would state a motive you never gave.

Every placeholder still unfilled is listed under open items in [the manifest](manifest.md), so you can see what remains. Fill them in yourself, in your own words, and only with what is true. Anything you tell the skill becomes evidence marked as told by you, not as stated on your resume.

## The six red flags

The skill reads your resume date by date and line by line, and looks for six kinds of thing an interviewer may ask about. For each one it finds, it writes one entry: the question as it would be asked, your actual timeline as the resume states it, and a prompt for your real answer. If it finds nothing in a class, it tells you so rather than inventing a flag.

| Flag | What it looks for | What it asks you |
|---|---|---|
| Gap | Over three months between one role ending and the next starting, or since your latest role ended. With years but no months, it cannot tell, so it asks for months. | What is the truthful one-line account of that time? The skill does not pick the reason. |
| Title mismatch | Your headline title differs in level or function from the titles in your experience section, especially the latest. It also compares the same employer's title wherever it appears. | What explains the difference? |
| Tenure | Roles under about a year, especially two or more in a row, or one more than double the median of your others. A role your resume marks as fixed-term (an internship or contract) is not asked about for length alone. A short role not marked that way is asked about, so mark it on your resume if it was fixed-term. | What happened? Short stays often have causes the resume cannot show, so it asks and does not guess. |
| Career switch | A change of function or domain between adjacent roles. | What led to the switch, and what carries over? |
| No stated measurement | Every number on the resume (a percentage, a count, a money figure, a latency, a scale) is flagged as one that will be questioned. It checks whether the baseline, method and period are stated, and adds a placeholder only where they are not. | How was this measured, and against what baseline? |
| Future dates | A start or end date after today, other than a marked expected graduation or future role. | Is this a typo? The skill does not correct it. |

The tenure thresholds are screening rules of thumb. A hit means "ask you", not "this is a problem".

If your resume contradicts itself, the skill does not choose one version. It raises the conflict as a question for you.

## Before it hands over

The skill checks Part A once against your resume. Anything that does not trace to the resume or to something you said is removed or replaced with a placeholder. It then lists the open placeholders and unresolved flags in its reply.

Illustrations on this page and in the guides are deliberately generic (`Company X`, `Role Y`, `*add: …*`) so none of them can be mistaken for a real person's history.

For the refusals in full, see [limits and safety](limits-and-safety.md). To add a job description, see [the job description page](job-description.md).
