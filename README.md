# Agent Handoff Template

Starting documents for a project and work that continues across sessions.

## Use in a project

Adapt `AGENTS.md` to the project's commands and working practices. Put its problem, intended outcome and acceptance criteria in `docs/PRD.md`. Use `docs/REPOS.md` to locate separate product checkouts and `docs/BOARD.md` for an optional work overview.

With repoctl, `task resume <ID> --json` reads the authored Handoff. Open a listed section with `task show <ID> --section <HEADING>` or the whole document with `task resume <ID> --full`. From a separate product checkout, use the owning workspace's launcher or pass `--workspace-root <workspace>`. [repoctl](https://github.com/humaningansalam/repoctl)

Copy only the documents the project needs, and replace their starter text with actual project information. Existing project contribution instructions and CI belong to that project.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for changes to these starting documents.
