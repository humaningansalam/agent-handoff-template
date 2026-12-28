# Working in this project

## Start here

Use `docs/README.md` as the workspace map. Read the current requirements in `docs/PRD.md`, locate the selected checkout through `docs/REPOS.md`, and follow that repository's README and contribution instructions. Keep product-specific build and test rules in the product checkout.

Read the relevant architecture, specifications, decisions, research, or workflows before changing behavior. Keep each behavior with the code that owns it: name functions for the operation they perform, name variables for the data they hold, and share an implementation when callers need the same behavior.

Workspace documents live in the root local git repository. Keep changes there when work finishes.

## Commands and verification

Use the shared repoctl checkout described in [Use repoctl](README.md#use-repoctl). Run lifecycle commands from the workspace root with `--workspace-root .`; select a product with `--repo-id <ID>` when the workspace has several.

```sh
../repoctl/scripts/repoctl --workspace-root . task list --json
../repoctl/scripts/repoctl --workspace-root . task resume --json
../repoctl/scripts/repoctl --workspace-root . context --json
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
../repoctl/scripts/repoctl --workspace-root . graph context "<ID>" --budget 800 --json
```

Read freshness, completeness, coverage, and provider diagnostics in the result. Refresh a stale snapshot with the returned command. If coverage is partial or degraded, confirm with `rg` and source reads. Graph state under `.repoctl-state/` is derived; rebuild it with repoctl and keep only its current files. Put one-off verification output in `/tmp` or an ignored run folder, not in `.repoctl-state`; remove it when the work is done. See [Code navigation](docs/workflows/code-navigation.md).

## Tasks and Knowledge

When work continues across sessions or changes hands, create or update one Markdown file directly in `docs/tasks/`. Follow the [Task guide](docs/tasks/README.md) for ID, title, status, and Handoff. Keep an existing Task at its linked path. Put the resumable next action under `## Handoff`; use `###` subheadings such as `### Now`, `### Next`, and `### Done when`. Keep the Handoff concise: record the verified conclusion as one line and link the Task or document that owns it instead of pasting output. Keep temporary verification output in `/tmp` or an ignored run folder, and remove it when the work is done.

On `repoctl context --json` or `repoctl task resume --json`, read `handoff`, `next_action`, `related_tasks`, `knowledge`, and `graph`. Before a design decision, search reusable conclusions with `repoctl knowledge query "<terms>" --repo-id <ID> --json`. Put a reusable conclusion under `## Knowledge` and publish it with `repoctl knowledge add --from-task <ID>`; use `knowledge stale` and `verify`/`replace`/`deprecate` to keep it current; replace and deprecate remove the old record in place and Git keeps its history. See [Knowledge](docs/knowledge/README.md). A standalone decision can also live under `docs/knowledge/`.

Keep document authority one-way: Tasks reference PRD, specification, or ADR requirement IDs or sections; documents listed in `docs/repoctl.json` `authority_paths` do not link active Tasks. Link active Tasks from `docs/BOARD.md` and record the verification conclusion in the Task. `docs/` holds current documents only; history lives in git. Add a new authority category by creating its folder, adding the path to `authority_paths`, and adding one index line in `docs/README.md`.

Archive finished Tasks with `repoctl task archive <ID>` or migrate legacy archived bodies with `repoctl archive build --delete`. Archived Task bodies live in root git history; `docs/archive/index.jsonl` is the single lookup index and repoctl prints the `git show` restore command for an archived ID.

## Boundaries

- Keep `.repoctl-state/` for repoctl's current derived state and caches; keep one-off temporary artifacts in `/tmp` or an ignored run folder and remove them when the work is done. Keep conclusions in the Task and only documents in `docs/`.
- Write portable workspace-relative paths; keep secrets and credentials out of workspace documents.
- Treat published git history as immutable; do not rewrite shared history.

## Checklist

- Affected checks or tests pass and observed results are recorded.
- The Task Handoff names the next action and the Result records the outcome.
- `repoctl check --json` reports no unresolved problems or relevant warnings.
- Workspace document changes are committed from the root git repository.
- Template-owned docs were previewed with `../repoctl/scripts/repoctl --workspace-root . template sync --from ../agent-handoff-template --dry-run` and applied after review.
