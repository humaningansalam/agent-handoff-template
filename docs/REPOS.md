# Repositories

List each product Git checkout's workspace-relative path, purpose, and contribution entrypoint. Include its repoctl ID if registered. A typical single-repository workspace uses `repos/main/`; multiple repositories use distinct names under `repos/`.

For repoctl source navigation, register the checkouts with `repoctl repo adopt` through the [shared repoctl checkout](../README.md#use-repoctl). Repoctl stores those identities in `docs/repoctl.json`; this document explains which repository to use for a piece of work.

## Source navigation

Use the Graph for cross-file dependencies, callers, impact, routes, and tests. Use `rg` or direct reading for literal text search when the file is known. Replace `<ID>` with a registered repository ID such as `main`.

```sh
../repoctl/scripts/repoctl --workspace-root . graph build --repo-id <ID>
../repoctl/scripts/repoctl --workspace-root . graph search "<text>" --repo-id <ID>
../repoctl/scripts/repoctl --workspace-root . graph context "retry" --budget 800
../repoctl/scripts/repoctl --workspace-root . graph query --impact-file <PATH> --depth 2 --repo-id <ID>
../repoctl/scripts/repoctl --workspace-root . graph workflow --symbol <NAME> --repo-id <ID>
```

Read freshness, completeness, coverage, and provider diagnostics in the result. Refresh a stale snapshot with the returned command. If coverage is partial or degraded, confirm with `rg` and source reads. Graph state under `.repoctl-state/` is derived; do not edit it by hand. `repoctl context --json` combines this graph summary with the active Task, relevant Knowledge and Backlog. See [Code navigation](workflows/code-navigation.md) for when to use Graph and how to read its results.
