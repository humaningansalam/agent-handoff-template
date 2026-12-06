# Tasks

Save one Markdown file directly under `docs/tasks/` for each piece of work that needs to be resumed. Give it a unique, stable `id`, a `title`, and a `status` at the top of the file. The following example belongs in `docs/tasks/repo-map.md`.

```markdown
---
id: T-repo-map
title: "Document the product checkout"
status: doing
---

Record where a new contributor should start.

## Handoff

Open `docs/REPOS.md` and add the path to the product's contribution guide.
```

For an existing file, keep its path, body, and any ID it already has. Add missing metadata to its opening `---` block. If it has none, prepend a block with this Task's own ID, title, and status. Keep the current result and next action in one `## Handoff` section. You can link the file from the [Board](../BOARD.md).

Use `todo`, `doing`, `blocked`, `done`, or `canceled` for status. While blocked, include a `blocked_reason` field and remove it when work resumes. When the goal is met, record what was verified and set `status: done` in place.

## Using the CLI

[repoctl 2.x](../../README.md#use-repoctl) reads the files on each invocation. Saving a Task makes it discoverable. Saving its Handoff makes the new text available to the next session. Run this command from the workspace root to resume the example Task.

```sh
../repoctl/scripts/repoctl --workspace-root . task resume T-repo-map
```

After verifying the work, close it and find the completed record.

```sh
../repoctl/scripts/repoctl --workspace-root . task finish T-repo-map
../repoctl/scripts/repoctl --workspace-root . task list --status done
```

`task block <ID> --reason "What is needed"` records a blocker. `task create "Title" --body-file <PATH>` uses an existing body to create a new file with a new ID. Add missing metadata to an already linked Task in place.

When a decision will matter to another Task, write it under `## Knowledge` with its supporting paths. [Knowledge](../knowledge/README.md) explains how to choose its repository scope.

## Existing workspaces

This starter declares `"task_lifecycle": "markdown"` in [repoctl.json](../repoctl.json). The 2.x CLI reads and updates Task status in each Markdown file. If an existing workspace reports `legacy_task_lifecycle`, check which lifecycle owns its Tasks before changing that setting. Keep previous Board entries, receipts, and recorded history while determining ownership.
