from __future__ import annotations

import re
import sys
from pathlib import Path

from template_support import ROOT

TASK_ID = re.compile(r"\bT-(?:\d{14}Z(?:-[A-Za-z0-9]+)?|[A-Za-z][A-Za-z0-9-]*)\b")
TASK_LINK = re.compile(r"\]\([^)]*tasks/[^)]*\)")
H2 = re.compile(r"^##\s+(.+?)\s*$")


def authority_files() -> list[Path]:
    files = [ROOT / "docs" / "PRD.md"]
    for folder in ("specs", "architecture", "adr"):
        base = ROOT / "docs" / folder
        if base.exists():
            files.extend(sorted(base.rglob("*.md")))
    return [path for path in files if path.exists()]


def main() -> int:
    violations: list[str] = []
    for path in authority_files():
        in_provenance = False
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            heading = H2.match(line)
            if heading:
                in_provenance = heading.group(1).strip().casefold() == "provenance"
                continue
            if in_provenance or line.lstrip().startswith("```"):
                continue
            if TASK_LINK.search(line) or TASK_ID.search(line):
                violations.append(f"{path.relative_to(ROOT)}:{number}: {line.strip()}")
    print(f"Checked {len(authority_files())} authority documents; {len(violations)} Task reference(s) in normative text.")
    for item in violations:
        print(f"VIOLATION {item}")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
