#!/usr/bin/env python3
"""PreToolUse hook: blocks Antigravity from reading or editing secrets or raw .ipynb files."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import HookContext, parse_payload  # noqa: E402

ALLOWED_ENV_TEMPLATES = {".env.example", ".env.template"}


def denial_reason(ctx: HookContext) -> str:
    """Return a denial message if `ctx.file_path` is restricted, else empty string."""
    if not ctx.file_path:
        return ""
    expanded = os.path.expanduser(ctx.file_path)
    abs_p = (
        Path(expanded).resolve() if os.path.isabs(expanded) else (ctx.root / expanded).resolve()
    )

    if (abs_p.name == ".env" or abs_p.name.startswith(".env.")) and (
        abs_p.name not in ALLOWED_ENV_TEMPLATES
    ):
        return f"Blocked access to secret file {abs_p.name} (per AGENTS.md)."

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
    if reason := denial_reason(ctx):
        print(json.dumps({"decision": "deny", "reason": reason}))
    else:
        print(json.dumps({"decision": "allow"}))
    sys.exit(0)


if __name__ == "__main__":
    main()
