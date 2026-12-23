"""Build the upload zips for InterviewKit (stdlib only, Python 3.9+).

Usage: python3 scripts/build_zips.py [--out DIR]   (default: dist/)
"""
from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

PLUGIN_ZIP = "interviewkit-claude-plugin.zip"
SKILL_ZIP = "interviewkit-skill.zip"
JUNK_NAMES = {".DS_Store"}
JUNK_DIRS = {"__pycache__"}

PLUGIN_README = """# InterviewKit

Upload this zip to Claude (Customize, then Plugins, then Add, then Upload plugin).
Then ask for interview prep, or type /interviewkit.
Full instructions: https://github.com/archish9/InterviewKit
"""

# Fixed timestamp so the same inputs always give the same zip bytes.
_STAMP = (2020, 1, 1, 0, 0, 0)


def _skill_files(repo: Path) -> list:
    root = repo / "skills" / "interviewkit"
    files = []
    for p in root.rglob("*"):
        rel = p.relative_to(root)
        if not p.is_file() or p.name in JUNK_NAMES or JUNK_DIRS & set(rel.parts):
            continue
        files.append((rel.as_posix(), p.read_bytes()))
    return sorted(files)


def _write(zip_path: Path, entries: list) -> Path:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in sorted(entries):
            info = zipfile.ZipInfo(name, _STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
    return zip_path


def build_claude_plugin_zip(repo: Path, out_dir: Path) -> Path:
    entries = [
        (".claude-plugin/plugin.json", (repo / ".claude-plugin" / "plugin.json").read_bytes()),
        ("LICENSE", (repo / "LICENSE").read_bytes()),
        ("README.md", PLUGIN_README.encode("utf-8")),
    ]
    entries += [("skills/interviewkit/" + n, d) for n, d in _skill_files(repo)]
    return _write(Path(out_dir) / PLUGIN_ZIP, entries)


def build_skill_zip(repo: Path, out_dir: Path) -> Path:
    entries = [("interviewkit/LICENSE", (repo / "LICENSE").read_bytes())]
    entries += [("interviewkit/" + n, d) for n, d in _skill_files(repo)]
    return _write(Path(out_dir) / SKILL_ZIP, entries)


def main() -> None:
    repo = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default=str(repo / "dist"), help="output directory")
    out = Path(parser.parse_args().out)
    print(build_claude_plugin_zip(repo, out))
    print(build_skill_zip(repo, out))


if __name__ == "__main__":
    main()
