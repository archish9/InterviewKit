# Interview prep manifest

## Run header

| Field | Value |
| --- | --- |
| subject | Retrieval systems |
| role | ML engineer |
| seniority | senior |
| stack | Python, PostgreSQL |
| jd path | jd/ml-engineer.md |
| mode | build |
| output path | out/retrieval-guide.md |
| cv path | cv/resume.md |

## Sources

| URL | Status | Date | Batch |
| --- | --- | --- | --- |
| https://example.com/what-is-x | fetched | 2026-12-18 | 1 |
| https://example.com/x-internals | pending | 2026-12-18 | |
| https://example.com/gone | unreachable | 2026-12-18 | 1 |

## Questions

| Anchor | Question | Batch | Word count | Origin | Split from |
| --- | --- | --- | --- | --- | --- |
| topic-what-is-x | What is X? | 1 | 62 | seed | |
| topic-how-x-fails | How does a retry queue fail, and how do you tell? | 1 | 118 | gap-fill | |
| topic-how-x-fails-2 | Why does a retry queue stall under load? | 2 | 95 | gap-fill | topic-how-x-fails |

## Terms

| Term | Taught at | First used at |
| --- | --- | --- |
| X | topic-what-is-x | topic-what-is-x |
| failure mode | topic-how-x-fails | topic-how-x-fails-2 |

## Batches

| Number | Scope | Status | Date | Resume position |
| --- | --- | --- | --- | --- |
| 0 | plan | approved | 2026-12-18 | |
| 1 | Part B: Concepts, sources 1-2 | approved | 2026-12-18 | |
| 2 | Part B: Concepts, sources 3-4 | in progress | 2026-12-18 | after topic-how-x-fails-2, 7 of 12 entries |

## Open items

- Unverified: the p99 latency figure in topic-how-x-fails has no source yet.
- Awaiting user: confirm the 40% cost reduction on the resume before Part A uses it.
- Failed fetch: https://example.com/gone (unreachable).
- Skipped on purpose: a question on X licensing, out of scope for this role.
