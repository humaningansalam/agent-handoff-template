# Working in this project

## Start here

Use `docs/README.md` as the workspace map. For product work, read the current requirements in `docs/PRD.md`, locate the selected checkout through `docs/REPOS.md`, and follow that repository's README and contribution instructions. Read the architecture, specifications, decisions, research, evidence, or workflows relevant to the change.

Keep each behavior with the code that owns it. Name functions for the operation they perform and variables for the data they hold. Share an implementation when callers need the same behavior. Use the project's existing formatter, build, test, and delivery commands.

## Commands and verification

Use the shared repoctl checkout described in [Use repoctl](README.md#use-repoctl). Run lifecycle commands from the workspace root with `--workspace-root .`; select a product with `--repo-id <ID>` when the workspace has several.

```sh
../repoctl/scripts/repoctl --workspace-root . task list --json
../repoctl/scripts/repoctl --workspace-root . task resume --json
../repoctl/scripts/repoctl --workspace-root . task handoff <ID> --body "..."
../repoctl/scripts/repoctl --workspace-root . task finish <ID> --summary "..."
../repoctl/scripts/repoctl --workspace-root . check --json
```

Verify the behavior affected by a change and record the commands and observed results needed to assess it, including checks that could not run. Keep `git diff --check` clean.

## Source navigation

Use Graph for cross-file dependencies, callers, impact, routes, and tests. Use `rg` or direct reading for literal text search when a file is already known.

```sh
../repoctl/scripts/repoctl --workspace-root . graph build --repo-id <ID> --json
../repoctl/scripts/repoctl --workspace-root . graph search "<text>" --repo-id <ID> --json
../repoctl/scripts/repoctl --workspace-root . graph query --impact-file <PATH> --depth 2 --repo-id <ID> --json
../repoctl/scripts/repoctl --workspace-root . graph workflow --symbol <NAME> --repo-id <ID> --json
```

Read freshness, completeness, coverage, and provider diagnostics in the result. Refresh a stale snapshot with the returned command. If coverage is partial or degraded, confirm with `rg` and source reads. Graph state under `.repoctl-state/` is derived; do not edit it by hand. See [Code navigation](docs/workflows/code-navigation.md).

## Tasks and Knowledge

When work continues across sessions or changes hands, create or update one Markdown file directly in `docs/tasks/`. Follow the [Task guide](docs/tasks/README.md) for ID, title, status, and Handoff. Keep an existing Task at its linked path. Put the resumable next action under `## Handoff`; use `###` subheadings such as `### Now`, `### Next`, `### Done when`, and `### Evidence`. Keep the Handoff concise and link large evidence instead of pasting logs.

On `repoctl task resume --json`, read `handoff`, `related_tasks`, and `knowledge`. Before a design decision, search reusable conclusions with `repoctl knowledge query "<terms>" --repo-id <ID> --json`. Put a reusable conclusion under `## Knowledge` and publish it with `repoctl knowledge add --from-task <ID>`; see [Knowledge](docs/knowledge/README.md). A standalone decision can also live under `docs/knowledge/`.

Keep document authority one-way: Tasks reference PRD, specification, or ADR requirement IDs or sections; the PRD, specifications, architecture, and ADRs do not link active Tasks. Link active Tasks from `docs/BOARD.md`; put durable verification in `docs/evidence/`.

## Boundaries

Do not write secrets, credentials, or machine-specific paths into workspace documents. Do not copy product-specific build rules into this workspace; keep them in the product checkout. Do not edit `.repoctl-state/`; rebuild derived indexes with repoctl. Keep archived Tasks as historical evidence, not current authority.

## Checklist

- Start or resume with `repoctl task resume --json`; read `handoff`, `related_tasks`, and `knowledge`.
- Before cross-file or architecture work, run `graph query --impact-file` or `graph workflow`; use `rg` when the snapshot is stale, partial, or degraded.
- Before choosing a design, run `knowledge query`; publish only reusable conclusions with `knowledge add --from-task <ID>`.
- Keep Handoff concise with `###` subheadings; update it with `repoctl task handoff <ID> --body "..."`.
- Finish with `repoctl task finish <ID> --summary "..."`, then run `repoctl check --json` and `git diff --check`.
- Link active Tasks from `docs/BOARD.md`, not from the PRD, specifications, architecture, or ADRs.
