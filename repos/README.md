# Product repositories

Clone product repositories into separate Git checkouts here, usually `repos/main/` or `repos/<name>/`. Each checkout keeps its own Git history, README, contribution instructions, tests, and delivery configuration.

Record the repository map in [docs/REPOS.md](../docs/REPOS.md) and register the checkouts through the [shared repoctl runtime](../README.md#use-repoctl).

Search and run product checks in the selected checkout. From the workspace root, `rg --files repos/main` searches that product repository while respecting its ignore rules.
