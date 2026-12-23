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


# Every released plugin version, with a fingerprint of the skill it shipped.
# Claude Code and Codex keep installed plugins by version, so a skill change
# that keeps the old version never reaches people who already installed it.
RELEASES_FILE = REPO / "tests" / "plugin" / "skill_releases.json"
SKIP = {"__pycache__", ".DS_Store"}


def skill_fingerprint() -> str:
    """sha256 over every file in skills/interviewkit/: path, then bytes (LF line endings)."""
    import hashlib
    root = REPO / "skills" / "interviewkit"
    digest = hashlib.sha256()
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = path.relative_to(root)
        if SKIP & set(rel.parts):
            continue
        digest.update(rel.as_posix().encode("utf-8") + b"\0")
        digest.update(path.read_bytes().replace(b"\r\n", b"\n") + b"\0")
    return digest.hexdigest()


def test_skill_changes_come_with_a_new_plugin_version():
    version = load(".claude-plugin/plugin.json")["version"]
    releases = json.loads(RELEASES_FILE.read_text(encoding="utf-8"))
    current = skill_fingerprint()
    assert releases.get(version) == current, (
        f"skills/interviewkit/ does not match the fingerprint recorded for version {version}. "
        "If you changed the skill: raise `version` in both .claude-plugin/plugin.json and "
        ".codex-plugin/plugin.json, then add a new line to tests/plugin/skill_releases.json: "
        f'"<new version>": "{current}". Leave the older lines as they are.'
    )


def test_every_release_has_its_own_fingerprint():
    releases = json.loads(RELEASES_FILE.read_text(encoding="utf-8"))
    assert len(set(releases.values())) == len(releases), "two versions record the same skill"
