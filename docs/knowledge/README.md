# Knowledge

Keep reusable conclusions and their supporting paths in an authored Knowledge note. During a Task, put a conclusion you intend to share under `## Knowledge`. Finish or resume identifies that section. Publish it with `repoctl knowledge add --from-task <ID>`, or select an authored section explicitly with `--section Decisions` or `--section Result`. The record retains its Task source and product scope. On `repoctl task resume --json`, `knowledge` contains relevant active notes and `related_tasks` contains scoped work history.

## When to use Knowledge

Write a note when a conclusion will help a future Task and is not already obvious from the code or authority documents. Good notes are short, concrete, and reusable: an invariant, a failure mode, a non-obvious source purpose, or a decision with its reason. Do not copy requirements, Task logs, or long explanations; link the source path instead.

Search before designing or changing behavior:

```sh
repoctl=../repoctl/scripts/repoctl
"$repoctl" --workspace-root . knowledge query "search terms" --repo-id main
"$repoctl" --workspace-root . knowledge show <ID>
```

From the workspace root, use the shared 2.x checkout to find earlier decisions or save one made outside a Task. This example assumes the product repository is registered as `main`. Omit `--repo-id` from `repoctl knowledge query` to search this workspace and all its products.

To track changes to a separate source file, set `claim` to the verified conclusion and `source` to its workspace-relative path, then save in the same product scope.

```sh
"$repoctl" --workspace-root . knowledge add --repo-id main --claim "$claim" --source "$evidence"
```

Use `--workspace` for a decision about the workspace itself. `--applies-to` names a path relative to the associated repository, or to the workspace for a workspace note. `--replaces` identifies a corrected record. For work without a Task, save the decision and its supporting path in a Markdown file directly under `docs/knowledge/`. Repoctl finds the note on the next query or Task start. A note applies to the workspace by default. Give it a `repo_id` in its YAML frontmatter to scope it to a product.

## Verify and refresh

A note is stale when a cited file changes or disappears; check the observation before trusting it.

```sh
"$repoctl" --workspace-root . knowledge stale --repo-id main
"$repoctl" --workspace-root . knowledge verify <ID> --repo-id main --accept
"$repoctl" --workspace-root . knowledge replace <ID> --repo-id main --claim "$claim" --source "$evidence"
"$repoctl" --workspace-root . knowledge check --repo-id main
"$repoctl" --workspace-root . knowledge status --repo-id main
```

To retire a record without a replacement, add a note and pass its returned ID to `knowledge deprecate`:

```sh
record=$("$repoctl" --workspace-root . knowledge add --repo-id main --claim "Retire this note" --source "$evidence" --json)
record_id=$(printf '%s' "$record" | python3 -c 'import json,sys; print(json.load(sys.stdin)["data"]["record"]["id"])')
"$repoctl" --workspace-root . knowledge deprecate "$record_id" --repo-id main --reason "Superseded"
```

When a citation changes, compare the claim with the current source. If the conclusion still holds, run `knowledge verify --accept` to refresh the observation and record `verified_at`. If it no longer holds, `knowledge replace` creates a new active record and removes the old record; `knowledge deprecate` retires a record without replacement and removes its file. Git keeps the history, and `docs/knowledge/` holds only current records.

To preview a Task promotion without writing, run `repoctl knowledge add --from-task <ID> --dry-run`. Task finish and resume still identify an authored `## Knowledge` section as the promotion candidate.
