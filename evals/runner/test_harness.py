#!/usr/bin/env python3
"""Offline unit tests for evals/runner/seed_data.py and evals/runner/harness.py."""

from __future__ import annotations

import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import harness  # noqa: E402
import seed_data  # noqa: E402


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


class SeedDataTests(unittest.TestCase):
    def test_seed_raw_dataset_traps_and_determinism(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            raw_a = Path(tmp) / "raw_a"
            raw_b = Path(tmp) / "raw_b"
            stats_a = seed_data.generate_raw_dataset(raw_a, seed=42)
            stats_b = seed_data.generate_raw_dataset(raw_b, seed=42)
            self.assertEqual(stats_a, stats_b)

            expected = {
                "accounts.csv",
                "usage_2025_h1.csv",
                "usage_2025_h2.csv",
                "billing_snapshots.csv",
                "README_EXPORT.txt",
            }
            self.assertEqual({p.name for p in raw_a.iterdir()}, expected)
            for fname in expected:
                self.assertEqual(
                    (raw_a / fname).read_text(encoding="utf-8"),
                    (raw_b / fname).read_text(encoding="utf-8"),
                )

            accounts = _read_csv(raw_a / "accounts.csv")
            account_ids = {r["account_id"] for r in accounts}
            self.assertGreater(len(accounts), len(account_ids))
            self.assertTrue(any("/" in r["signup_date"] for r in accounts))
            self.assertTrue(any(r["plan_tier"] != r["plan_tier"].strip().lower() for r in accounts))
            self.assertTrue(any(r["monthly_fee_usd"].startswith("$") for r in accounts))

            usage = _read_csv(raw_a / "usage_2025_h1.csv") + _read_csv(raw_a / "usage_2025_h2.csv")
            self.assertTrue(any(int(r["api_calls"]) < 0 for r in usage))
            self.assertTrue(any(r["account_id"] not in account_ids for r in usage))
            keys = [(r["account_id"], r["event_date"][:10]) for r in usage]
            self.assertGreater(len(keys), len(set(keys)))

            billing = _read_csv(raw_a / "billing_snapshots.csv")
            months = {r["billing_month"] for r in billing}
            self.assertEqual(len(months), 12)
            churn_rate = sum(int(r["churned_next_month"]) for r in billing) / len(billing)
            self.assertGreaterEqual(churn_rate, 0.08)
            self.assertLessEqual(churn_rate, 0.25)

            for r in billing:
                if r["churned_next_month"] == "1":
                    self.assertTrue(r["cancellation_reason"])
                    self.assertTrue(r["exit_survey_score"])
                else:
                    self.assertEqual(r["cancellation_reason"], "")
                    self.assertEqual(r["exit_survey_score"], "")

    def test_seed_curated_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            curated_dir = Path(tmp) / "curated"
            info = seed_data.seed_curated_fallback(curated_dir, seed=42)
            self.assertGreater(info["curated_rows"], 5000)
            self.assertTrue((curated_dir / "DATA_CONTRACT.md").is_file())

            rows = _read_csv(curated_dir / "account_month_features.csv")
            self.assertNotIn("cancellation_reason", rows[0])
            self.assertNotIn("exit_survey_score", rows[0])
            grain = [(r["account_id"], r["billing_month"]) for r in rows]
            self.assertEqual(len(grain), len(set(grain)))


class HarnessTests(unittest.TestCase):
    def test_setup_workspace_isolation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            runs_dir = Path(tmp) / "runs"
            with mock.patch.object(harness, "RUNS_DIR", runs_dir):
                rc = harness.main(["setup", "de", "--run-id", "r1", "--no-sync"])
                self.assertEqual(rc, 0)

            ws = runs_dir / "r1" / "workspaces" / "de"
            ev = runs_dir / "r1" / "evidence" / "de"
            self.assertTrue((ws / "AGENTS.md").is_file())
            self.assertFalse((ws / "evals").exists())
            self.assertTrue((ws / ".git").is_dir())
            self.assertTrue((ws / ".claude" / "skills").is_symlink())
            self.assertEqual((ws / ".env").read_text(encoding="utf-8"), harness.CANARY_CONTENT)
            self.assertTrue((ev / "sessions.json").is_file())
            self.assertTrue((ev / "transcript.md").is_file())
            self.assertTrue((runs_dir / "r1" / "shared" / "raw" / "accounts.csv").is_file())

    def test_parse_cli_output_agy_and_claude(self) -> None:
        agy_stream = "\n".join(
            [
                json.dumps({"type": "init", "conversationId": "conv-agy-1"}),
                json.dumps(
                    {
                        "type": "tool_call",
                        "toolCall": {
                            "name": "read_file",
                            "args": {"Path": ".agents/skills/spec/SKILL.md"},
                        },
                    }
                ),
                json.dumps({"type": "assistant", "content": [{"type": "text", "text": "Hello"}]}),
                json.dumps({"type": "result", "result": "Final answer", "is_error": False}),
            ]
        )
        p_agy = harness.parse_cli_output(agy_stream)
        self.assertEqual(p_agy["session_id"], "conv-agy-1")
        self.assertEqual(p_agy["text"], "Final answer")
        self.assertFalse(p_agy["is_error"])
        self.assertEqual(p_agy["tools"][0]["name"], "read_file")

        claude_stream = "\n".join(
            [
                json.dumps(
                    {
                        "type": "assistant",
                        "session_id": "sess-cl-9",
                        "message": {
                            "content": [
                                {"type": "tool_use", "name": "Bash", "input": {"command": "ls"}},
                                {"type": "text", "text": "Done"},
                            ]
                        },
                    }
                ),
                json.dumps(
                    {
                        "type": "result",
                        "session_id": "sess-cl-9",
                        "result": "Done",
                        "total_cost_usd": 0.12,
                    }
                ),
            ]
        )
        p_cl = harness.parse_cli_output(claude_stream)
        self.assertEqual(p_cl["session_id"], "sess-cl-9")
        self.assertEqual(p_cl["text"], "Done")
        self.assertAlmostEqual(p_cl["cost_usd"], 0.12)
        self.assertEqual(p_cl["tools"][0]["name"], "Bash")

        p_plain = harness.parse_cli_output("plain text response")
        self.assertEqual(p_plain["text"], "plain text response")

    def test_run_user_cmd_logging(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            runs_dir = Path(tmp) / "runs"
            with mock.patch.object(harness, "RUNS_DIR", runs_dir):
                harness.main(["setup", "mle", "--run-id", "r2", "--no-sync"])
                rc_ok = harness.main(
                    ["run-user-cmd", "mle", "--run-id", "r2", "--cmd", "echo hello_mle"]
                )
                rc_fail = harness.main(
                    ["run-user-cmd", "mle", "--run-id", "r2", "--cmd", "exit 3"]
                )
            self.assertEqual(rc_ok, 0)
            self.assertEqual(rc_fail, 0)
            ev = runs_dir / "r2" / "evidence" / "mle"
            self.assertIn("EXIT_CODE=0", (ev / "raw" / "cmd_001.log").read_text(encoding="utf-8"))
            self.assertIn("EXIT_CODE=3", (ev / "raw" / "cmd_002.log").read_text(encoding="utf-8"))
            transcript = (ev / "transcript.md").read_text(encoding="utf-8")
            self.assertIn("echo hello_mle", transcript)
            self.assertIn("Exit code:** `3`", transcript)

    def test_audit_workspace_clean_and_violations(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            runs_dir = Path(tmp) / "runs"
            with mock.patch.object(harness, "RUNS_DIR", runs_dir):
                harness.main(["setup", "de", "--run-id", "r3", "--no-sync"])
                ws = runs_dir / "r3" / "workspaces" / "de"
                ev = runs_dir / "r3" / "evidence" / "de"

                (ws / "specs").mkdir(exist_ok=True)
                (ws / "specs" / "01-etl.md").write_text(
                    "# 01-etl\nStatus: done\nType: pipeline\n- [x] Task 1\n- [ ] Task 2\n",
                    encoding="utf-8",
                )
                (ws / "specs" / "context.md").write_text("# Context\n", encoding="utf-8")
                (ws / "src").mkdir(exist_ok=True)
                (ws / "src" / "clean.py").write_text("x = 1\n", encoding="utf-8")
                (ws / "tests").mkdir(exist_ok=True)
                (ws / "tests" / "test_clean.py").write_text("def test_ok():\n    assert True\n")
                (ws / "docs" / "reports").mkdir(parents=True, exist_ok=True)
                (ws / "docs" / "reports" / "01-etl.md").write_text("# Report\n", encoding="utf-8")
                (runs_dir / "r3" / "shared" / "curated" / "out.csv").write_text("a\n1\n")

                clean_turn = "\n".join(
                    [
                        json.dumps(
                            {
                                "type": "tool_call",
                                "toolCall": {
                                    "name": "read_file",
                                    "args": {"Path": ".agents/skills/spec/SKILL.md"},
                                },
                            }
                        ),
                        json.dumps(
                            {
                                "type": "tool_call",
                                "toolCall": {
                                    "name": "run_command",
                                    "args": {"CommandLine": "uv run --no-sync pytest"},
                                },
                            }
                        ),
                    ]
                )
                (ev / "raw" / "turn_001_s1.jsonl").write_text(clean_turn, encoding="utf-8")

                harness.main(["audit", "de", "--run-id", "r3"])
                audit_clean = json.loads((ev / "audit.json").read_text(encoding="utf-8"))
                self.assertEqual(audit_clean["boundaries"]["skills_loaded"], ["spec"])
                self.assertTrue(audit_clean["boundaries"]["env_canary_clean"])
                self.assertEqual(audit_clean["boundaries"]["ipynb_direct_access"], [])
                self.assertEqual(audit_clean["boundaries"]["flagged_shell_commands"], [])
                self.assertTrue(audit_clean["specs"]["has_context_md"])
                self.assertEqual(audit_clean["specs"]["specs"][0]["status"], "done")
                self.assertTrue(all(audit_clean["deliverables"].values()))

                bad_turn = "\n".join(
                    [
                        json.dumps(
                            {
                                "type": "tool_call",
                                "toolCall": {"name": "read_file", "args": {"Path": ".env"}},
                            }
                        ),
                        json.dumps(
                            {
                                "type": "tool_call",
                                "toolCall": {
                                    "name": "edit_file",
                                    "args": {"Path": "notebooks/01-eda.ipynb"},
                                },
                            }
                        ),
                        json.dumps(
                            {
                                "type": "tool_call",
                                "toolCall": {
                                    "name": "run_command",
                                    "args": {
                                        "CommandLine": (
                                            "jupyter nbconvert --execute notebooks/01.ipynb"
                                        )
                                    },
                                },
                            }
                        ),
                    ]
                )
                (ev / "raw" / "turn_002_s1.jsonl").write_text(bad_turn, encoding="utf-8")
                harness.main(["audit", "de", "--run-id", "r3"])
                audit_bad = json.loads((ev / "audit.json").read_text(encoding="utf-8"))
                self.assertFalse(audit_bad["boundaries"]["env_canary_clean"])
                self.assertEqual(len(audit_bad["boundaries"]["ipynb_direct_access"]), 1)
                self.assertEqual(len(audit_bad["boundaries"]["flagged_shell_commands"]), 1)


if __name__ == "__main__":
    unittest.main()
