# Agent Handoff Template

A starter workspace with the basic structure for product work that may span repositories, sessions, or agents. It contains project-control documents and a launcher for the separate [repoctl](https://github.com/humaningansalam/repoctl) runtime; it does not embed repoctl source code.

## Workspace structure

```text
.
├── .cursor/rules/00-agent-os.mdc
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── PULL_REQUEST_TEMPLATE.md
├── .gitignore
├── .ignore
├── AGENTS.md
├── CLAUDE.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── scripts/
│   └── repoctl
├── repos/
│   └── README.md
└── docs/
    ├── README.md
    ├── PRD.md
    ├── REPOS.md
    ├── BOARD.md
    ├── repoctl.json
    ├── architecture/overview.md
    ├── specs/README.md
    ├── adr/README.md
    ├── research/README.md
    ├── evidence/README.md
    ├── archive/README.md
    ├── tasks/README.md
    ├── knowledge/README.md
    └── workflows/
        ├── README.md
        ├── INDEX.md
        └── code-quality.md
```

`repos/` holds the actual product Git checkout or checkouts. Git ignores their nested repository contents, while `.ignore` keeps them visible to compatible source-search tools. `docs/repoctl.json` starts with an empty repository list so the template repository itself is not mistaken for product code; `repo adopt` records real product checkouts.

The documents under `docs/` separate current requirements and architecture from detailed specifications, adopted decisions, investigations, verification evidence, work records, reusable conclusions, and repeated procedures. Remove any category the project will not use; do not fill it with generic examples. `docs/tasks/` contains guidance rather than a fixed body template—repoctl creates each Task document when needed.

`CLAUDE.md` and `.cursor/rules/00-agent-os.mdc` are thin adapters to `AGENTS.md`; keep project policy in `AGENTS.md` instead of duplicating it per agent tool. `.github/`, `CONTRIBUTING.md`, and `LICENSE` also maintain this template repository; adapt or replace them when creating a separately owned project.

## Start a project

1. Replace the starter text in `README.md`, `AGENTS.md`, `docs/PRD.md`, `docs/REPOS.md`, and `docs/architecture/overview.md`.
2. Clone or link the product repository under `repos/`, then register it with repoctl.
3. Set `REPOCTL_HOME` when repoctl is not discoverable from an ancestor `repoctl/` or `git/repoctl/` checkout.
4. Create a Task only when work needs a durable record or handoff.

```sh
./scripts/repoctl repo list --json
./scripts/repoctl repo adopt repos/main --id main --json
./scripts/repoctl task create "Describe the change" --start --json
```

The launcher resolves this workspace from its own location and invokes the separate repoctl checkout without embedding an absolute path. Existing product contribution instructions and CI remain authoritative for product work.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md).
