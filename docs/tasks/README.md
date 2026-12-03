# Tasks

A Task is the editable Markdown record of a piece of work. Keep its intended outcome, current findings, decisions, result, and next action together. There is no required body template.

Use the [shared repoctl checkout](../../README.md#use-repoctl). These examples run from the workspace root with repoctl in a sibling directory:

```sh
../repoctl/scripts/repoctl --workspace-root . task create "Task title" --start --json
../repoctl/scripts/repoctl --workspace-root . task resume <TASK_ID> --json
../repoctl/scripts/repoctl --workspace-root . task show <TASK_ID> --json
../repoctl/scripts/repoctl --workspace-root . task block <TASK_ID> --reason "What is needed" --json
../repoctl/scripts/repoctl --workspace-root . task finish <TASK_ID> --json
```

Use `--body-file` to start from authored Markdown. Record a repository ID when relevant. `area` is descriptive; `parent` and `depends_on` are optional relationships. Each Task has its own status. Finishing or canceling updates the selected document in place. Product checks, commits, and delivery follow the selected product repository's instructions.
