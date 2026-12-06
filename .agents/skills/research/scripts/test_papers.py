#!/usr/bin/env python3
"""Unit tests for .agents/skills/research/scripts/papers.py."""

from __future__ import annotations

import sys
import urllib.error
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import papers  # noqa: E402


def test_papers_arxiv_parsing(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    xml = (
        b'<?xml version="1.0" encoding="UTF-8"?>'
        b'<feed xmlns="http://www.w3.org/2005/Atom"><entry>'
        b"<id>http://arxiv.org/abs/2401.00001v1</id><published>2024-01-01T00:00:00Z</published>"
        b"<title>Test Paper</title><summary>Short abstract.</summary>"
        b"<author><name>Ada Lovelace</name></author></entry></feed>"
    )
    monkeypatch.setattr(papers, "get", lambda _url: xml)
    papers.search_arxiv("test", 1)
    out = capsys.readouterr().out
    assert "Test Paper (2024)" in out and "Ada Lovelace" in out and "arXiv:2401.00001v1" in out

    def http_err(_url: str) -> bytes:
        raise urllib.error.HTTPError(_url, 429, "Too Many Requests", {}, None)

    monkeypatch.setattr(papers, "get", http_err)
    for src, expect_s2_hint in (("arxiv", False), ("s2", True)):
        monkeypatch.setattr(sys, "argv", ["papers.py", "search", "test", "--source", src])
        with pytest.raises(SystemExit) as exc:
            papers.main()
        assert exc.value.code == 1
        err = capsys.readouterr().err
        assert ("Semantic Scholar" in err) is expect_s2_hint
