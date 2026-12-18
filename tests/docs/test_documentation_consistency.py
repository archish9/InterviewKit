from docs_helpers import REPO, DOCS, SKILL_DIR, read, doc, PAGES, code_spans, install_paths, hosts, repo_links


def test_license_is_mit_naming_the_year_and_holder():
    t = read(REPO / "LICENSE")
    assert "MIT License" in t
    assert "Copyright (c) 2026 Archish Patel" in t
    assert "WITHOUT WARRANTY OF ANY KIND" in t


def test_every_expected_documentation_page_exists():
    missing = [p for p in PAGES if not (DOCS / p).is_file()]
    assert missing == []


def test_install_paths_extracts_paths_and_not_slash_commands():
    sample = "- Admin: `/etc/codex/skills`\n- The older `.agent/skills` spelling\n- run `/skills` or type `$interview-prep`\n"
    assert install_paths(sample) == {"/etc/codex/skills", ".agent/skills"}


def test_pages_matches_the_files_on_disk():
    on_disk = sorted(str(p.relative_to(DOCS)) for p in DOCS.rglob("*.md")) if DOCS.is_dir() else []
    assert sorted(PAGES) == on_disk


def test_hosts_strips_parentheticals_and_ignores_deeper_headings():
    sample = "# Install\n\n## Claude Code (verified 2026-12-18)\n\n### Not a host\n\n## Any other host\n"
    assert hosts(sample) == ["Claude Code", "Any other host"]


def test_repo_links_keeps_relative_targets_and_drops_urls_and_fragments():
    sample = (
        "[a](install.md) [b](../skills/x.md#topic-y) "
        "[c](https://example.com/x) [d](#local)\n"
    )
    assert repo_links(sample) == ["install.md", "../skills/x.md#topic-y"]
