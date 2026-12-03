# Tasks

A Task is the editable Markdown record of a piece of work. Keep its intended outcome, current findings, decisions, result, and next action together. There is no required body template.

```sh
./scripts/repoctl task create "Task title" --start --json
./scripts/repoctl task resume <TASK_ID> --json
./scripts/repoctl task show <TASK_ID> --json
./scripts/repoctl task block <TASK_ID> --reason "What is needed" --json
./scripts/repoctl task finish <TASK_ID> --json
```

Use `--body-file` to start from authored Markdown. Record a repository ID when relevant. `area` is descriptive; `parent` and `depends_on` are optional relationships. Each Task has its own status. Finishing or canceling updates the selected document in place. Product checks, commits, and delivery follow the selected product repository's instructions.
