from __future__ import annotations

import sys
import tempfile
from pathlib import Path

from template_support import (
    copy_template,
    create_product_repo,
    link_repoctl,
    resolve_repoctl,
    run_repoctl_json,
)


def main() -> int:
    repoctl = resolve_repoctl()
    with tempfile.TemporaryDirectory(prefix="agent-handoff-smoke-") as temporary:
        base = Path(temporary)
        workspace = base / "workspace"
        copy_template(workspace)
        link_repoctl(base, repoctl)
        create_product_repo(workspace)
        run_repoctl_json(workspace, repoctl, "repo", "adopt", "repos/main", "--id", "main")

        created = run_repoctl_json(workspace, repoctl, "task", "create", "Smoke Task", "--start")
        task_id = created["data"]["task_id"]
        run_repoctl_json(
            workspace, repoctl, "task", "handoff", task_id,
            "--body", "### Now\n\nRun the smoke next step.",
        )
        resumed = run_repoctl_json(workspace, repoctl, "task", "resume", task_id)
        assert "Run the smoke next step." in (resumed["data"]["handoff"] or ""), resumed
        run_repoctl_json(
            workspace, repoctl, "task", "finish", task_id,
            "--summary", "Smoke verification completed.",
        )
        shown = run_repoctl_json(workspace, repoctl, "task", "show", task_id)
        assert "Smoke verification completed" in shown["data"]["body"], shown

        saved = run_repoctl_json(
            workspace, repoctl, "knowledge", "add",
            "--repo-id", "main",
            "--claim", "Smoke invariant remains true.",
            "--source", "repos/main/src/main.py",
        )
        record_id = saved["data"]["record"]["id"]
        queried = run_repoctl_json(
            workspace, repoctl, "knowledge", "query", "Smoke invariant", "--repo-id", "main"
        )
        assert any(item["record"]["id"] == record_id for item in queried["data"]["results"]), queried

        built = run_repoctl_json(workspace, repoctl, "graph", "build", "--repo-id", "main")
        assert built["data"]["summary"]["repository"]["id"] == "main", built
        searched = run_repoctl_json(
            workspace, repoctl, "graph", "search", "retry", "--repo-id", "main"
        )
        assert any(item["path"] == "repos/main/src/main.py" for item in searched["data"]["results"]), searched

    print("Smoke test passed: Task lifecycle, Knowledge add/query, Graph build/search.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
