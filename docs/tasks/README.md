# Tasks

Save one Markdown file directly under `docs/tasks/` for each piece of work that needs to be resumed. Give it a unique, stable `id`, a `title`, and a `status` at the top of the file. For example, `docs/tasks/repo-map.md` might contain:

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

For an existing file, keep its path, body, and any ID it already has. Add missing metadata to its opening `---` block. If it has none, prepend a block with this Task's own ID, title, and status. Keep the current result and next action in one `## Handoff` section. Within `## Handoff`, use `###` subheadings for structured state, such as `### Now`, `### Next`, `### Done when`, and `### Evidence`; `##` headings are reserved for Task sections. Keep the Handoff concise: record the verified conclusion as one line and link the Task or document that owns it instead of pasting output. Keep temporary output in `/tmp` or an ignored run folder and remove it when done. You can link the file from the [Board](../BOARD.md). Reference PRD, specification, or ADR requirement IDs or sections from the Task; do not add Task links to the PRD, specifications, or ADRs.

Use `todo`, `doing`, `blocked`, `done`, or `canceled` for status. While blocked, include a `blocked_reason` field and remove it when work resumes. When the goal is met, record what was verified and set `status: done` in place.

## Using the CLI

[repoctl 2.3](../../README.md#use-repoctl) reads the saved Task. From the workspace root, update its Handoff and resume it:

```sh
../repoctl/scripts/repoctl --workspace-root . task handoff T-repo-map --body "Check the product contribution guide in repos/main/."
../repoctl/scripts/repoctl --workspace-root . task resume T-repo-map
```

After verifying the work, close it and find the completed record.

```sh
../repoctl/scripts/repoctl --workspace-root . task finish T-repo-map --summary "docs/REPOS.md links the product contribution guide at repos/main/CONTRIBUTING.md."
../repoctl/scripts/repoctl --workspace-root . task list --status done
```

Archive a closed Task into the single index and remove its body. The body remains in root git history; resume prints the `git show` restore command.

```sh
../repoctl/scripts/repoctl --workspace-root . task archive T-repo-map
../repoctl/scripts/repoctl --workspace-root . task resume T-repo-map
```

`repoctl task block <ID> --reason "What is needed"` records a blocker. `repoctl task create "Title" --body-file <PATH>` uses an existing body to create a new file with a new ID. Add missing metadata to an already linked Task in place.

The summary stays in this Task's `## Result` as the verification conclusion. Temporary artifacts belong in `/tmp` or an ignored run folder, not in `docs/`. `repoctl task resume --json` returns matching completed work under `related_tasks`. Reopen a closed Task with `repoctl task reopen <ID> --reason "..."`; repeating `start` while doing or the same `finish` summary is a no-op. To publish a reusable conclusion from this Task, see [Knowledge](../knowledge/README.md).
