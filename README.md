# Agent Handoff Template

Starting documents for a project and work that continues across sessions.

## Use in a project

Adapt `AGENTS.md` to the project's actual commands and working practices. Put its problem, intended outcome and acceptance criteria in `docs/PRD.md`. Use `docs/REPOS.md` when several repositories need a shared map, and `docs/BOARD.md` when an overview of current or future work is useful.

Tasks are editable Markdown documents. If your project uses repoctl, run `task show <ID> --summary --json` with its launcher to find the Task's status and path. Open that document to read the handoff. For other Task commands, use the documentation from the repoctl revision your project runs. [repoctl](https://github.com/humaningansalam/repoctl)

Copy only the documents the project needs, and replace their starter text with actual project information. The optional issue and pull request forms in `.github/` ask for the problem, desired result and relevant checks. Existing project contribution instructions and CI belong to that project.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for changes to these starting documents.
