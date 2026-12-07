# Knowledge

Keep reusable conclusions and their supporting paths in an authored Knowledge note. During a Task, put a conclusion you intend to share under `## Knowledge`. Finish or resume identifies that section. Publish it with `knowledge add --from-task <ID>`, or select an authored section explicitly with `--section Decisions` or `--section Result`. The record retains its Task source and product scope. On resume, `knowledge` contains active notes and `related_tasks` contains scoped work history.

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
