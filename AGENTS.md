# Working in this project

Use `docs/README.md` as the workspace map. For product work, read the current requirements in `docs/PRD.md`, locate the selected checkout through `docs/REPOS.md`, and then follow that repository's README and contribution instructions. Read architecture, specifications, decisions, research, evidence, or workflows when they are relevant to the change; do not open every document by default. Product code belongs in a registered checkout under `repos/` or another path named in the repository map.

Keep each behavior with the code that owns it. Name functions for the operation they perform and variables for the data they hold. Share an implementation only when callers need the same behavior. Use the project's existing formatter, build, test, and delivery commands.

Verify the behavior affected by a change and record the commands and results needed to assess it. Do not describe an unrun or skipped check as passing.

Use one editable Task for work that continues across sessions or changes hands. Keep its goal, current findings, decisions, result, and next action in that document. Put the resumable next action in `## Handoff`; record a current blocker with `task block <ID> --reason <text>`. Parent and dependency links are optional and do not control another Task's lifecycle.

Create Knowledge only for a reusable fact, decision, or explanation with useful source citations. Do not copy ordinary Task history into Knowledge. `docs/BOARD.md` is an optional overview, not a second status database.
