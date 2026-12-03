# Knowledge

Knowledge is an independently authored fact, decision, invariant, or explanation worth reusing after the current Task ends. It is not an automatic copy of Task history.

```sh
./scripts/repoctl knowledge add --workspace --claim "Reusable conclusion" --source docs/PRD.md --json
./scripts/repoctl knowledge query --workspace "conclusion" --json
```

Use sources that support the claim and applicability paths that identify where it matters. Add a replacement link when a later record corrects an earlier one. Do not create a Knowledge record merely because a Task was completed.
