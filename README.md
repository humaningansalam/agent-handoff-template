# Agent Handoff Template

Starting documents for a project and work that continues across sessions.

## Use in a project

Adapt `AGENTS.md` to the project's commands and working practices. Put its problem, intended outcome and acceptance criteria in `docs/PRD.md`. Use `docs/REPOS.md` to locate separate product checkouts and `docs/BOARD.md` for an optional work overview.

Tasks are editable Markdown documents. With repoctl, update the next step in place under `## Handoff` for `task resume <ID> --json`. From a separate product checkout, use the owning workspace's launcher or pass `--workspace-root <workspace>` to repoctl. For Tasks with other headings, open the workspace-relative path from `task show <ID> --summary --json`. [repoctl](https://github.com/humaningansalam/repoctl)

Copy only the documents the project needs, and replace their starter text with actual project information. Existing project contribution instructions and CI belong to that project.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for changes to these starting documents.
