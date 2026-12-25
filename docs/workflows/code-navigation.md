# Code navigation

Use this workflow before cross-file changes, architecture questions, or impact analysis. Graph state is derived under `.repoctl-state/`; source files remain authoritative.

## When to use Graph

Use Graph when the question is about relationships:

- who calls a symbol or which symbols it calls
- what imports or depends on a file
- what breaks when a file or symbol changes
- which tests are associated with a source file
- where a route or symbol is implemented

Use `rg` or direct reading when the question is literal text, a known file, a rename, or a small edit. Do not force Graph on a literal search.

## Commands

Run from the workspace root with the shared repoctl checkout:

```sh
../repoctl/scripts/repoctl --workspace-root . context --json
../repoctl/scripts/repoctl --workspace-root . graph build --repo-id <ID>
../repoctl/scripts/repoctl --workspace-root . graph context "<ID>" --budget 800
../repoctl/scripts/repoctl --workspace-root . graph search "<text>" --repo-id <ID>
../repoctl/scripts/repoctl --workspace-root . graph query --file <PATH> --repo-id <ID>
../repoctl/scripts/repoctl --workspace-root . graph query --symbol <NAME> --repo-id <ID>
../repoctl/scripts/repoctl --workspace-root . graph query --impact-file <PATH> --depth 2 --repo-id <ID>
../repoctl/scripts/repoctl --workspace-root . graph workflow --symbol <NAME> --repo-id <ID>
```

Use `--json` for structured results. `repoctl context` combines the active Task, next action, relevant Knowledge, graph freshness, file pointers and Backlog. `graph context` returns compact component and file:line pointers for a Task or query without source dumps. `graph build` refreshes the derived source index and available relationships. `graph query` and `graph workflow` read the saved snapshot.

## Reading results

Check these fields before trusting a result:

- `freshness`: whether the snapshot matches current source, analyzer, and Knowledge inputs
- `completeness` / `coverage`: analyzed, failed, unsupported, and skipped paths
- `query_status`: `complete`, `partial`, `unavailable`, or selector-specific status
- provider diagnostics and warnings

When the snapshot is stale, run the returned `refresh_command`. When coverage is partial or degraded, confirm the answer with `rg` and source reads. A missing symbol with partial coverage does not prove absence.

## Budget and output

Prefer pointers over pasted source. Ask for the smallest selector that answers the question: `--symbol` for one declaration, `--callers-of` or `--callees-of` for direct relationships, and `--impact-file`/`--impact-symbol` with the smallest useful `--depth` for change impact. Keep `--limit` small for searches; use `--limit -1` only when all matches are needed.

## Example

To find where a route is implemented and what tests cover it:

```sh
../repoctl/scripts/repoctl --workspace-root . graph workflow --route /health --repo-id main --json
```

If the result says the snapshot is stale, refresh it with the returned command and rerun. If route coverage is incomplete for the language, search the source with `rg` and inspect the handler directly.
