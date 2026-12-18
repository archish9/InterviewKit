"""Shared helpers for the documentation consistency tests."""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DOCS = REPO / "documentation"
SKILL_DIR = REPO / "skills" / "interview-prep"

# Every expected file under documentation/, relative to DOCS. Later tasks append.
PAGES: tuple = ("the-seven-rules.md", "installation.md",
               "examples/kafka-consumer-groups.md", "examples/kafka-consumer-groups.manifest.md",
               "output-format.md", "batches-and-resuming.md", "manifest.md",
               "inputs-and-hosts.md", "limits-and-safety.md", "troubleshooting.md",
               "building-a-guide.md", "rewriting-a-document.md",
               "your-resume.md", "job-description.md", "prompts.md",
               "architecture.md", "conformance-checker.md",
               "design-decisions.md", "contributing.md",
               "getting-started.md", "README.md")

RECOMMENDED_CLAUDE_CODE_PATH = "~/.claude/skills/interview-prep/SKILL.md"


def read(path) -> str:
    return Path(path).read_text(encoding="utf-8")


def doc(name: str) -> str:
    return read(DOCS / name)


def code_spans(text: str) -> list:
    return re.findall(r"`([^`\n]+)`", text)


def install_paths(text: str) -> set:
    return {
        s for s in code_spans(text)
        if "skills" in s and (s.count("/") >= 2 or s.startswith("."))
    }


def hosts(text: str) -> list:
    out = []
    for line in text.splitlines():
        if line.startswith("## "):
            out.append(re.sub(r"\s*\([^)]*\)\s*$", "", line[3:]).strip())
    return out


def repo_links(text: str) -> list:
    targets = re.findall(r"\]\(([^)\s]+)\)", text)
    return [t for t in targets
            if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", t) and not t.startswith("#")]


def parse_frontmatter(markdown: str) -> dict:
    """Parse simple `key: value` YAML frontmatter delimited by `---` lines."""
    lines = markdown.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip().strip("\"'")
    return data
