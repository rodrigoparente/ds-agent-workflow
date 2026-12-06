#!/usr/bin/env python3
"""SessionStart hook: ensures nbstripout is installed, checks tools, and lists open specs."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    emit_session_start,
    find_project_tool,
    git_stdout,
    open_spec_summaries,
    parse_payload,
    run_project_tool,
)


def _has_nbstripout_filter(root: Path) -> bool:
    out = git_stdout(root, "config", "--get", "filter.nbstripout.clean")
    return bool(out and out.strip())


def ensure_nbstripout_installed(root: Path) -> None:
    """Idempotently register nbstripout git filter in `.git/config`."""
    if (
        (root / ".git").exists()
        and shutil.which("git")
        and not _has_nbstripout_filter(root)
        and find_project_tool(root, "nbstripout") is not None
    ):
        run_project_tool(root, "nbstripout", "--install")


def _toolchain_warnings(root: Path) -> list[str]:
    warnings: list[str] = []
    missing = [
        t
        for t in ("ruff", "jupytext", "pytest", "nbstripout")
        if find_project_tool(root, t) is None
    ]
    if missing:
        warnings.append(f"Warning: missing workspace tools ({', '.join(missing)}); run `uv sync`.")
    if (root / ".git").exists() and shutil.which("git") and not _has_nbstripout_filter(root):
        warnings.append(
            "Warning: `nbstripout` git filter is not configured; run `uv run nbstripout --install`."
        )
    return warnings


def main() -> None:
    ctx = parse_payload()
    ensure_nbstripout_installed(ctx.root)
    messages = _toolchain_warnings(ctx.root)
    if open_specs := open_spec_summaries(ctx.root):
        messages.append(f"Open specs: {', '.join(open_specs)}")
    emit_session_start(ctx, "\n".join(messages))


if __name__ == "__main__":
    main()
