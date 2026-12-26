from __future__ import annotations

import contextlib
import io
import json
import tempfile
from pathlib import Path

import check_authority as authority


def write(root: Path, relative: str, text: str) -> Path:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def write_settings(root: Path, settings: dict) -> None:
    write(root, "docs/repoctl.json", json.dumps(settings))


def run(root: Path) -> tuple[int, str]:
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        code = authority.run(root)
    return code, output.getvalue()


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="authority-paths-test-") as temporary:
        base = Path(temporary)

        custom = base / "custom"
        write_settings(custom, {"authority_paths": ["docs/PRD.md", "docs/security"]})
        write(custom, "docs/PRD.md", "# PRD\n\nNo task link.\n")
        write(custom, "docs/security/policy.md", "# Security\n\nSee [Task](../tasks/T-20261206120000Z.md).\n")
        write(custom, "docs/specs/spec.md", "# Spec\n\nSee [Task](../tasks/T-20261206120000Z.md).\n")
        code, output = run(custom)
        assert code == 1, output
        assert "docs/security/policy.md:3" in output and "docs/specs/spec.md" not in output, output

        fallback = base / "fallback"
        for relative in ("docs/PRD.md", "docs/specs/a.md", "docs/architecture/b.md", "docs/adr/c.md", "docs/security/d.md"):
            write(fallback, relative, "# Doc\n\n[Task](../tasks/T-20261206120000Z.md)\n")
        for settings in (None, {"repositories": []}):
            if settings is None:
                (fallback / "docs/repoctl.json").unlink(missing_ok=True)
            else:
                write_settings(fallback, settings)
            code, output = run(fallback)
            assert code == 1, output
            assert "Checked 4 authority documents; 4 Task reference(s)" in output, output
            assert "docs/security/d.md" not in output, output

        invalid = base / "invalid"
        write_settings(invalid, {"authority_paths": ["/etc/security", "../outside", "docs/missing", 123, ""]})
        code, output = run(invalid)
        assert code == 1, output
        assert output.count("VIOLATION authority_config_invalid:") == 5, output
        assert "workspace-relative" in output and "escapes the workspace" in output
        assert "does not exist" in output and "non-empty" in output, output

        nested = base / "nested"
        write_settings(nested, {"authority_paths": ["docs/specs", "docs/specs/security", "docs/specs/security/b.md"]})
        write(nested, "docs/specs/a.md", "# A\n\n[Task](../tasks/T-20261206120000Z.md)\n")
        write(nested, "docs/specs/security/b.md", "# B\n\n[Task](../../tasks/T-20261206120000Z.md)\n")
        code, output = run(nested)
        assert code == 1, output
        assert "Checked 2 authority documents; 2 Task reference(s)" in output, output
        assert output.count("docs/specs/security/b.md") == 1, output

        aligned = base / "aligned"
        write_settings(aligned, {"authority_paths": ["docs/security"]})
        write(
            aligned, "docs/security/fences.md",
            "# Security\n\n[Live](../tasks/T-20261206120000Z.md)\n\n```md\n"
            "[Task](../tasks/T-20261206120000Z.md)\n```\n\n## Provenance\n\n"
            "[Old](../tasks/T-20261206120000Z.md)\n",
        )
        code, output = run(aligned)
        assert code == 1 and "fences.md:3:" in output, output
        assert "fences.md:6:" not in output and "fences.md:11:" not in output, output

        paths = base / "paths"
        write_settings(paths, {"authority_paths": ["docs/security"]})
        write(paths, "docs/security/policy.md", "# Security\n\n[Evidence](../repos/app/T-20261206120000Z-run/result.json)\n")
        code, output = run(paths)
        assert code == 0 and "0 Task reference(s)" in output, output

        (base / "broken").mkdir()
        write(base / "broken", "docs/repoctl.json", "{broken")
        code, output = run(base / "broken")
        assert code == 1 and "authority_config_invalid" in output, output

    print("Authority path tests passed: custom category, fallback, invalid paths, dedupe.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
