#!/usr/bin/env python3
"""Unit tests for .agents/tools/ scripts."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_notebook  # noqa: E402
import export_docx  # noqa: E402
import nb_summary  # noqa: E402


def test_check_notebook_rules(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    skel = ROOT / ".agents" / "skills" / "code" / "assets" / "skeleton.py"
    assert check_notebook.problems_in(skel.read_text(encoding="utf-8")) == []

    # Classes, try/except, long notebooks, and local src imports are permitted
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "features.py").write_text("def f(): pass\n")
    monkeypatch.setattr(check_notebook, "ROOT", tmp_path)

    body = "\n".join(f"x_{i} = {i}" for i in range(250))
    clean = (
        "# %% [markdown]\n# # Title\n# %%\n# # %pip install -q pandas\n"
        "# %%\nimport pandas as pd\nimport features\nfrom src import helpers\n"
        "class Foo:\n    pass\n"
        "def long_fn():\n" + "\n".join(f"    v_{i} = {i}" for i in range(25)) + "\n"
        "try:\n    x = 1\nexcept ValueError:\n    x = 2\n" + body + "\n"
    )
    assert check_notebook.problems_in(clean, "notebooks/py/01-ok.py") == []

    class VenvRes:
        returncode, stdout, stderr = 0, '{"my_mod": ["my-pkg"]}', ""

    check_notebook._dist_map.cache_clear()
    monkeypatch.setattr(check_notebook, "run", lambda *_a: VenvRes())
    assert check_notebook._dist_map() == {"my_mod": ["my-pkg"]}
    check_notebook._dist_map.cache_clear()

    dists = {"custom_mod": ["custom-pkg"], "sklearn": ["scikit-learn"]}
    monkeypatch.setattr(check_notebook, "_dist_map", lambda: dists)
    bad = (
        "# %% [markdown]\n# # Title\n# %%\n# %pip install -q pandas\n"
        "# %%\nimport custom_mod\nimport sklearn.metrics\nimport pandas as pd\n"
        'pd.read_excel("in.xlsx")\n'
        'pd.DataFrame().to_excel("out.xlsx")\n'
        'fig.write_image("x.png")\n'
        'Path("models").mkdir()\n'
        'open("models/best.joblib")\n'
        'open(f"models/{NAME}.joblib")\n'
        'pd.read_parquet("data/01.parquet")\n'
        'Path("docs/figures").mkdir()\n'
        'open("./docs/figures/out.png")\n'
    )
    errs = check_notebook.problems_in(bad, "notebooks/py/01-bad.py")
    joined = "\n".join(errs)
    assert "double-hash" in joined
    assert "custom-pkg" in joined and "scikit-learn" in joined
    assert joined.count("openpyxl") == 1 and "kaleido" in joined
    assert len([e for e in errs if e.startswith("Relative path")]) == 6

    ok_paths = (
        "# %% [markdown]\n# # Title\n# %%\n# # %pip install -q joblib\n"
        '# %%\nfrom pathlib import Path\nimport joblib\nNAME = "01"\nROOT = Path.cwd()\n'
        'MODELS = ROOT / "models"\njoblib.dump({}, MODELS / f"{NAME}.joblib")\n'
        'joblib.dump({}, ROOT / f"models/{NAME}.joblib")\nprint("models/best.joblib")\n'
    )
    assert check_notebook.problems_in(ok_paths, "notebooks/py/01-paths.py") == []

    nb_file = tmp_path / "01-bad.py"
    nb_file.write_text("# %%\nx = 1\n", encoding="utf-8")

    class Ok:
        returncode, stdout, stderr = 0, "", ""

    synced: list[str] = []
    monkeypatch.setattr(check_notebook, "run", lambda *_a: Ok())
    monkeypatch.setattr(check_notebook, "_sync_ipynb", lambda p: synced.append(p) or [])
    assert check_notebook.check_one_notebook(str(nb_file))
    assert synced == []


def test_nb_summary_and_export_docx(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    nb_data = {
        "cells": [
            {"cell_type": "markdown", "source": ["# 01 Test"]},
            {
                "cell_type": "code",
                "execution_count": 3,
                "source": ["\n\nx = 1"],
                "outputs": [
                    {"output_type": "display_data", "data": {"application/vnd.plotly.v1+json": {}}}
                ],
            },
            {
                "cell_type": "code",
                "execution_count": 2,
                "source": ["1 / 0"],
                "outputs": [
                    {
                        "output_type": "error",
                        "ename": "ZeroDivisionError",
                        "evalue": "division by zero",
                        "traceback": ["\x1b[0;31mZeroDivisionError\x1b[0m: division by zero"],
                    }
                ],
            },
        ]
    }
    nb_file = tmp_path / "test.ipynb"
    nb_file.write_text(json.dumps(nb_data))
    out = nb_summary.summarize_notebook(str(nb_file))
    assert "[code 1 (exec #3)] x = 1 ..." in out
    assert "[plotly output]" in out and "ERROR ZeroDivisionError: division by zero" in out
    assert "\x1b" not in out and "out of order" in out and "Ctrl+S" in out

    clean = tmp_path / "clean.ipynb"
    clean.write_text(
        json.dumps({"cells": [{"cell_type": "code", "execution_count": 1, "source": ["1"]}]})
    )
    clean_out = nb_summary.summarize_notebook(str(clean))
    assert "[Execution summary: 1/1 code cells run]" in clean_out and "Ctrl+S" not in clean_out

    called: list[tuple[tuple[str, ...], dict[str, object]]] = []

    class FakePypandoc:
        @staticmethod
        def convert_file(*args: str, **kwargs: object) -> None:
            called.append((args, kwargs))

    monkeypatch.setitem(sys.modules, "pypandoc", FakePypandoc)
    with pytest.raises(SystemExit):
        export_docx.main([str(tmp_path / "missing.md")])
    report = tmp_path / "01-eda.md"
    report.write_text("# Report\n")
    export_docx.main([str(report)])
    assert called == [
        (
            (str(report.resolve()), "docx"),
            {
                "outputfile": str(report.resolve().with_suffix(".docx")),
                "extra_args": [f"--resource-path={report.resolve().parent}"],
            },
        )
    ]
