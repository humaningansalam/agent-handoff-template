# Working in this project

In the product checkout, read the requirements and contribution instructions for the change. Locate the implementation and the test or check for the requested behavior. Follow the project's build and delivery steps.

Keep each behavior with the code that owns it. Name functions for the operation they perform and variables for the data they hold. Share an implementation when callers need the same behavior.

Verify the behavior affected by a change and record the commands and results needed to assess it.

Use one editable Task for work that continues across sessions or changes hands. Keep the goal in the Task. Update the result and next action in its handoff (`## Handoff` with repoctl). Record or revise the current blocker in the same Task, using `task block <ID> --reason <text>` with repoctl. Name the product checkout and starting file or test when known. Link the evidence and share the Task link or its ID and owning workspace.

Each Task has its own status. Parent and dependency links are optional, as is the overview in `docs/BOARD.md`.
