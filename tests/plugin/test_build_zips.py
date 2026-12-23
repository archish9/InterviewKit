import importlib.util
import subprocess
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "scripts" / "build_zips.py"
SKILL = REPO / "skills" / "interviewkit"


def load():
    spec = importlib.util.spec_from_file_location("build_zips", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def names(path):
    with zipfile.ZipFile(path) as z:
        return z.namelist()


def test_claude_plugin_zip_has_manifest_at_root(tmp_path):
    got = names(load().build_claude_plugin_zip(REPO, tmp_path))
    assert ".claude-plugin/plugin.json" in got
    assert "skills/interviewkit/SKILL.md" in got
    for ref in SKILL.glob("references/*.md"):
        assert "skills/interviewkit/references/" + ref.name in got
    assert "LICENSE" in got and "README.md" in got
    for bad in ("tests/", "documentation/", "docs/", "bin/", ".git"):
        assert not [n for n in got if n.startswith(bad)]
    assert got == sorted(got)
    assert not [n for n in got if ".DS_Store" in n or "__pycache__" in n]


def test_skill_zip_holds_one_top_level_folder(tmp_path):
    got = names(load().build_skill_zip(REPO, tmp_path))
    assert all(n.startswith("interviewkit/") for n in got)
    assert "interviewkit/SKILL.md" in got and "interviewkit/LICENSE" in got
    for ref in SKILL.glob("references/*.md"):
        assert "interviewkit/references/" + ref.name in got


def test_zips_carry_the_current_skill_bytes(tmp_path):
    mod = load()
    want = (SKILL / "SKILL.md").read_bytes()
    with zipfile.ZipFile(mod.build_claude_plugin_zip(REPO, tmp_path)) as z:
        assert z.read("skills/interviewkit/SKILL.md") == want
    with zipfile.ZipFile(mod.build_skill_zip(REPO, tmp_path)) as z:
        assert z.read("interviewkit/SKILL.md") == want


def test_cli_writes_both_zips(tmp_path):
    r = subprocess.run([sys.executable, str(SCRIPT), "--out", str(tmp_path)])
    assert r.returncode == 0
    assert (tmp_path / "interviewkit-claude-plugin.zip").is_file()
    assert (tmp_path / "interviewkit-skill.zip").is_file()
