# What the skill refuses to do

The `interviewkit` skill is built to leave things out rather than guess. A guide that teaches a confident falsehood is worse than no guide, because you will say it aloud in an interview. This page lists each thing the skill refuses to do and why. The first few come from [the seven rules](the-seven-rules.md).

## It will not state a fact it did not read

- **No unsourced number.** Every number, version, price, benchmark figure and dated fact must carry a link to a page the skill read in this run. If it cannot source one, the claim is left out or marked unverified, and it is logged as an open item for you. It does not smooth it over from memory. The spoken "Interview-ready answer" paragraph carries no links, so any figure in it must already be cited in the entry above it. Knowledge from memory may explain how something works. It may not supply a name, version, default, limit, date or the behaviour of a named product.
- **No label excuses a claim.** Calling a figure "illustrative" or "well known" does not exempt it. A figure only counts as illustrative if it is phrased as a hypothetical ("suppose 200 requests arrive") and describes no real system.
- **A failed page is never filled from memory.** The skill first looks for the same material elsewhere. If it finds nothing, it leaves the claim out and logs the failure as an open item.
- **A batch where every source failed writes nothing.** If every source failed, the batch emits no entries. It reports what failed and why, updates the manifest and stops. It does not write from memory to look finished, and it does not borrow the next batch's sources. You decide whether to supply other sources, paste text, or drop the topic.

## It will not invent your history

- **No invented resume facts.** Only you know your history. Every fact in the personal half must come from the resume or from something you told the skill. Where the answer lives only in your head, such as how a figure was measured or why you moved jobs, the guide leaves a placeholder of the form `*add: …*` for you to fill. It does not fill the gap with a plausible figure or story.
- **No Part A without a resume.** With no resume, the skill produces the subject-knowledge parts alone. It does not make up a background.
- **Unrated rows without a resume.** With a job description but no resume, the skill lists the requirements only. Every row is marked unrated, awaiting your resume, and the evidence cell is a placeholder. It names no gaps and writes no bridge lines. The reason is that without the resume it does not know you lack anything, so a bridge line would put a denial in your mouth that may be false. It asks for the resume instead. Where a rating is given, it is never raised because you say you can learn something quickly, and when the skill is unsure it rates lower.
- **A resume it cannot read is asked for, not inferred.** The same goes for a job description.
- **It does not quietly change your own words.** In rewrite mode your timelines, metrics, project details, "Say this" scripts and `*add: …*` placeholders are kept exactly. A number in your document with no source behind it is kept and listed as an open item for you to confirm. It is not deleted or "corrected".

## It will not touch your files unasked

- **It will never overwrite your file without an explicit filename.** By default the rewrite is saved as a new file beside the original, named `<name>.rewritten.md`, and the original is untouched. "Rewrite my guide" is not permission to overwrite. Only words that name the file are. Even then, the skill copies the original first.

## It will not guess what you are preparing for

- **It asks for role, seniority and stack.** If any is missing, it asks in one message before planning. It does not infer them silently. If your tool cannot ask, it states each assumption in its report and marks it `assumed` in the manifest's Run header, or it stops.

## It will not rush

- **It stops after every batch.** It never starts the next batch unless you ask. The first batch only plans, and waits for your approval before spending any research. See [batches and resuming](batches-and-resuming.md).

## What it is not for

The skill's own description says it is not for general resume writing, cover letters, or answering a single interview question. It builds study guides, rewrites existing prep documents, and adds the resume half and the job description map. For ways to resolve problems when it does not behave this way, see [troubleshooting](../troubleshooting.md).
