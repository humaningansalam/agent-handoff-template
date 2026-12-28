# Agent Handoff Template

Keep work that changes hands in a Markdown file. From a fresh copy of this workspace, write a [Task](docs/tasks/README.md) under `docs/tasks/`, put the next action under `## Handoff`, and give the next person its path. When the work is complete, record the result and set `status: done` in that same file. An editor is enough for this workflow.

## Start a workspace

For a new workspace, copy this starter and edit `docs/PRD.md`. In an existing project, copy the Task example from `docs/tasks/README.md` and any workspace documents you need. Merge guidance into existing agent instructions and keep the project's own CI, issue forms, and contribution guide. Record the product checkout's path in `docs/REPOS.md`. The `repos/` layout below suits a workspace that hosts separate checkouts.

## Use workspace git

The workspace root is a local git repository by default. A private remote is optional; local git is the default backup and you can add a private remote when you want one. Keep the root on `main` and commit the workspace documents there. Exclude runtime outputs such as `artifacts/`, `releases/`, `.env`, and large binaries in `.gitignore` before the first commit.

```sh
git init -b main
git add .gitignore AGENTS.md CLAUDE.md .cursor docs repos/README.md
git commit -m "Initialize workspace documents"
```

`repoctl check` warns when the root git is missing, workspace documents are uncommitted, the root is not on `main`, extra local branches exist, `.repoctl-state/` is tracked, or derived `.repoctl-state/` patterns grow past the limits in `docs/repoctl.json`. Repoctl never commits automatically.

## Workspace structure

| Location | Purpose |
| --- | --- |
| `AGENTS.md` | Shared project instructions |
| `CLAUDE.md`, `.cursor/rules/00-agent-os.mdc` | Agent entrypoints to those instructions |
| `docs/PRD.md`, `docs/REPOS.md` | Product requirements and a map of product checkouts |
| `repos/` | Separate product Git checkouts, usually `repos/main/` or `repos/<name>/` |
| `docs/tasks/`, `docs/BOARD.md` | Task records and an optional Board of links |
| `docs/archive/index.jsonl` | Single index of archived Tasks; bodies live in root git history |
| `docs/README.md` | Map of the other document folders |

Each product checkout keeps its own contribution instructions, build, and tests. Start with the documents your project uses.

## Use repoctl

[repoctl 2.3](https://github.com/humaningansalam/repoctl) updates the Handoff in place. On resume it shows relevant completed Tasks and active Knowledge.

The commands below use a shared checkout at `../repoctl` and Python 3.11 or newer. From the workspace root, install its locked dependencies with uv and check the version. Use your checkout's actual path if its directory differs.

```sh
(cd ../repoctl && uv sync --locked --no-dev)
../repoctl/scripts/repoctl --version
```

List the Tasks you have already written. To start new work from the CLI, use `repoctl task create` and keep the ID and path it prints.

```sh
../repoctl/scripts/repoctl --workspace-root . task list
../repoctl/scripts/repoctl --workspace-root . task create "Describe the change" --start
../repoctl/scripts/repoctl --workspace-root . context --json
```

For CLI operations on a product checkout, register it once with `../repoctl/scripts/repoctl --workspace-root . repo adopt repos/main --id main`. To use the CLI from another directory, point it at the same executable and workspace. From `repos/main/` in this layout, list Tasks with the following command.

```sh
../../../repoctl/scripts/repoctl --workspace-root ../.. task list
```

### Navigate product source

Use the Graph for cross-file dependencies, callers, impact, routes, and tests; use `rg` or direct reading for literal text search when the file is known.

```sh
../repoctl/scripts/repoctl --workspace-root . graph build --repo-id main
../repoctl/scripts/repoctl --workspace-root . graph search "retry"
../repoctl/scripts/repoctl --workspace-root . graph context "retry" --budget 800
../repoctl/scripts/repoctl --workspace-root . graph query --impact-file src/main.py --depth 2 --repo-id main
../repoctl/scripts/repoctl --workspace-root . graph workflow --symbol main --repo-id main
```

Graph results report freshness, completeness, coverage, and provider diagnostics. Run the returned refresh command when the snapshot is stale; confirm with `rg` and source reads when coverage is partial or degraded. See [Code navigation](docs/workflows/code-navigation.md) for the decision guide.

Use `repoctl knowledge stale` and `repoctl knowledge verify`/`replace`/`deprecate` to maintain citations; see [Knowledge](docs/knowledge/README.md).

## Update an existing workspace

Template-owned guidance (`AGENTS.md`, agent entrypoints, `docs/*/README.md`, `docs/workflows/`, and the Board format) can be force-updated from a template checkout. Task files, Knowledge records, and PRD body content are preserved. Task links in documents listed by `docs/repoctl.json` `authority_paths` (default fallback: PRD, specs, architecture, ADRs) move to `docs/BOARD.md` or `## Provenance`.

```sh
../repoctl/scripts/repoctl --workspace-root . template sync --from ../agent-handoff-template --dry-run
../repoctl/scripts/repoctl --workspace-root . template sync --from ../agent-handoff-template --apply
```

`template sync` previews by default and is idempotent; `--apply` writes the reviewed changes.

See the [Task guide](docs/tasks/README.md), [Knowledge guide](docs/knowledge/README.md), and [contribution instructions](CONTRIBUTING.md).
