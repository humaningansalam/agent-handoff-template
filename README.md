# Agent Handoff Template

A workspace starter for product requirements, repository locations, and work that continues across sessions or agents. The separate [repoctl](https://github.com/humaningansalam/repoctl) Git checkout provides Task operations and source navigation.

## Workspace structure

| Location | Purpose |
| --- | --- |
| `AGENTS.md` | Shared project instructions |
| `CLAUDE.md`, `.cursor/rules/00-agent-os.mdc` | Agent tool entrypoints to the project instructions |
| `repos/README.md` | Product checkout guidance |
| `docs/README.md` | Workspace document map |
| `docs/PRD.md` | Product problem, outcome, and acceptance criteria |
| `docs/REPOS.md`, `docs/repoctl.json` | Repository map and registered repository identities |
| `docs/BOARD.md` | Optional overview of work |
| `docs/architecture/overview.md` | Current components, responsibilities, and flows |
| `docs/specs/`, `docs/adr/`, `docs/research/` | Detailed specifications, adopted decisions, and investigations |
| `docs/evidence/`, `docs/archive/` | Durable verification artifacts and historical material |
| `docs/tasks/`, `docs/knowledge/`, `docs/workflows/` | Work records, reusable conclusions, and repeated procedures |
| `.gitignore` | Runtime state and separate product checkouts excluded from workspace Git tracking |
| `.github/`, `CONTRIBUTING.md`, `LICENSE` | Maintenance of this template repository; adapt them for a separately owned project |

Replace the starter guidance with actual project information. Each document category has a short introduction; use the categories relevant to the project. Task documents are created for actual work and have no required body template.

Clone product repositories into separate Git checkouts within the workspace, usually `repos/main/` or `repos/<name>/`. Each keeps its own source, contribution instructions, checks, and delivery configuration. `docs/repoctl.json` starts with an empty repository list; register the product checkout when it exists.

## Use repoctl

Prepare the shared repoctl checkout according to its [README](https://github.com/humaningansalam/repoctl#run-from-git). Run it directly and select the workspace with `--workspace-root`.

These examples run from the workspace root with repoctl in a sibling directory:

```sh
../repoctl/scripts/repoctl --workspace-root . repo list --json
../repoctl/scripts/repoctl --workspace-root . repo adopt repos/main --id main --json
../repoctl/scripts/repoctl --workspace-root . task create "Describe the change" --start --json
```

For another directory layout, use the relative path to that same repoctl checkout. From a product subdirectory, return to the workspace root or select its owning workspace explicitly. For example, from `repos/main/` in the layout above:

```sh
../../../repoctl/scripts/repoctl --workspace-root ../.. task list --json
```

Run source searches and product checks against the selected product checkout. From the workspace root, `rg --files repos/main` lists that repository's source while respecting its ignore rules. From inside the product checkout, use its normal search, build, and test commands.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md).
