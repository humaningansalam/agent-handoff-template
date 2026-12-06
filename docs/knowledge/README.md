# Knowledge

Finish a Task with the outcome you verified and the path that supports it. `task finish <ID> --summary "..."` makes that outcome searchable from the Task itself. You can also write the outcome in `## Result` or `## 결과` before finishing. Record settled decisions under `## Decisions` or `## 결정` as work progresses. `task create --start`, `task start` and `task resume` return earlier decisions and results with their source paths. Pass `--repo-id` when creating a Task for a particular product.

From the workspace root, use the shared 2.x checkout to find earlier decisions or save one made outside a Task. This example assumes the product repository is registered as `main`.

```sh
repoctl=../repoctl/scripts/repoctl
"$repoctl" --workspace-root . repo list
"$repoctl" --workspace-root . knowledge query "search terms" --repo-id main
```

Omit `--repo-id` from `knowledge query` to search this workspace and all its products. `knowledge show ID` opens an exact match.

To track changes to a separate source file, set `claim` to the verified conclusion and `evidence` to its workspace-relative path, then save in the same product scope.

```sh
"$repoctl" --workspace-root . knowledge add --repo-id main --claim "$claim" --source "$evidence"
```

Use `--workspace` for a decision about the workspace itself. `--applies-to` names a product-relative file. `--replaces` identifies a corrected record. If a cited file changes, check the conclusion against it. For work without a Task, save the decision and its supporting path in a Markdown file directly under `docs/knowledge/`. Repoctl finds the note on the next query or Task start. A note applies to the workspace by default. Give it a `repo_id` in its YAML frontmatter to scope it to a product.
