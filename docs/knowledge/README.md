# Knowledge

Keep a fact, decision or explanation here when someone can reuse it in later work. The Task holds the work history and result.

From the workspace root, use the [shared repoctl checkout](../../README.md#use-repoctl) to run `knowledge add --workspace --claim "<conclusion>"`. Use `--repo-id <ID>` for a product repository. If the conclusion already exists in a file, pass `--claim-file <PATH>`.

Use `--source <PATH>` to cite a workspace-relative file that supports the conclusion. The saved hash identifies the version you read. Use `--applies-to <PATH>` to identify the part of the selected repository the claim covers. If the file changes, review the claim against its source. Use `--replaces <ID>` for a correction. `knowledge query` shows current records by default.
