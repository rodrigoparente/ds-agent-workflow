#!/usr/bin/env python3
"""PostToolUse hook: formats/lints edited Python files, syncs notebooks, and checks specs."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    HookContext,
    emit_post_tool_feedback,
    find_project_tool,
    is_numbered_spec_rel,
    parse_payload,
    run_ruff,
    validate_spec_text,
)


def check_edited_file(ctx: HookContext) -> str:
    """Run static checks on edited Python or spec files and return error output."""
    if ctx.tool_error:
        return ""
    rel = ctx.rel_path()
    if not rel:
        return ""
    target = ctx.root / rel
    if not target.exists():
        return ""

    if is_numbered_spec_rel(rel):
        errs = validate_spec_text(target.read_text(encoding="utf-8"), rel)
        return "Spec validation failed:\n" + "\n".join(f"- {e}" for e in errs) if errs else ""

    if not rel.endswith(".py"):
        return ""

    if rel.startswith("notebooks/py/"):
        python_exe = find_project_tool(ctx.root, "python") or sys.executable
        r = subprocess.run(
            [python_exe, str(ctx.root / ".agents/tools/check_notebook.py"), str(target)],
            capture_output=True,
            text=True,
            cwd=ctx.root,
        )
        return (r.stdout + "\n" + r.stderr).strip() if r.returncode != 0 else ""

    _, errs = run_ruff(ctx.root, str(target))
    return f"Lint issues in {rel}:\n" + "\n".join(errs) if errs else ""


def main() -> None:
    ctx = parse_payload()
    emit_post_tool_feedback(ctx, check_edited_file(ctx))


if __name__ == "__main__":
    main()
