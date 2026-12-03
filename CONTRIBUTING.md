# Contributing to Agent Handoff Template

Changes to the CLI belong in [repoctl](https://github.com/humaningansalam/repoctl). This repository owns only the reusable workspace skeleton and its guidance.

Read a changed document as a project author would. Check that the structure is complete without forcing optional folders, wording is actionable, relative links resolve, and examples match current repoctl behavior. Run:

```sh
bash -n scripts/repoctl
./scripts/repoctl check --json
```

The second command requires a discoverable repoctl checkout or `REPOCTL_HOME`. This repository has no product test suite. Do not add generated runtime state, product-specific evidence, or copied repoctl implementation files.

Open one PR for one logical change. Explain the problem, resulting workspace behavior, and checks actually performed. Squash-merge the reviewed PR with a descriptive title, then delete its branch.
