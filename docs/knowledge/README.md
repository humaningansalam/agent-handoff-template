# Knowledge

Keep a conclusion future work can use, with the file or evidence that supports it. During a Task, write the conclusion and evidence under the `## Knowledge` heading. For work in a product checkout, pass its `--repo-id` when creating the Task. After `task finish`, repoctl reads that section from the completed Task and can return it on a related `task resume`. The Task file is its source.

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

Use `--workspace` for a decision about the workspace itself. `--applies-to` names a product-relative file. `--replaces` identifies a corrected record. If a cited file changes, check the conclusion against it. A standalone Markdown note in this folder can be read directly. Use `knowledge add --claim-file PATH` to make its conclusion searchable.
