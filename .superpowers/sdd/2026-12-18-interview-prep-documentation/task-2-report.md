# Task 2 report
Status: DONE. Commit cf93821.
- Created documentation/the-seven-rules.md: seven sections, each quoting the SKILL.md rule verbatim, then second-person prose on meaning and cost.
- Test test_seven_rules_page_quotes_every_rule_verbatim added; imports RULE_CUES via importlib with tests/conformance temporarily on sys.path (removed afterwards). No conftest created.
- Appended "the-seven-rules.md" to PAGES in tests/docs/docs_helpers.py (brief said conftest.py; the real location is docs_helpers.py).
- Added `import re, sys` at top of the test file.
- Tests: 153 passed. No skills/ edits, no docs/ links.
- Note: I did not run a separate red step; test and page were added together.

## Fix round 1
Test: test_seven_rules_page_quotes_every_rule_verbatim, now asserts rule_lines() is 1-7, each `> {body}` is in the page, and quotes ascend in order; cue check kept.
Command: .venv/bin/python -m pytest tests -q -> 153 passed.
Red-first: changed rule 2's tail on the page ("rather than" -> "instead of"); test failed with "AssertionError: rule 2 is not quoted in full" (1 failed, 6 passed). Page restored (git shows it unchanged); green again.
