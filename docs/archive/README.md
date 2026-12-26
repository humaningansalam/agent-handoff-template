# Archive

Archived Task bodies live in the workspace root git history. Current lookup uses the single file `docs/archive/index.jsonl`; each line is one archived Task with `id`, `title`, `finished_at`, `result_summary`, and `deleted_path`. Do not create a second human-readable index.

`repoctl task list --all`, `task search`, `task resume`, `task show`, and `related_tasks` read this index. For an archived Task, repoctl shows the restore command `git show <commit>:<deleted_path>`. Broken JSONL lines report `archive_index_invalid` warnings without blocking other entries.

Use `repoctl task archive <ID>` after finishing or canceling a Task. To migrate legacy `docs/archive/tasks/` bodies, run `repoctl archive build --delete`: it writes and verifies the index before deleting the bodies. Archived Tasks are historical lookup records, not current authority.
