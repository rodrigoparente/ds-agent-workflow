#!/usr/bin/env python3
"""Unit tests for .agents/skills/presentation/scripts/deck.py."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

SKILL_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))


def test_presentation_deck_and_validation(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    pytest.importorskip("pptx")
    import deck
    from pptx.oxml.ns import qn

    assert deck.default_output_path(Path("docs/presentations/json/q4-review.json")) == Path(
        "docs/presentations/q4-review.pptx"
    )
    assert deck.default_output_path(Path("docs/presentations/q4-review/slides.json")) == Path(
        "docs/presentations/q4-review/q4-review.pptx"
    )
    assert deck.default_output_path(Path("custom/demo.json")) == Path("custom/demo.pptx")

    (tmp_path / "pyproject.toml").write_text('[project]\nname = "x"\n')
    fig = tmp_path / "docs" / "figures" / "01_roc.png"
    fig.parent.mkdir(parents=True)
    fig.write_bytes(b"png")
    json_dir = tmp_path / "docs" / "presentations" / "json"
    json_dir.mkdir(parents=True)
    assert deck._resolve_image(json_dir, "docs/figures/01_roc.png") == fig

    example_path = SKILL_DIR / "assets" / "example.json"
    spec = json.loads(example_path.read_text(encoding="utf-8"))
    deck.check(spec, example_path.parent)
    assert capsys.readouterr().out == ""
    prs = deck.build(spec, example_path.parent)
    assert len(prs.slides) == len(spec["slides"]) + 1
    assert spec["slides"][-1]["type"] == "thanks"
    for slide in list(prs.slides)[1:]:
        assert spec["title"] not in [sh.text_frame.text for sh in slide.shapes if sh.has_text_frame]

    code_spec = {
        "title": "Code Demo",
        "notes": "Opening.",
        "slides": [
            {
                "type": "content",
                "title": "Snippet",
                "code": {"start_line": 10, "highlight": [11], "snippet": "def f():\n    return 1"},
                "notes": "Code slide.",
            },
            {"type": "thanks", "title": "Obrigado", "notes": "Closing."},
        ],
    }
    deck.check(code_spec, tmp_path)
    assert capsys.readouterr().out == ""
    code_prs = deck.build(code_spec, tmp_path)
    tbl = next(sh.table for sh in code_prs.slides[1].shapes if sh.has_table)
    tags = [el.tag for el in tbl.cell(1, 1)._tc.tcPr]
    assert tags.index(qn("a:lnB")) < tags.index(qn("a:solidFill"))
    assert tbl.cell(1, 1).text_frame.paragraphs[0].runs[0]._r.t.text == "    return 1"
    assert code_prs.slides[2].shapes.title.text == "Obrigado"
    assert not any(
        sh.has_text_frame and sh.text_frame._txBody.findall(f".//{qn('a:fld')}")
        for sh in code_prs.slides[2].shapes
    )

    bad_spec = {
        "title": "Bad",
        "slides": [
            {"type": "section", "title": "1. Intro", "notes": "n"},
            {
                "type": "bogus",
                "title": "A" * 85,
                "image": "missing.png",
                "images": ["missing.png"],
                "stats": [{}] * 5,
                "flow": [{}] * 6,
                "compare": [{"title": str(i)} for i in range(4)],
                "grid": [{"title": str(i)} for i in range(5)],
                "code": [{"lines": [str(i) for i in range(15)], "tone": "warn"}, {"snippet": "x"}],
                "table": [["a"]] * 7,
                "bullets": ["a"] * 6,
                "notes": "n",
            },
        ],
    }
    deck.check(bad_spec, tmp_path)
    warn = capsys.readouterr().out
    for msg in (
        "slide 1 (title): no presenter notes",
        "auto-numbers sections",
        "unknown slide type 'bogus'",
        "title is long",
        "missing image missing.png",
        "more than 4 stats",
        "more than 5 steps",
        "more than 3 columns",
        "grid expects 2, 3, 4, or 6 cards",
        "images expects 2 figures",
        "combine bullets with a single code block only",
        "code block has more than 14 lines",
        "unknown code tone 'warn'",
        "more than 6 table rows",
        "more than 5 bullets",
    ):
        assert msg in warn
