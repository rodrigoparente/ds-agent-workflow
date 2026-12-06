#!/usr/bin/env python3
"""Stop hook: runs pytest when Python files under src/ or tests/ changed."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    HookContext,
    emit_stop_decision,
    git_stdout,
    parse_payload,
    run_project_tool,
)

PYTEST_TIMEOUT = 120  # keep below the Stop hook timeout in settings.json / hooks.json


def _changed_python_paths(root: Path) -> list[str]:
    out = git_stdout(root, "status", "--porcelain", "-uall")
    if not out:
        return []
    paths: list[str] = []
    for line in out.splitlines():
        if len(line) < 4:
            continue
        path = line[3:].strip().split(" -> ")[-1].strip('"')
        if path.endswith(".py"):
            paths.append(path)
    return paths


def _should_run_tests(root: Path, changed: list[str]) -> bool:
    has_project_tests = (root / "tests").exists() and any((root / "tests").rglob("test_*.py"))
    return has_project_tests and any(p.startswith(("src/", "tests/")) for p in changed)


def _skip_stop(ctx: HookContext) -> bool:
    if ctx.stop_active:
        return True
    return (
        ctx.agent == "antigravity"
        and bool(ctx.termination_reason)
        and ctx.termination_reason != "NO_TOOL_CALL"
    )


def _run_pytest(root: Path) -> tuple[bool, str]:
    try:
        r = run_project_tool(root, "pytest", "-x", "-q", "tests", timeout=PYTEST_TIMEOUT)
    except subprocess.TimeoutExpired:
        return (
            True,
            f"Unit tests timed out after {PYTEST_TIMEOUT}s. Tell the user instead of retrying.",
        )
    if r is None:
        print("Warning: pytest is not installed; run `uv sync`.", file=sys.stderr)
        return (False, "")
    if r.returncode != 0:
        tail = "\n".join((r.stdout + "\n" + r.stderr).strip().splitlines()[-30:])
        msg = f"Unit tests failed (fix before finishing if you edited code this turn):\n{tail}"
        return (True, msg)
    return (False, "")


def check_tests_on_stop(ctx: HookContext) -> tuple[bool, str]:
    """Return (should_continue, reason). True means checks failed and agent must fix them."""
    if _skip_stop(ctx) or not (changed := _changed_python_paths(ctx.root)):
        return (False, "")
    if not _should_run_tests(ctx.root, changed):
        return (False, "")
    return _run_pytest(ctx.root)


def main() -> None:
    ctx = parse_payload()
    should_continue, reason = check_tests_on_stop(ctx)
    emit_stop_decision(ctx, should_continue, reason)


if __name__ == "__main__":
    main()
