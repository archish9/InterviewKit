"""Shared helpers for the documentation consistency tests."""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DOCS = REPO / "documentation"
SKILL_DIR = REPO / "skills" / "interviewkit"

# Every expected file under documentation/, relative to DOCS. Later tasks append.
PAGES: tuple = ("claude-code.md", "claude-web.md", "chatgpt-web.md", "codex.md", "antigravity.md",
               "sample-output/kafka-consumer-groups.md", "sample-output/kafka-consumer-groups.manifest.md",
               "troubleshooting.md", "prompts.md", "getting-started.md", "README.md",
               "technical-docs/README.md",
               "technical-docs/the-seven-rules.md", "technical-docs/output-format.md",
               "technical-docs/batches-and-resuming.md", "technical-docs/manifest.md",
               "technical-docs/inputs-and-hosts.md", "technical-docs/limits-and-safety.md",
               "technical-docs/building-a-guide.md", "technical-docs/rewriting-a-document.md",
               "technical-docs/your-resume.md", "technical-docs/job-description.md",
               "for-contributors/README.md",
               "for-contributors/architecture.md", "for-contributors/conformance-checker.md",
               "for-contributors/design-decisions.md", "for-contributors/contributing.md")

RECOMMENDED_CLAUDE_CODE_PATH = "~/.claude/skills/interviewkit/SKILL.md"

# One beginner page per host, keyed by the `## ` headings of references/install.md
# (as returned by hosts(), which strips the parenthesised date).
HOST_PAGES = {"Claude Code": "claude-code.md", "Claude.ai": "claude-web.md",
              "ChatGPT": "chatgpt-web.md", "Codex": "codex.md", "Antigravity": "antigravity.md"}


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
