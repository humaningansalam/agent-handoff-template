from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def resolve_repoctl() -> Path:
    raw = os.environ.get("REPOCTL")
    if raw:
        return Path(raw).resolve()
    candidate = (ROOT.parent / "repoctl" / "scripts" / "repoctl").resolve()
    if candidate.exists():
        return candidate
    raise RuntimeError("Set REPOCTL to the repoctl executable")


def copy_template(destination: Path) -> None:
    def ignore(_directory: str, names: list[str]) -> set[str]:
        ignored = {".git", ".repoctl-state", ".pytest_cache", "__pycache__", ".ci"}
        return {name for name in names if name in ignored}

    shutil.copytree(ROOT, destination, ignore=ignore)


def link_repoctl(base: Path, repoctl: Path) -> None:
    target = base / "repoctl"
    if target.is_symlink() or target.exists():
        target.unlink()
    target.symlink_to(repoctl.parents[1], target_is_directory=True)


def create_product_repo(workspace: Path) -> None:
    repo = workspace / "repos" / "main"
    (repo / "src").mkdir(parents=True, exist_ok=True)
    (repo / "tests").mkdir(parents=True, exist_ok=True)
    (repo / "pyproject.toml").write_text(
        "[project]\nname = \"smoke-app\"\nversion = \"0.1.0\"\n", encoding="utf-8"
    )
    (repo / "src" / "main.py").write_text(
        "def retry():\n"
        "    return \"ok\"\n\n\n"
        "@app.get(\"/health\")\n"
        "def health():\n"
        "    return \"healthy\"\n\n\n"
        "def main():\n"
        "    return retry()\n",
        encoding="utf-8",
    )
    (repo / "tests" / "test_main.py").write_text(
        "from src.main import main\n\n\n"
        "def test_main():\n"
        "    assert main() == \"ok\"\n",
        encoding="utf-8",
    )
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)


def run_repoctl(
    workspace: Path,
    repoctl: Path,
    *arguments: str,
    expect: int = 0,
) -> subprocess.CompletedProcess[str]:
    command = [str(repoctl), "--workspace-root", ".", *arguments]
    result = subprocess.run(
        command,
        cwd=workspace,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != expect:
        raise RuntimeError(
            f"command failed ({result.returncode}): {' '.join(command)}\n"
            f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        )
    return result


def run_repoctl_json(
    workspace: Path,
    repoctl: Path,
    *arguments: str,
) -> dict:
    result = run_repoctl(workspace, repoctl, *arguments, "--json")
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as error:
        raise RuntimeError(f"invalid JSON from {' '.join(arguments)}: {result.stdout}") from error
    if not payload.get("ok"):
        raise RuntimeError(f"command not ok: {' '.join(arguments)}: {payload}")
    return payload
