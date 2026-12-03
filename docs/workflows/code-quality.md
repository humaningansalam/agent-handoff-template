# Code quality

Read the relevant product documentation and implementation before changing code. Reuse established domain terms, module boundaries, types, units, error meaning, and generators. Keep shared behavior at its owning layer rather than copying it across callers.

Use the selected repository's existing formatter, lint, type, build, and test commands and versions. Inspect the combined change and affected consumers. Do not mask failures as successful defaults or empty results, and do not describe skipped or unrun checks as passing evidence.
