# Working in this project

Use `docs/README.md` as the workspace map. For product work, read the current requirements in `docs/PRD.md`, locate the selected checkout through `docs/REPOS.md`, and follow that repository's README and contribution instructions. Read the architecture, specifications, decisions, research, evidence, or workflows relevant to the change.

Keep each behavior with the code that owns it. Name functions for the operation they perform and variables for the data they hold. Share an implementation when callers need the same behavior. Use the project's existing formatter, build, test, and delivery commands.

Verify the behavior affected by a change and record the commands and observed results needed to assess it, including checks that could not run.

Use one editable Task for work that continues across sessions or changes hands. Keep its goal, current findings, decisions, result, and next action in that document. Put the resumable next action in `## Handoff`; record a current blocker with `task block <ID> --reason <text>`. Parent and dependency links are optional, and each Task has its own status. Use the shared repoctl checkout as described in [README.md](README.md#use-repoctl).

Keep reusable facts, decisions, or explanations in Knowledge when useful beyond the Task, citing supporting files where available. Task records keep their own execution history. `docs/BOARD.md` provides an optional overview of work.
