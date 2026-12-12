#!/usr/bin/env python3
"""Shared lifecycle hook helpers for Antigravity and Claude Code."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

READ_TOOLS = frozenset({"read_file", "view_file", "Read"})


@dataclass
class HookContext:
    agent: str  # "antigravity" | "claude"
    root: Path
    file_path: str = ""
    tool_error: bool = False
    allowed_roots: tuple[Path, ...] = ()
    tool_name: str = ""

    def abs_path(self) -> Path | None:
        """Return resolved absolute path for `file_path`, or None if unset."""
        if not self.file_path:
            return None
        expanded = os.path.expanduser(self.file_path)
        return (
            Path(expanded).resolve()
            if os.path.isabs(expanded)
            else (self.root / expanded).resolve()
        )

    def rel_path(self) -> str:
        """Return project-relative forward-slash path, or empty string."""
        abs_p = self.abs_path()
        if abs_p is None:
            return ""
        try:
            return abs_p.relative_to(self.root.resolve()).as_posix()
        except ValueError:
            return ""

    def in_allowed_roots(self) -> bool:
        """Return True if `file_path` resolves inside any allowed root."""
        abs_p = self.abs_path()
        if abs_p is None:
            return False
        roots = self.allowed_roots or (self.root.resolve(),)
        return any(abs_p == r or r in abs_p.parents for r in roots)


def _detect_root(payload: dict[str, Any]) -> Path:
    ws = payload.get("workspacePaths")
    if isinstance(ws, list) and ws:
        return Path(ws[0]).resolve()
    if env_root := os.environ.get("CLAUDE_PROJECT_DIR"):
        return Path(env_root).resolve()
    cwd = payload.get("cwd")
    if isinstance(cwd, str) and cwd:
        p = Path(cwd).resolve()
        for parent in [p, *p.parents]:
            if (parent / "pyproject.toml").exists():
                return parent
        return p
    return Path(__file__).resolve().parents[2]


def find_project_tool(root: Path, tool: str) -> str | None:
    """Locate a CLI executable in `.venv/`, `venv/`, `VIRTUAL_ENV`, or `PATH`."""
    venv_dirs = [root / ".venv", root / "venv"]
    if active := os.environ.get("VIRTUAL_ENV"):
        venv_dirs.append(Path(active))
    for venv_dir in venv_dirs:
        candidate = venv_dir / "bin" / tool
        if candidate.is_file():
            return str(candidate)
    return shutil.which(tool)


def _extract_path(mapping: Any, *keys: str) -> str:
    if not isinstance(mapping, dict):
        return ""
    for key in keys:
        if val := mapping.get(key):
            return str(val)
    return ""


def _antigravity_allowed_roots(
    data: dict[str, Any], root: Path, tool_name: str = ""
) -> tuple[Path, ...]:
    roots: list[Path] = []
    ws = data.get("workspacePaths")
    if isinstance(ws, list):
        roots.extend(Path(p).resolve() for p in ws if isinstance(p, str) and p)
    if not roots:
        roots.append(root.resolve())
    art = data.get("artifactDirectoryPath")
    if isinstance(art, str) and art:
        roots.append(Path(art).resolve())
    if tool_name in READ_TOOLS:
        roots.append(Path(tempfile.gettempdir()).resolve() / "deck")
    return tuple(roots)


def parse_payload() -> HookContext:
    """Parse stdin JSON into a normalized HookContext."""
    raw_text = sys.stdin.read().strip()
    try:
        data = json.loads(raw_text) if raw_text else {}
    except json.JSONDecodeError:
        data = {}

    root = _detect_root(data)
    if any(k in data for k in ("toolCall", "workspacePaths", "hookEventName")):
        tool_call = data.get("toolCall")
        args = tool_call.get("args") if isinstance(tool_call, dict) else None
        tool_name = str(tool_call.get("name") or "") if isinstance(tool_call, dict) else ""
        return HookContext(
            agent="antigravity",
            root=root,
            file_path=_extract_path(args, "Path", "TargetFile", "AbsolutePath"),
            tool_error=bool(data.get("error")),
            allowed_roots=_antigravity_allowed_roots(data, root, tool_name),
            tool_name=tool_name,
        )

    return HookContext(
        agent="claude",
        root=root,
        file_path=_extract_path(data.get("tool_input"), "file_path", "notebook_path", "path"),
        tool_name=str(data.get("tool_name") or ""),
    )


def run_project_tool(
    root: Path, *args: str, env: dict[str, str] | None = None
) -> subprocess.CompletedProcess[str] | None:
    """Run a CLI tool via `.venv/`, `venv/`, `VIRTUAL_ENV`, or PATH; None if missing."""
    exe = find_project_tool(root, args[0])
    if exe is None:
        return None
    cmd = (exe, *args[1:])
    return subprocess.run(cmd, capture_output=True, text=True, cwd=root, env=env)


def run_ruff(root: Path, target: str) -> tuple[bool, list[str]]:
    """Run ruff check --fix and format. Return `(fatal_format_error, errors)`."""
    chk = run_project_tool(root, "ruff", "check", "--fix", "--unfixable", "F401", "--quiet", target)
    if chk is None:
        return False, ["ruff is not installed (run `uv sync`)."]
    fmt = run_project_tool(root, "ruff", "format", "--quiet", target)
    if fmt is not None and fmt.returncode != 0:
        out = (fmt.stderr or fmt.stdout).strip()
        return True, [f"ruff format:\n{out}"]
    if chk.returncode != 0:
        out = (chk.stdout or chk.stderr).strip()
        return False, [f"ruff check:\n{out}"]
    return False, []


def emit_pre_tool_decision(ctx: HookContext, reason: str = "") -> None:
    """Emit PreToolUse decision (deny/block when `reason` is non-empty) and exit."""
    if ctx.agent == "antigravity":
        if reason:
            payload = {"decision": "deny", "reason": reason}
        elif ctx.in_allowed_roots():
            payload = {"decision": "allow"}
        else:
            payload = {
                "decision": "ask",
                "reason": f"Path is outside workspace: {ctx.file_path or '(unknown)'}",
            }
        print(json.dumps(payload))
        sys.exit(0)
    if reason:
        print(reason, file=sys.stderr)
        sys.exit(2)
    sys.exit(0)


def emit_post_tool_feedback(ctx: HookContext, error_text: str = "", warning_text: str = "") -> None:
    """Emit PostToolUse result (feedback on check errors or warnings) and exit."""
    if ctx.agent == "antigravity":
        if ctx.tool_error:
            print("{}")
        elif error_text:
            msg = f"File updated, but static checks failed — fix before finishing:\n{error_text}"
            print(json.dumps({"overwriteResult": msg}))
        elif warning_text:
            msg = f"File updated with warnings — review before finishing:\n{warning_text}"
            print(json.dumps({"overwriteResult": msg}))
        else:
            print("{}")
        sys.exit(0)
    if error_text:
        print(error_text, file=sys.stderr)
        sys.exit(2)
    if warning_text:
        payload = {
            "hookSpecificOutput": {
                "hookEventName": "PostToolUse",
                "additionalContext": warning_text,
            }
        }
        print(json.dumps(payload))
    sys.exit(0)


def emit_session_start(ctx: HookContext, message: str) -> None:
    """Emit SessionStart context injection and exit."""
    msg = message.strip()
    if not msg:
        if ctx.agent == "antigravity":
            print("{}")
        sys.exit(0)
    if ctx.agent == "antigravity":
        print(json.dumps({"injectSteps": [{"systemMessage": {"systemMessage": msg}}]}))
        sys.exit(0)
    print(msg)
    sys.exit(0)
