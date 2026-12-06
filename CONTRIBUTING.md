# Contributing to Agent Handoff Template

This repository owns the workspace documents and agent entrypoints. CLI behavior and runtime tests belong in [repoctl](https://github.com/humaningansalam/repoctl).

Review changed guidance as a project author would: confirm the intended use is clear and relative links resolve. Try command examples affected by the change with the shared repoctl checkout; use a temporary workspace for examples that create or edit records. Check the resulting behavior and `git diff --check`.

For a public release of this starter, choose a new tag on the reviewed commit. GitHub provides source ZIP and tar archives for that tag. Try the Task example in an extracted copy, first with an editor and then with the supported repoctl version. Describe its document format and compatible runtime in the release notes. The v1.0.0 tag contains its own packaging workflow tied to that historical version.

Explain the problem, resulting guidance, and verification actually performed in the pull request. Squash-merge the reviewed change with a descriptive title, then delete its branch.
