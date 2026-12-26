from __future__ import annotations

import json
import re
import sys
from pathlib import Path, PurePosixPath

from template_support import ROOT

CONFIG_PATH = "docs/repoctl.json"
DEFAULT_AUTHORITY_PATHS = ("docs/PRD.md", "docs/specs", "docs/architecture", "docs/adr")
TASK_ID = re.compile(r"(?<![\w/])T-(?:\d{14}Z(?:-[A-Za-z0-9]+)?|[A-Za-z][A-Za-z0-9-]*)\b")
TASK_LINK = re.compile(r"\]\([^)]*tasks/[^)]*\)")
H2 = re.compile(r"^##\s+(.+?)\s*$")


def load_settings(root: Path = ROOT) -> dict:
    path = root / CONFIG_PATH
    try:
        source = path.read_bytes().decode("utf-8")
    except FileNotFoundError:
        return {}
    except (OSError, UnicodeError) as error:
        raise ValueError(f"invalid {CONFIG_PATH}: {error}") from error
    try:
        data = json.loads(source)
    except json.JSONDecodeError as error:
        raise ValueError(f"invalid {CONFIG_PATH}: {error.msg}") from error
    if not isinstance(data, dict):
        raise ValueError(f"{CONFIG_PATH} must contain a JSON object")
    return data


def resolve_authority_files(root: Path, settings: dict) -> tuple[list[Path], list[str]]:
    issues: list[str] = []
    fallback = "authority_paths" not in settings
    if fallback:
        values: list[object] = list(DEFAULT_AUTHORITY_PATHS)
    else:
        raw = settings["authority_paths"]
        if not isinstance(raw, list):
            issues.append(f"{CONFIG_PATH} authority_paths must be an array")
            values = []
        else:
            values = raw
    root_resolved = root.resolve()
    files: list[Path] = []
    seen: set[Path] = set()

    def add(path: Path) -> None:
        if path.is_symlink() or not path.is_file():
            return
        resolved = path.resolve()
        try:
            resolved.relative_to(root_resolved)
        except ValueError:
            return
        if resolved in seen:
            return
        seen.add(resolved)
        files.append(resolved)

    for index, raw in enumerate(values):
        if not isinstance(raw, str) or not raw.strip():
            issues.append(f"authority_paths[{index}] must be a non-empty workspace-relative path")
            continue
        value = raw.strip()
        if PurePosixPath(value).is_absolute() or Path(value).is_absolute():
            issues.append(f"authority_paths[{index}] must be workspace-relative: {value}")
            continue
        candidate = root / value
        try:
            resolved = candidate.resolve()
            resolved.relative_to(root_resolved)
        except (OSError, ValueError):
            issues.append(f"authority_paths[{index}] escapes the workspace: {value}")
            continue
        if not candidate.exists():
            if not fallback:
                issues.append(f"authority_paths[{index}] does not exist: {value}")
            continue
        if candidate.is_dir():
            for path in sorted(candidate.rglob("*.md")):
                add(path)
        elif candidate.is_file():
            add(candidate)
        else:
            issues.append(f"authority_paths[{index}] is not a file or directory: {value}")
    return files, issues


def authority_files(root: Path = ROOT) -> list[Path]:
    files, _issues = resolve_authority_files(root, load_settings(root))
    return files


def run(root: Path = ROOT) -> int:
    try:
        settings = load_settings(root)
    except ValueError as error:
        print(f"Checked 0 authority documents; 0 Task reference(s) in normative text.")
        print(f"VIOLATION authority_config_invalid: {error}")
        return 1
    files, config_issues = resolve_authority_files(root, settings)
    violations: list[str] = [f"authority_config_invalid: {issue}" for issue in config_issues]
    task_references = 0
    root_resolved = root.resolve()
    for path in files:
        relative = path.relative_to(root_resolved).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            violations.append(f"{relative}: unreadable: {error}")
            continue
        in_provenance = False
        in_fence = False
        for number, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            heading = H2.match(line)
            if heading and not in_fence:
                in_provenance = heading.group(1).strip().casefold() == "provenance"
                continue
            if in_provenance or in_fence:
                continue
            if TASK_LINK.search(line) or TASK_ID.search(line):
                task_references += 1
                violations.append(f"{relative}:{number}: {line.strip()}")
    print(f"Checked {len(files)} authority documents; {task_references} Task reference(s) in normative text.")
    for item in violations:
        print(f"VIOLATION {item}")
    return 1 if violations else 0


def main() -> int:
    return run(ROOT)


if __name__ == "__main__":
    sys.exit(main())
