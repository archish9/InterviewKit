import re
import hashlib
import subprocess
import sys

import pytest

from docs_helpers import REPO, DOCS, SKILL_DIR, read, doc, PAGES, install_paths, hosts, repo_links, RECOMMENDED_CLAUDE_CODE_PATH, parse_frontmatter


def test_license_is_mit_naming_the_year_and_holder():
    t = read(REPO / "LICENSE")
    assert "MIT License" in t
    assert "Copyright (c) 2026 Archish Patel" in t
    assert "WITHOUT WARRANTY OF ANY KIND" in t


def test_every_expected_documentation_page_exists():
    missing = [p for p in PAGES if not (DOCS / p).is_file()]
    assert missing == []


def test_install_paths_extracts_paths_and_not_slash_commands():
    sample = "- Admin: `/etc/codex/skills`\n- The older `.agent/skills` spelling\n- run `/skills` or type `$interviewkit`\n"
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


def _conformance_module():
    import importlib.util
    conformance = REPO / "tests" / "conformance"
    sys.path.insert(0, str(conformance))
    try:
        path = conformance / "test_skill_md.py"
        spec = importlib.util.spec_from_file_location("conformance_test_skill_md", path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
    finally:
        sys.path.remove(str(conformance))
    return module


def test_seven_rules_page_quotes_every_rule_verbatim():
    module = _conformance_module()
    page = doc("technical-docs/the-seven-rules.md")
    rules = module.rule_lines()
    assert sorted(rules) == [1, 2, 3, 4, 5, 6, 7]
    positions = []
    for n in range(1, 8):
        quote = f"> {rules[n]}"
        assert quote in page, f"rule {n} is not quoted in full"
        positions.append(page.index(quote))
    assert positions == sorted(positions), "rules are not quoted in ascending order"
    t = page.lower()
    missing = [c for c in module.RULE_CUES if not re.search(c, t, re.S)]
    assert missing == []


def _install_md():
    return read(SKILL_DIR / "references" / "install.md")


def test_install_paths_agree_in_both_directions():
    runtime = install_paths(_install_md())
    human = install_paths(doc("installation.md"))
    assert runtime - human == set()
    assert human - runtime == set()


def test_the_same_hosts_are_named_in_both():
    assert set(hosts(_install_md())) == set(hosts(doc("installation.md")))


def test_installation_page_carries_the_verification_caveats():
    t = doc("installation.md").lower()
    assert "not tested in a live claude.ai session" in t
    assert "differs by product" in t


def test_installation_page_says_the_unit_is_the_whole_folder():
    t = doc("installation.md").lower().replace("`", "")
    assert "the whole" in t and "folder" in t
    assert "never skill.md alone" in t


def test_installation_page_links_the_licence_and_recommends_a_claude_code_path():
    from docs_helpers import RECOMMENDED_CLAUDE_CODE_PATH
    page = doc("installation.md")
    assert RECOMMENDED_CLAUDE_CODE_PATH in page
    assert "../LICENSE" in repo_links(page)


def test_the_shipped_example_passes_the_conformance_checker():
    checker = REPO / "tests" / "conformance" / "check_doc.py"
    guide = DOCS / "sample-output" / "kafka-consumer-groups.md"
    manifest = DOCS / "sample-output" / "kafka-consumer-groups.manifest.md"
    r = subprocess.run([sys.executable, str(checker), str(guide), "--manifest", str(manifest)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "0 violations" in r.stdout


def test_the_manifest_repairs_are_applied():
    t = read(DOCS / "sample-output" / "kafka-consumer-groups.manifest.md")
    assert "| cv path | |" in t
    assert "| output path | kafka-consumer-groups.md |" in t
    assert "resume path" not in t
    assert "/tmp/" not in t


def test_the_provenance_header_names_all_three_repairs():
    t = read(DOCS / "sample-output" / "kafka-consumer-groups.md")
    assert "resume path" in t and "cv path" in t and "output path" in t
    assert "2026-12-18" in t
    assert "batch 1" in t.lower()
    for number in ("45000", "500", "2147483647"):
        assert number in t
    assert "docs/" not in t.split("# Kafka consumer groups")[0]


def test_the_provenance_header_sits_above_an_unedited_guide_body():
    src = REPO / "docs" / "superpowers" / "notes" / "acceptance-output" / "kafka-consumer-groups.md"
    shipped = read(DOCS / "sample-output" / "kafka-consumer-groups.md")
    if not src.exists():
        pytest.skip("preserved original is gitignored; body is pinned by hash instead")
    assert shipped.endswith(read(src))


# The acceptance run's output, from the title to the end of the file. This must
# only change when the example is deliberately replaced by a new run.
EXAMPLE_BODY_LENGTH = 28840
EXAMPLE_BODY_SHA256 = "3bbc9182c3971eefef995650b0b1ea7b7edddfa66751a7fbeb1f860a816ebc0a"


def test_the_example_body_is_pinned_by_hash():
    raw = (DOCS / "sample-output" / "kafka-consumer-groups.md").read_bytes()
    body = raw[raw.index(b"# Kafka consumer groups"):]
    assert len(body) == EXAMPLE_BODY_LENGTH
    assert hashlib.sha256(body).hexdigest() == EXAMPLE_BODY_SHA256


def test_the_pinned_numbers_are_on_their_owning_pages():
    assert "4 sources" in doc("technical-docs/batches-and-resuming.md")
    assert "12 new entries" in doc("technical-docs/batches-and-resuming.md")
    assert "600 words" in doc("technical-docs/output-format.md")
    assert "150 words" in doc("technical-docs/output-format.md")


def test_no_other_documentation_page_restates_a_pinned_number():
    owners = {"4 sources": "technical-docs/batches-and-resuming.md", "12 new entries": "technical-docs/batches-and-resuming.md",
              "600 words": "technical-docs/output-format.md", "150 words": "technical-docs/output-format.md"}
    for needle, owner in owners.items():
        elsewhere = [p for p in PAGES if p.endswith(".md") and p != owner
                     and needle in (DOCS / p).read_text(encoding="utf-8")]
        assert elsewhere == [], (needle, elsewhere)


def test_the_new_pages_are_listed_and_link_only_to_real_places():
    for name in ("technical-docs/output-format.md", "technical-docs/batches-and-resuming.md", "technical-docs/manifest.md"):
        assert name in PAGES
        page = doc(name)
        assert "AI_Interview_Master_Guide_ready" not in page and "Python Interview" not in page
        for target in repo_links(page):
            assert not target.startswith("docs/") and "/docs/" not in target, (name, target)
            assert (DOCS / name).parent.joinpath(target.split("#")[0]).resolve().exists(), (name, target)


def test_output_format_links_the_shipped_example():
    assert "../sample-output/kafka-consumer-groups.md" in repo_links(doc("technical-docs/output-format.md"))


def test_inputs_page_names_no_host():
    t = doc("technical-docs/inputs-and-hosts.md")
    for host in ["Claude Code", "Claude.ai", "Codex", "Antigravity"]:
        assert host not in t, host


def test_limits_page_lists_every_refusal():
    t = doc("technical-docs/limits-and-safety.md").lower()
    for cue in ["every source failed", "never overwrite", "no part a", "unrated",
                "open item", "role, seniority and stack"]:
        assert cue in t, cue


def test_troubleshooting_covers_every_symptom():
    t = doc("troubleshooting.md").lower()
    for cue in ["does not trigger", "cannot fetch", "cannot write files", "reference files",
                "403", "produced nothing", "lost the run", "before teaching it", "never asked"]:
        assert cue in t, cue


def test_task6_pages_link_only_to_real_places_and_hide_private_files():
    for name in ("technical-docs/inputs-and-hosts.md", "technical-docs/limits-and-safety.md", "troubleshooting.md"):
        assert name in PAGES
        page = doc(name)
        assert "AI_Interview_Master_Guide_ready" not in page and "Python Interview" not in page
        for target in repo_links(page):
            assert not target.startswith("docs/") and "/docs/" not in target, (name, target)
            assert (DOCS / name).parent.joinpath(target.split("#")[0]).resolve().exists(), (name, target)


def test_rewrite_page_leads_with_the_safety_rule():
    t = doc("technical-docs/rewriting-a-document.md")
    head = t[:1200].lower()
    assert "not touched" in head or "never overwrite" in head
    assert "name the file" in t.lower()
    assert "copy" in head


def test_task7_pages_are_listed_link_only_to_real_places_and_hide_private_files():
    for name in ("technical-docs/building-a-guide.md", "technical-docs/rewriting-a-document.md"):
        assert name in PAGES
        page = doc(name)
        assert "AI_Interview_Master_Guide_ready" not in page and "Python Interview" not in page
        for target in repo_links(page):
            assert not target.startswith("docs/") and "/docs/" not in target, (name, target)
            assert (DOCS / name).parent.joinpath(target.split("#")[0]).resolve().exists(), (name, target)


def test_building_page_covers_its_topics_and_links_the_batch_owner():
    t = doc("technical-docs/building-a-guide.md")
    low = t.lower()
    assert "batches-and-resuming.md" in repo_links(t)
    for cue in ["batch 0", "approval", "failed", "mid-batch", "closing", "load-bearing"]:
        assert cue in low, cue


def test_rewrite_page_covers_its_topics():
    low = doc("technical-docs/rewriting-a-document.md").lower()
    for cue in ["*add:", "say this", "splitting", "before source", "open items", "left alone"]:
        assert cue in low, cue


def test_resume_page_covers_all_six_red_flag_classes():
    t = doc("technical-docs/your-resume.md").lower()
    for cue in ["gap", "title mismatch", "tenure", "career switch",
                "no stated measurement", "future"]:
        assert cue in t, cue


def test_personal_pages_use_only_schematic_illustrations():
    for name in ["technical-docs/your-resume.md", "technical-docs/job-description.md"]:
        t = doc(name)
        assert "*add:" in t
        assert "Company X" in t or "Role Y" in t


def test_personal_pages_are_listed_link_cleanly_and_hide_private_files():
    for name in ("technical-docs/your-resume.md", "technical-docs/job-description.md"):
        assert name in PAGES
        page = doc(name)
        assert "AI_Interview_Master_Guide_ready" not in page and "Python Interview" not in page
        for target in repo_links(page):
            assert not target.startswith("docs/") and "/docs/" not in target, (name, target)
            assert (DOCS / name).parent.joinpath(target.split("#")[0]).resolve().exists(), (name, target)
        for owned in ("600 words", "150 words", "4 sources", "12 new entries"):
            assert owned not in page, (name, owned)


def test_resume_page_states_the_no_resume_rule():
    low = doc("technical-docs/your-resume.md").lower()
    assert "no part a" in low
    assert "invent" in low


def test_job_description_page_covers_ratings_and_unrated_case():
    low = doc("technical-docs/job-description.md").lower()
    for cue in ["strong", "partial", "weak", "gap", "bridge line", "unrated",
                "awaiting", "no resume"]:
        assert cue in low, cue


SITUATIONS = ["urls only", "urls plus role", "a subject with no sources",
              "rewrite to a new file", "rewrite in place", "rewrite plus new sources",
              "resume only", "resume plus a job description",
              "a job description with no resume", "resuming a run"]


def test_prompts_page_covers_every_situation():
    t = doc("prompts.md").lower()
    missing = [s for s in SITUATIONS if s not in t]
    assert missing == []


def test_prompts_page_headings_carry_the_situations():
    headings = " ".join(l.lower() for l in doc("prompts.md").splitlines() if l.startswith("## "))
    assert [s for s in SITUATIONS if s not in headings] == []


def test_prompts_page_is_listed_links_cleanly_and_owns_no_shared_numbers():
    assert "prompts.md" in PAGES
    page = doc("prompts.md")
    assert "AI_Interview_Master_Guide_ready" not in page and "Python Interview" not in page
    for target in repo_links(page):
        assert not target.startswith("docs/") and "/docs/" not in target, target
        assert DOCS.joinpath(target.split("#")[0]).resolve().exists(), target
    for owned in ("600 words", "150 words", "4 sources", "12 new entries"):
        assert owned not in page, owned


def test_checker_page_says_first_that_it_is_not_part_of_the_skill():
    t = doc("for-contributors/conformance-checker.md")
    head = t[:600].lower()
    assert "not part of the skill" in head
    assert "never required" in head or "not required" in head


def test_architecture_page_names_every_reference_file():
    t = doc("for-contributors/architecture.md")
    for name in ["answer-template", "research-policy", "gap-fill", "rewrite-mode",
                 "part-a-resume", "jd-mapping", "manifest-format", "install"]:
        assert f"references/{name}.md" in t, name


def test_checker_page_names_the_real_flags_and_command():
    t = doc("for-contributors/conformance-checker.md")
    for flag in ("--manifest", "--original", "--part-a"):
        assert flag in t, flag
    assert ".venv/bin/python -m pytest tests -q" in t
    low = t.lower()
    assert "violation" in low and "warning" in low and "exit" in low
    assert "terms table" in low


def test_architecture_and_checker_pages_are_listed_link_cleanly_and_own_no_shared_numbers():
    for name in ("for-contributors/architecture.md", "for-contributors/conformance-checker.md"):
        assert name in PAGES, name
        page = doc(name)
        assert "AI_Interview_Master_Guide_ready" not in page and "Python Interview" not in page
        for target in repo_links(page):
            assert not target.startswith("docs/") and "/docs/" not in target, target
            assert (DOCS / name).parent.joinpath(target.split("#")[0]).resolve().exists(), target
        for owned in ("600 words", "150 words", "4 sources", "12 new entries"):
            assert owned not in page, (name, owned)


def test_docs_tests_have_no_conftest_shadowing_the_conformance_one():
    assert not (REPO / "tests" / "docs" / "conftest.py").exists()


def test_nothing_links_into_the_gitignored_docs_folder():
    # a docs/ link resolves on this machine and 404s on GitHub, so existence checks miss it
    targets = [(REPO, "README.md")] + [(DOCS, p) for p in PAGES if p.endswith(".md")]
    for base, name in targets:
        path = base / name
        if path.is_file():
            assert "docs/superpowers" not in path.read_text(encoding="utf-8"), name


def test_no_documentation_page_names_the_private_guides():
    private = ["AI_Interview_Master_Guide_ready", "Python Interview.md"]
    for p in PAGES:
        if p.endswith(".md"):
            t = (DOCS / p).read_text(encoding="utf-8")
            for name in private:
                assert name not in t, (p, name)


def test_contributing_page_explains_the_drift_test_and_local_only_enforcement():
    t = doc("for-contributors/contributing.md").lower()
    assert "test_documentation_consistency" in t
    assert "no continuous integration" in t or "runs locally" in t


def test_task11_pages_are_listed_link_cleanly_and_own_no_shared_numbers():
    for name in ("for-contributors/design-decisions.md", "for-contributors/contributing.md"):
        assert name in PAGES, name
        page = doc(name)
        for target in repo_links(page):
            assert not target.startswith("docs/") and "/docs/" not in target, (name, target)
            assert (DOCS / name).parent.joinpath(target.split("#")[0]).resolve().exists(), (name, target)
        for owned in ("600 words", "150 words", "4 sources", "12 new entries"):
            assert owned not in page, (name, owned)


def test_design_decisions_page_points_at_no_path_under_the_private_docs_folder():
    t = doc("for-contributors/design-decisions.md")
    assert "docs/" not in t.replace("documentation/", "").replace("technical-docs/", "")
    low = t.lower()
    for cue in ["seven rules", "staged batches", "fails closed", "router", "no checker",
                "three heading forms", "214"]:
        assert cue in low, cue


def test_design_decisions_page_links_the_owners_instead_of_restating_them():
    links = repo_links(doc("for-contributors/design-decisions.md"))
    for target in ("architecture.md", "conformance-checker.md"):
        assert target in links, target


def _conformance_ban_list():
    import ast
    conformance = REPO / "tests" / "conformance"
    sys.path.insert(0, str(conformance))
    try:
        tree = ast.parse((conformance / "test_skill_md.py").read_text())
    finally:
        sys.path.remove(str(conformance))
    for fn in ast.walk(tree):
        if isinstance(fn, ast.FunctionDef) and fn.name == "test_skill_md_names_no_host_specific_tools":
            for node in ast.walk(fn):
                if isinstance(node, ast.For) and isinstance(node.iter, ast.List):
                    return [ast.literal_eval(e) for e in node.iter.elts]
    return []


def test_contributing_page_lists_the_real_host_tool_ban_list():
    t = doc("for-contributors/contributing.md")
    assert ".venv/bin/python -m pytest tests -q" in t
    assert "test_skill_md_names_no_host_specific_tools" in t
    banned_list = _conformance_ban_list()
    assert banned_list, "could not read the conformance ban list"
    missing = [b for b in banned_list if b not in t]
    assert missing == [], missing


def test_contributing_page_explains_adding_a_host_and_the_conftest_trap():
    t = doc("for-contributors/contributing.md")
    assert "references/install.md" in t and "installation.md" in t
    low = t.lower()
    assert "both directions" in low
    assert "conftest.py" in t


def test_getting_started_declares_itself_an_illustration_up_front():
    t = doc("getting-started.md")
    head = t[:900].lower()
    assert "illustration" in head or "illustrative" in head
    assert "not a transcript" in head
    assert "sample-output/kafka-consumer-groups.md" in t


def test_getting_started_opening_paragraph_says_what_is_real_and_what_is_composed():
    t = doc("getting-started.md")
    first = next(p for p in t.split("\n\n")[1:] if p.strip() and not p.startswith("#")).lower()
    assert "sample-output/kafka-consumer-groups.md" in first
    assert "real run" in first
    assert "batch 1 of a planned 2" in first
    assert "composed" in first


def test_getting_started_is_listed_links_cleanly_and_owns_no_shared_numbers():
    assert "getting-started.md" in PAGES
    page = doc("getting-started.md")
    for target in repo_links(page):
        assert not target.startswith("docs/") and "/docs/" not in target, target
        assert DOCS.joinpath(target.split("#")[0]).resolve().exists(), target
    for owned in ("600 words", "150 words", "4 sources", "12 new entries"):
        assert owned not in page, owned


def test_readme_links_every_documentation_page():
    links = set(repo_links(read(REPO / "README.md")))
    missing = [p for p in PAGES if p.endswith(".md") and f"documentation/{p}" not in links]
    assert missing == []


def test_every_repository_link_resolves():
    broken = []
    files = [REPO / "README.md"] + [DOCS / p for p in PAGES if p.endswith(".md")]
    for path in files:
        for target in repo_links(read(path)):
            resolved = path.parent / target.split("#", 1)[0]
            if not resolved.exists():
                broken.append((str(path.relative_to(REPO)), target))
    assert broken == []


def test_readme_quick_start_prompt_is_one_the_skill_description_triggers_on():
    readme = read(REPO / "README.md")
    description = parse_frontmatter(read(SKILL_DIR / "SKILL.md"))["description"]
    blocks = [b.strip() for b in re.findall(r"```text\n(.*?)```", readme, re.S)]
    assert any(len(b) >= 20 and b in description for b in blocks), blocks


def test_readme_claude_code_path_matches_the_installation_page():
    assert RECOMMENDED_CLAUDE_CODE_PATH in read(REPO / "README.md")
    assert RECOMMENDED_CLAUDE_CODE_PATH in doc("installation.md")


def test_readme_states_seven_distinct_rules():
    # scope to the rules section, so an earlier numbered list cannot stand in for it
    body = read(REPO / "README.md")
    sections = re.split(r"^## ", body, flags=re.M)
    rules_section = [s for s in sections if re.match(r".*rules", s.splitlines()[0], re.I)]
    assert len(rules_section) == 1, "exactly one heading names the rules"
    rules = [l for l in rules_section[0].splitlines() if re.match(r"\s*\d+\.\s", l)]
    assert len(rules) == 7 and len(set(rules)) == 7
    anchors = {
        1: ["teaches first"],
        2: ["short", "split"],
        3: ["batches"],
        4: ["before"],
        5: ["explicitly", "overwrit", "exact"],
        6: ["unverified", "sourc"],
        7: ["add:", "metric"],
    }
    assert len(rules) == len(anchors)
    lost = [(n, k) for n, line in enumerate(rules, 1) for k in anchors[n] if k not in line.lower()]
    assert lost == [], f"rule lost its anchor (rule number, missing word): {lost}"


def test_documentation_index_lists_every_page_and_both_reading_orders():
    text = read(DOCS / "README.md")
    links = set(repo_links(text))
    missing = [p for p in PAGES if p != "README.md" and p not in links]
    assert missing == []
    assert re.search(r"^##.*first[- ]time", text, re.I | re.M)
    assert re.search(r"^##.*contributor", text, re.I | re.M)


def test_index_pages_own_no_shared_numbers_and_name_no_private_files():
    for text in (read(REPO / "README.md"), read(DOCS / "README.md")):
        for owned in ("600 words", "150 words", "4 sources", "12 new entries"):
            assert owned not in text
        assert "AI_Interview_Master_Guide_ready" not in text
        assert "Python Interview.md" not in text
        assert not re.search(r"\]\((\.\./)*docs/", text)
