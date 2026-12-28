# Workspace documents

This directory contains the project's control documents. Product code and repository-local documentation stay in the registered product checkout or checkouts.

- `PRD.md` — product problem, intended outcome, scope, and acceptance criteria.
- `REPOS.md` — human-readable repository map and contribution entrypoints.
- `architecture/overview.md` — current component boundaries and important flows.
- `specs/` — detailed current requirements and designs adopted by the PRD.
- `adr/` — accepted architecture decisions and their consequences.
- `research/` — investigations that are not current authority until adopted.
- `BOARD.md` — optional links to active Tasks and deferred work.
- `tasks/` — durable work records; each Task owns its status and Handoff.
- `knowledge/` — independently authored reusable conclusions with sources.
- `workflows/` — repeated, risky, or order-sensitive procedures.
- `archive/` — `index.jsonl` lookup for archived Tasks; bodies live in root git history.
- `repoctl.json` — workspace settings read by repoctl, including `authority_paths` and the `docs_files` policy for files allowed in `docs/`.
- `template-contract.json` — template version and compatible repoctl range.

Keep only the categories the project actually uses. The starter README in each folder defines its boundary; replace it with project-specific material rather than generic examples. `docs/` contains current documents only: temporary verification output goes to `/tmp` or an ignored run folder, and the Task records the conclusion.

## Authority categories

Durable authority documents listed in `docs/repoctl.json` `authority_paths` do not link active Tasks; Tasks reference their requirement IDs or sections. Link active Tasks from `BOARD.md` and record verification conclusions in Tasks. `authority_paths` is an array of workspace-relative file or directory paths; directories are scanned recursively for `.md` files. The starter explicitly lists `docs/PRD.md`, `docs/specs`, `docs/architecture`, and `docs/adr`; when the key is absent, repoctl and the authority check fall back to those four paths.

To add a new authority category: create the folder, add its path to `authority_paths` in `docs/repoctl.json`, and add one index line for it in this `docs/README.md`. Invalid `authority_paths` entries are reported as warnings/violations instead of being ignored.
