# Contributing to Agent Handoff Template

This repository owns the workspace documents and agent entrypoints. CLI behavior and runtime tests belong in [repoctl](https://github.com/humaningansalam/repoctl).

## Verify a change

Run the same checks as [.github/workflows/ci.yml](.github/workflows/ci.yml) from the template root. The scripts use `../repoctl/scripts/repoctl` by default; set `REPOCTL` to another executable when needed.

```sh
python3 scripts/check_links.py
python3 scripts/check_authority.py
python3 scripts/test_authority.py
python3 scripts/smoke_test.py
python3 scripts/check_commands.py
../repoctl/scripts/repoctl --workspace-root . check --json
git diff --check
```

`check_links.py` validates relative Markdown links. `check_authority.py` reads `authority_paths` from `docs/repoctl.json` (falling back to `docs/PRD.md`, `docs/specs`, `docs/architecture`, and `docs/adr` when the key is absent) and rejects Task links and Task IDs in the normative text of those documents, while allowing fenced code and a non-normative `## Provenance` section; invalid path entries are reported as violations. `test_authority.py` covers custom categories, fallback, invalid paths, and deduplication. `smoke_test.py` copies the template to a temporary workspace and runs the Task, Knowledge, and Graph scenarios. `check_commands.py` executes the shell examples in the workspace documents against a temporary workspace.

Review changed guidance as a project author would: confirm the intended use is clear and relative links resolve. Try command examples affected by the change with the shared repoctl checkout; use a temporary workspace for examples that create or edit records. Check the resulting behavior and `git diff --check`.

## Release

Update `docs/template-contract.json` with the template version and compatible repoctl range when either changes. CI must be green on the reviewed commit before release.

`docs/template-contract.json` lists the template-owned `owned_paths`. `repoctl template sync --from <template> --dry-run` previews the forced update for an existing workspace; `--apply` writes it. Task files, Knowledge records, and PRD body content stay in place, while authority Task links move to the Board or `## Provenance`.

For a public release of this starter, choose a new tag on the reviewed commit. GitHub provides source ZIP and tar archives for that tag. Extract the release archive and run the same verification commands against the supported repoctl version. Describe the document format, template version, and compatible runtime in the release notes.

Explain the problem, resulting guidance, and verification actually performed in the pull request. Squash-merge the reviewed change with a descriptive title, then delete its branch.
