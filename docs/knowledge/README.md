# Knowledge

Knowledge records hold independently authored facts, decisions, or explanations worth reusing beyond the current Task. A Task keeps its own work history and result.

Write the actual conclusion in a UTF-8 file, then use `knowledge add --claim-file <PATH>` through the [shared repoctl checkout](../../README.md#use-repoctl). For a sibling repoctl checkout, run this from the workspace root after substituting the file path:

```sh
../repoctl/scripts/repoctl --workspace-root . knowledge add --workspace --claim-file <CLAIM_FILE> --json
```

Add `--source <PATH>` for a workspace-relative file that supports the claim. Sources are optional; choose them for their contents. `--applies-to <PATH>` identifies where the conclusion applies. Use `--replaces <ID>` when a new record corrects an earlier one, and `knowledge query` to find records for later work.
