# What you can hand the skill

This page lists what the `interviewkit` skill accepts, what it needs from the tool you run it in to read each thing, and what it does when that tool cannot do something. It does not list which tools can do what, because the skill's own install notes do not say. For where to put the skill and how to start it, see the page for your assistant, linked from the [project README](../../README.md).

## What you can hand it

You can start with very little. A subject alone is enough, and the first batch then finds the sources. Everything else is optional.

| You give it | What it does with it | What it needs from your tool |
| --- | --- | --- |
| A subject or a role, with no sources | Searches for sources, proposes a list drawn only from results it saw in this run, and waits for your approval before reading any of them | Web search, and a way to read pages |
| URLs | Fetches every one you supply and writes from what it says. It does not skip one because it looks redundant | A way to read a page |
| Pasted text | Uses it as the page or document text. Pasting is also what the skill asks for when it cannot read something itself | Nothing |
| A local file | Opens the document, resume, job description or manifest you point at | A way to read files |
| A PDF | Extracts the text | A way to extract text from a PDF |
| An existing prep document | Rewrites it to the same rules. With new sources as well, it rewrites what exists and then adds entries from the sources | A way to read files |
| A resume | Adds the personal half of the guide, called Part A | A way to read files, with the whole resume readable |
| A job description | Adds a table that sets each requirement against the evidence in your resume | A way to read files, with the whole job description readable |

You can also give it your role, seniority and stack. If any of the three is missing, the skill asks for it in one message before it plans anything. It does not guess them. See [what the skill refuses to do](limits-and-safety.md) for the other things it will not do.

## How it copes with what your tool cannot do

The skill does not assume your tool has any particular ability, and it says so plainly if the tool has none. The rules for this are in the skill's research policy. Here is what it does in each case.

- **It cannot search the web.** It asks you for sources. It does not propose any.
- **It cannot read a page.** Before the first batch, the skill works out how your tool can read a page. It tries four ways in order and uses the first that works: a direct page-fetch tool; a web search that returns the page's actual text or passages, enough to quote the exact sentence a claim rests on; a helper that can fetch pages; and finally asking you to paste the page text. It tests this once with a real URL, remembers which one worked, and uses that for the whole run. A page title, a snippet or a URL is not reading, so it never goes ahead on one. If a fetch only returns a summary of the page rather than the page's own text, a figure or date from it is not accepted until it has been checked against the real page by some other route. If that is impossible, the claim is left out and listed as an open item.
- **It cannot read a local file or extract a PDF.** It asks you to paste the text. A resume or job description it cannot read in full, or that comes back garbled or cut short, is not used: the skill asks you for the text. It never fills the gap from a filename or from the other document.
- **It cannot write files.** It prints the guide's content in its reply, in the same structure. It also prints the whole manifest at the end of every batch and asks you to paste it back to resume. See [batches and resuming](batches-and-resuming.md) and [the manifest](manifest.md).
- **It cannot ask you a question.** It states each assumption in its report and records it in the manifest's Run header marked `assumed`, or it stops.

## What it will not do with these inputs

- With no resume, it does not invent a background. It writes the subject-knowledge parts alone, with no Part A.
- With no job description, it does not invent one and writes no requirement table.
- With an existing document, it writes the rewrite to a separate file unless you name the file to overwrite.

The reasons are on [the limits page](limits-and-safety.md).
