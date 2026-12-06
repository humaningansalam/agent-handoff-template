# Agent Handoff Template

Keep work that changes hands in a Markdown file. From a fresh copy of this workspace, write a [Task](docs/tasks/README.md) under `docs/tasks/`, put the next action under `## Handoff`, and give the next person its path. When the work is complete, record the result and set `status: done` in that same file. An editor is enough for this workflow.

## Start a workspace

For a new workspace, copy this starter and edit `docs/PRD.md`. In an existing project, copy the Task example and any workspace documents you need. Merge guidance into existing agent instructions and keep the project's own CI, issue forms, and contribution guide. Record the product checkout's path in `docs/REPOS.md`. The `repos/` layout below suits a workspace that hosts separate checkouts.

## Workspace structure

| Location | Purpose |
| --- | --- |
| `AGENTS.md` | Shared project instructions |
| `CLAUDE.md`, `.cursor/rules/00-agent-os.mdc` | Agent entrypoints to those instructions |
| `docs/PRD.md`, `docs/REPOS.md` | Product requirements and a map of product checkouts |
| `repos/` | Separate product Git checkouts, usually `repos/main/` or `repos/<name>/` |
| `docs/tasks/`, `docs/BOARD.md` | Task records and an optional Board of links |
| `docs/README.md` | Map of the other document folders |

Each product checkout keeps its own contribution instructions, build, and tests. Start with the documents your project uses.

## Use repoctl

The optional [repoctl](https://github.com/humaningansalam/repoctl) CLI lists Tasks, reads their Handoffs, and updates their status. The commands below use a shared **repoctl 2.0.12 or newer** checkout. Completed Task outcomes and decisions are available to later sessions when starting or resuming a Task.

The examples use a prepared repoctl checkout at `../repoctl` next to the workspace. From the workspace root, install its locked dependencies with uv and check the version. Repoctl uses Python 3.11 or newer. Use your checkout's actual path if its directory differs.

```sh
(cd ../repoctl && uv sync --locked --no-dev)
../repoctl/scripts/repoctl --version
```

List the Tasks you have already written. To start new work from the CLI, use `task create` and keep the ID and path it prints.

```sh
../repoctl/scripts/repoctl --workspace-root . task list
../repoctl/scripts/repoctl --workspace-root . task create "Describe the change" --start
```

For CLI operations on a product checkout, register it once with `../repoctl/scripts/repoctl --workspace-root . repo adopt repos/main --id main`. To use the CLI from another directory, point it at the same executable and workspace. From `repos/main/` in this layout, list Tasks with the following command.

```sh
../../../repoctl/scripts/repoctl --workspace-root ../.. task list
```

See the [Task examples](docs/tasks/README.md), [Knowledge guide](docs/knowledge/README.md), and [contribution instructions](CONTRIBUTING.md).
