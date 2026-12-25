from __future__ import annotations

import re
import sys
from pathlib import Path

from template_support import ROOT

LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def markdown_files() -> list[Path]:
    files: list[Path] = []
    for path in sorted(ROOT.rglob("*.md")):
        relative = path.relative_to(ROOT)
        if any(part in {".git", ".repoctl-state", ".pytest_cache", "__pycache__", ".ci", "repos"} for part in relative.parts):
            continue
        files.append(path)
    for path in sorted((ROOT / ".cursor").rglob("*.mdc")) if (ROOT / ".cursor").exists() else []:
        files.append(path)
    return files


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`]*`", "", text)


def main() -> int:
    checked = 0
    broken: list[str] = []
    for path in markdown_files():
        text = strip_code(path.read_text(encoding="utf-8"))
        for match in LINK.finditer(text):
            target = match.group(1).split("#", 1)[0]
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            checked += 1
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                broken.append(f"{path.relative_to(ROOT)}: {target}")
    print(f"Checked {checked} relative links; {len(broken)} broken.")
    for item in broken:
        print(f"BROKEN {item}")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
