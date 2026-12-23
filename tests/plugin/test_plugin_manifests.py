import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


def load(rel):
    return json.loads((REPO / rel).read_text(encoding="utf-8"))


def test_claude_plugin_manifest_names_interviewkit():
    m = load(".claude-plugin/plugin.json")
    assert m["name"] == "interviewkit"
    assert m["license"] == "MIT" and m["description"]


def test_claude_marketplace_lists_the_repo_root_plugin():
    m = load(".claude-plugin/marketplace.json")
    assert m["name"] == "interviewkit"
    assert [p["name"] for p in m["plugins"]] == ["interviewkit"]
    assert m["plugins"][0]["source"] in ("./", ".")


def test_codex_plugin_manifest_points_at_the_skills_folder():
    m = load(".codex-plugin/plugin.json")
    assert m["name"] == "interviewkit" and m["skills"] == "./skills/"


def test_codex_marketplace_lists_the_repo_root_plugin():
    m = load(".agents/plugins/marketplace.json")
    assert m["name"] == "interviewkit"
    assert m["plugins"][0]["name"] == "interviewkit"
    assert m["plugins"][0]["source"] == {"source": "url", "url": "./"}


def test_versions_agree():
    assert (
        load(".claude-plugin/plugin.json")["version"]
        == load(".codex-plugin/plugin.json")["version"]
    )


def test_no_bin_folder_at_the_plugin_root():
    assert not (REPO / "bin").exists()


def test_exactly_one_skill_folder():
    assert sorted(p.name for p in (REPO / "skills").iterdir() if p.is_dir()) == [
        "interviewkit"
    ]
