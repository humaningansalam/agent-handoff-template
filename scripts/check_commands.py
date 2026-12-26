from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from template_support import (
    ROOT,
    copy_template,
    create_product_repo,
    link_repoctl,
    resolve_repoctl,
    run_repoctl_json,
)

BLOCK = re.compile(r"```(?:sh|bash)\n(.*?)```", re.S)


def markdown_files() -> list[Path]:
    files = sorted(path for path in ROOT.glob("*.md") if path.name != "CONTRIBUTING.md")
    files.extend(sorted((ROOT / "docs").rglob("*.md")))
    return [path for path in files if path.exists()]


def task_fixture(workspace: Path, task_id: str) -> None:
    path = workspace / "docs" / "tasks" / f"{task_id.casefold()}.md"
    path.write_text(
        "---\n"
        f"id: {task_id}\n"
        "title: \"Smoke task\"\n"
        "status: doing\n"
        "---\n\n"
        "## Handoff\n\n"
        "Continue the smoke task.\n",
        encoding="utf-8",
    )


def substitute(line: str, *, source: str, task_id: str, knowledge_id: str) -> str:
    if "knowledge " in line and "<ID>" in line:
        line = line.replace("<ID>", knowledge_id)
    elif "--repo-id" in line or "--repo-id=" in line:
        line = line.replace("<ID>", "main")
    else:
        line = line.replace("<ID>", task_id)
    line = line.replace("<PATH>", "src/main.py")
    line = line.replace("<NAME>", "main")
    line = line.replace("<text>", "retry")
    line = line.replace("<terms>", "retry")
    line = line.replace('"..."', '"Smoke next step."')
    return line


def main() -> int:
    repoctl = resolve_repoctl()
    executed = 0
    files_run = 0
    for path in markdown_files():
        blocks = BLOCK.findall(path.read_text(encoding="utf-8"))
        if not blocks:
            continue
        relative = path.relative_to(ROOT).as_posix()
        task_id = "T-agent-demo" if relative == "AGENTS.md" else "T-repo-map"
        with tempfile.TemporaryDirectory(prefix="agent-handoff-commands-") as temporary:
            base = Path(temporary)
            workspace = base / "workspace"
            copy_template(workspace)
            link_repoctl(base, repoctl)
            (base / "agent-handoff-template").symlink_to(ROOT, target_is_directory=True)
            create_product_repo(workspace)
            run_repoctl_json(workspace, repoctl, "repo", "adopt", "repos/main", "--id", "main")
            if relative == "AGENTS.md":
                task_fixture(workspace, "T-agent-demo")
            else:
                task_fixture(workspace, "T-repo-map")
            saved = run_repoctl_json(
                workspace, repoctl, "knowledge", "add",
                "--repo-id", "main",
                "--claim", "Smoke seeded knowledge.",
                "--source", "repos/main/src/main.py",
            )
            knowledge_id = saved["data"]["record"]["id"]

            lines: list[str] = []
            for block in blocks:
                for line in block.splitlines():
                    if "uv sync" in line:
                        continue
                    line = substitute(
                        line, source=relative, task_id=task_id, knowledge_id=knowledge_id
                    )
                    if line.startswith("../../../repoctl/scripts/repoctl"):
                        line = f"(cd repos/main && {line})"
                    lines.append(line)
            script = "set -euo pipefail\n" + "\n".join(lines) + "\n"
            environment = {
                **os.environ,
                "claim": "Smoke reusable conclusion.",
                "evidence": "repos/main/src/main.py",
                "GIT_AUTHOR_NAME": "Template Check",
                "GIT_AUTHOR_EMAIL": "template-check@example.test",
                "GIT_COMMITTER_NAME": "Template Check",
                "GIT_COMMITTER_EMAIL": "template-check@example.test",
            }
            result = subprocess.run(
                ["bash", "-c", script],
                cwd=workspace,
                env=environment,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
            )
            if result.returncode != 0:
                print(f"FAILED {relative}\n--- script ---\n{script}\n--- stdout ---\n{result.stdout}\n--- stderr ---\n{result.stderr}")
                return 1
            files_run += 1
            executed += sum(1 for line in lines if line.strip() and not line.lstrip().startswith("#"))
    print(f"Executed documented commands from {files_run} Markdown files ({executed} lines).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
