# Working in this project

Use `docs/README.md` as the workspace map. For product work, read the current requirements in `docs/PRD.md`, locate the selected checkout through `docs/REPOS.md`, and follow that repository's README and contribution instructions. Read the architecture, specifications, decisions, research, evidence, or workflows relevant to the change.

Keep each behavior with the code that owns it. Name functions for the operation they perform and variables for the data they hold. Share an implementation when callers need the same behavior. Use the project's existing formatter, build, test, and delivery commands.

Verify the behavior affected by a change and record the commands and observed results needed to assess it, including checks that could not run.

When work continues across sessions or changes hands, create or update one Markdown file directly in `docs/tasks/`. Follow the [Task example](docs/tasks/README.md) for its ID, title, and status. Keep an existing Task at its linked path. Record the current result and next action under `## Handoff`. Once the goal is met, record the verified result and close the Task with repoctl 2.x. If repoctl is unavailable, you can edit the Markdown status in place.

Update the next action with `task handoff <ID> --body "..."`. `task finish <ID> --summary "..."` records the verified outcome in the Task. On resume, `related_tasks` returns work history and `knowledge` returns active reusable notes. To reuse an authored `## Knowledge` section, run `knowledge add --from-task <ID>`. A standalone decision can also live under `docs/knowledge/`. Select the product with `--repo-id` when creating a product Task. See [Knowledge](docs/knowledge/README.md). `docs/BOARD.md` provides an optional overview of work.
