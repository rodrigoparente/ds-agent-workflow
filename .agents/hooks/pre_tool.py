#!/usr/bin/env python3
"""PreToolUse hook: blocks Antigravity and Claude Code from accessing secrets or raw .ipynb files."""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import HookContext, emit_pre_tool_decision, parse_payload  # noqa: E402

ALLOWED_ENV_TEMPLATES = {".env.example", ".env.template"}


def _is_secret_env(name: str) -> bool:
    return (name == ".env" or name.startswith(".env.")) and name not in ALLOWED_ENV_TEMPLATES


def denial_reason(ctx: HookContext) -> str:
    """Return a denial message if `ctx.file_path` is restricted, else empty string."""
    if not ctx.file_path:
        return ""
    expanded = os.path.expanduser(ctx.file_path)
    raw_name = Path(expanded).name
    abs_p = (
        Path(expanded).resolve() if os.path.isabs(expanded) else (ctx.root / expanded).resolve()
    )

    if _is_secret_env(raw_name) or _is_secret_env(abs_p.name):
        return f"Blocked access to secret file {raw_name} (per AGENTS.md)."

    ssh_dir = (Path.home() / ".ssh").resolve()
    if abs_p == ssh_dir or ssh_dir in abs_p.parents:
        return "Blocked access to ~/.ssh (per AGENTS.md)."

    rel = ctx.rel_path()
    if rel.startswith("notebooks/") and rel.endswith(".ipynb"):
        return (
            f"Blocked direct access to {rel}. Edit notebooks/py/<NN-name>.py "
            "or inspect outputs via `uv run --no-sync python .agents/tools/nb_summary.py`."
        )
    return ""


def main() -> None:
    ctx = parse_payload()
    emit_pre_tool_decision(ctx, denial_reason(ctx))


if __name__ == "__main__":
    main()
