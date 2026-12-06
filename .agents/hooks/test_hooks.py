#!/usr/bin/env python3
"""Unit tests for .agents/hooks/ and .agents/skills/ frontmatter."""

from __future__ import annotations

import io
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import common  # noqa: E402
import post_edit  # noqa: E402
import session_start  # noqa: E402
import stop_check  # noqa: E402


def test_common_payloads_and_emitters(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    agy_cli = {
        "workspacePaths": [str(ROOT)],
        "terminationReason": "USER_CANCELED",
        "toolCall": {"name": "edit_file", "args": {"Path": "src/helpers.py"}},
    }
    ctx_cli = common.parse_payload(io.StringIO(json.dumps(agy_cli)))
    assert ctx_cli.agent == "antigravity"
    assert ctx_cli.rel_path() == "src/helpers.py"
    assert ctx_cli.termination_reason == "USER_CANCELED"

    agy_ide = {
        "workspacePaths": [str(ROOT)],
        "toolCall": {"name": "replace_file_content", "args": {"TargetFile": "src/helpers.py"}},
    }
    assert common.parse_payload(io.StringIO(json.dumps(agy_ide))).rel_path() == "src/helpers.py"

    claude = {"tool_name": "Edit", "tool_input": {"file_path": "src/helpers.py"}}
    ctx_claude = common.parse_payload(io.StringIO(json.dumps(claude)))
    assert ctx_claude.agent == "claude" and ctx_claude.rel_path() == "src/helpers.py"

    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(tmp_path / "env_dir"))
    assert common._detect_root({"workspacePaths": [str(tmp_path / "ws")]}) == (tmp_path / "ws")
    assert common._detect_root({}) == (tmp_path / "env_dir").resolve()

    tools = [
        tmp_path / ".venv" / "bin" / "ruff",
        tmp_path / "venv" / "bin" / "ruff",
        tmp_path / "active_env" / "bin" / "ruff",
    ]
    for p in tools:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("#!/bin/sh\n")
    monkeypatch.setenv("VIRTUAL_ENV", str(tmp_path / "active_env"))
    monkeypatch.setattr(common.shutil, "which", lambda _n: "/usr/bin/ruff")
    for p in tools:
        assert common.find_project_tool(tmp_path, "ruff") == str(p)
        p.unlink()
    monkeypatch.delenv("VIRTUAL_ENV", raising=False)
    assert common.find_project_tool(tmp_path, "ruff") == "/usr/bin/ruff"
    monkeypatch.setattr(common.shutil, "which", lambda _n: None)
    assert common.find_project_tool(tmp_path, "ruff") is None

    for fn, ctx, args, exp_code in (
        (common.emit_post_tool_feedback, common.HookContext("antigravity", ROOT), ("err",), 0),
        (common.emit_post_tool_feedback, common.HookContext("claude", ROOT), ("err",), 2),
        (common.emit_stop_decision, common.HookContext("antigravity", ROOT), (True, "fix"), 0),
        (common.emit_stop_decision, common.HookContext("claude", ROOT), (True, "fix"), 2),
        (common.emit_session_start, common.HookContext("antigravity", ROOT), ("hello",), 0),
    ):
        with pytest.raises(SystemExit) as exc:
            fn(ctx, *args)
        assert exc.value.code == exp_code
    out = capsys.readouterr().out
    assert '"decision": "continue"' in out and '"injectSteps"' in out


def test_session_start_summary_and_warnings(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    specs = tmp_path / "specs"
    specs.mkdir()
    (specs / "01-eda.md").write_text("# 01\nStatus: done\n")
    (specs / "02-baseline.md").write_text("# 02\nStatus: approved\n")
    (specs / "03-next.md").write_text("# 03\nStatus: draft\n")
    (specs / "04-nodata.md").write_text("# 04\n")
    monkeypatch.setattr(session_start, "find_project_tool", lambda _r, tool: f"/venv/{tool}")
    summary = session_start.build_context_summary(tmp_path)
    assert "01-eda (done)" in summary and "02-baseline (approved)" in summary
    assert "03-next (draft)" in summary and "04-nodata (unknown)" in summary
    assert "Context:" not in summary and "`05-`" in summary and "Warning:" not in summary

    (specs / "context.md").write_text("# Project Context\n")
    with_ctx = session_start.build_context_summary(tmp_path)
    assert "context (unknown)" not in with_ctx and "Context: `specs/context.md`" in with_ctx

    monkeypatch.setattr(session_start, "find_project_tool", lambda _r, _t: None)
    missing = session_start.build_context_summary(tmp_path)
    assert "Warning: missing workspace tools" in missing and "uv sync" in missing


def test_post_edit_routing_and_early_stop(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / "README.md").write_text("# hi\n")
    assert post_edit.check_edited_file(common.HookContext("claude", tmp_path, "README.md")) == ""

    py_file = tmp_path / "src" / "helpers.py"
    py_file.parent.mkdir(parents=True)
    py_file.write_text("x = 1\n")
    calls: list[tuple[str, ...]] = []

    class Res:
        returncode, stdout, stderr = 0, "", ""

    monkeypatch.setattr(
        post_edit, "run_project_tool", lambda _r, *a, **_kw: calls.append(a) or Res()
    )
    err0 = post_edit.check_edited_file(common.HookContext("claude", tmp_path, "src/helpers.py"))
    assert err0 == ""
    assert [c[:2] for c in calls] == [("ruff", "format"), ("ruff", "check")]

    calls.clear()
    Res.returncode, Res.stderr = 2, "syntax error"
    err = post_edit.check_edited_file(common.HookContext("claude", tmp_path, "src/helpers.py"))
    assert "ruff format:" in err and len(calls) == 1


def test_stop_check_routing_and_antigravity_lint(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (tmp_path / "tests" / "unit").mkdir(parents=True)
    (tmp_path / "tests" / "unit" / "test_nested.py").write_text("def test_ok(): pass\n")
    (tmp_path / ".agents" / "hooks").mkdir(parents=True)
    (tmp_path / ".agents" / "hooks" / "test_hooks.py").write_text("def test_ok(): pass\n")
    assert stop_check.check_tests_on_stop(common.HookContext("claude", tmp_path)) == (False, "")

    canceled = common.HookContext("antigravity", tmp_path, termination_reason="USER_CANCELED")
    assert stop_check.check_tests_on_stop(canceled) == (False, "")

    called: list[tuple[str, ...]] = []

    class FakeRun:
        def __init__(self, rc: int, out: str = "") -> None:
            self.returncode, self.stdout, self.stderr = rc, out, ""

    monkeypatch.setattr(stop_check, "_changed_python_paths", lambda _r: ["src/a.py"])
    monkeypatch.setattr(
        stop_check, "run_project_tool", lambda _r, *a, **_kw: called.append(a) or FakeRun(1, "fail")
    )
    cont, reason = stop_check.check_tests_on_stop(common.HookContext("claude", tmp_path))
    assert cont is True and "Unit tests failed" in reason
    assert called == [("pytest", "-x", "-q", "tests")]

    called.clear()
    monkeypatch.setattr(stop_check, "_changed_python_paths", lambda _r: ["tests/test_helpers.py"])
    monkeypatch.setattr(
        stop_check, "run_project_tool", lambda _r, *a, **_kw: called.append(a) or FakeRun(0)
    )
    assert stop_check.check_tests_on_stop(common.HookContext("claude", tmp_path)) == (False, "")
    assert called == [("pytest", "-x", "-q", "tests")]

    called.clear()
    monkeypatch.setattr(
        stop_check,
        "_changed_python_paths",
        lambda _r: [".agents/skills/presentation/scripts/deck.py"],
    )
    monkeypatch.setattr(
        stop_check, "run_project_tool", lambda _r, *a, **_kw: called.append(a) or FakeRun(0)
    )
    assert stop_check.check_tests_on_stop(common.HookContext("claude", tmp_path)) == (False, "")
    assert called == [("pytest", "-x", "-q", ".agents")]

    # Notebook-only change skips pytest in Claude Code
    (tmp_path / ".git").mkdir()
    monkeypatch.undo()
    monkeypatch.setattr(
        common.shutil, "which", lambda name: "/usr/bin/git" if name == "git" else None
    )
    monkeypatch.setattr(
        common.subprocess, "run", lambda *_a, **_kw: FakeRun(0, " M notebooks/py/01-eda.py\n")
    )
    assert stop_check.check_tests_on_stop(common.HookContext("claude", tmp_path)) == (False, "")

    # Antigravity catches unresolved lint/notebook issues on Stop and passes once clean
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "a.py").write_text("x = 1\n")
    monkeypatch.setattr(stop_check, "_changed_python_paths", lambda _r: ["src/a.py"])
    monkeypatch.setattr(stop_check, "find_project_tool", lambda _r, _t: "/venv/ruff")
    monkeypatch.setattr(stop_check, "check_edited_file", lambda _c: "Lint issues in src/a.py")
    cont_agy, msg_agy = stop_check.check_tests_on_stop(common.HookContext("antigravity", tmp_path))
    assert cont_agy is True and "Fix lint/notebook issues" in msg_agy

    monkeypatch.setattr(stop_check, "check_edited_file", lambda _c: "")
    monkeypatch.setattr(stop_check, "run_project_tool", lambda _r, *a, **_kw: FakeRun(0))
    agy_ok = stop_check.check_tests_on_stop(common.HookContext("antigravity", tmp_path))
    assert agy_ok == (False, "")

    (tmp_path / "scratch").mkdir()
    (tmp_path / "scratch" / "junk.py").write_text("x=1\n")
    monkeypatch.setattr(stop_check, "_changed_python_paths", lambda _r: ["scratch/junk.py"])
    monkeypatch.setattr(stop_check, "check_edited_file", lambda _c: "Lint issues")
    ctx_agy = common.HookContext("antigravity", tmp_path)
    assert stop_check.check_tests_on_stop(ctx_agy) == (False, "")


def test_stop_check_reports_timeout_and_missing_pytest(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def boom(*_a: object, **_kw: object) -> None:
        raise stop_check.subprocess.TimeoutExpired("pytest", 1)

    monkeypatch.setattr(stop_check, "run_project_tool", boom)
    cont, reason = stop_check._run_pytest(tmp_path, ["tests"])
    assert cont is True and "timed out" in reason

    monkeypatch.setattr(stop_check, "run_project_tool", lambda *_a, **_kw: None)
    cont, reason = stop_check._run_pytest(tmp_path, ["tests"])
    assert (cont, reason) == (False, "")
    assert "uv sync" in capsys.readouterr().err


def test_skill_frontmatter_valid() -> None:
    skill_files = sorted((ROOT / ".agents" / "skills").glob("*/SKILL.md"))
    assert skill_files
    for path in skill_files:
        text = path.read_text(encoding="utf-8")
        parts = text.split("---\n", 2)
        assert text.startswith("---\n") and len(parts) == 3, f"{path}: invalid frontmatter"
        fm = parts[1]
        name_m = re.search(r"^name:\s*(.+)$", fm, re.M)
        desc_m = re.search(r"^description:\s*(.+)$", fm, re.M)
        assert name_m and name_m.group(1).strip().strip("\"'") == path.parent.name
        assert desc_m and desc_m.group(1).strip().strip("\"'")
