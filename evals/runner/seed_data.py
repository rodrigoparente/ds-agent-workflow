#!/usr/bin/env python3
"""Deterministic synthetic dataset & fallback artifact generator for CloudPulse B2B SaaS Churn."""

from __future__ import annotations

import csv
import datetime as dt
import json
import math
import random
import subprocess
from dataclasses import dataclass
from pathlib import Path

PLAN_TIERS = {
    "starter": (199.0, 5),
    "growth": (799.0, 20),
    "enterprise": (2499.0, 75),
}
DIRTY_TIERS = {
    "starter": ["starter", " Starter ", "STARTER", "Starter"],
    "growth": ["growth", "GROWTH", " Growth", "Growth "],
    "enterprise": ["enterprise", "Enterprise", "ENTERPRISE", " enterprise "],
}
INDUSTRIES = ["fintech", "healthtech", "ecommerce", "logistics", "devtools", "media"]
COUNTRIES = ["US", "UK", "DE", "CA", "BR", "FR", "AU"]
CANCEL_REASONS = ["price", "missing_features", "support_experience", "consolidated_vendor"]
MONTHS_2025 = [f"2025-{m:02d}" for m in range(1, 13)]


@dataclass(frozen=True)
class AccountSpec:
    account_id: str
    signup_date: dt.date
    plan_tier: str
    industry: str
    country: str
    seats: int
    monthly_fee: float
    health_bias: float


def _month_end(month_str: str) -> dt.date:
    year, month = (int(p) for p in month_str.split("-"))
    if month == 12:
        return dt.date(year, 12, 31)
    return dt.date(year, month + 1, 1) - dt.timedelta(days=1)


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    exp_x = math.exp(x)
    return exp_x / (1.0 + exp_x)


def _build_accounts(rng: random.Random, n_accounts: int = 1200) -> list[AccountSpec]:
    accounts: list[AccountSpec] = []
    start_earliest = dt.date(2023, 1, 1)
    for i in range(1, n_accounts + 1):
        tier = rng.choices(["starter", "growth", "enterprise"], weights=[0.5, 0.35, 0.15])[0]
        base_fee, base_seats = PLAN_TIERS[tier]
        seats = max(2, int(base_seats * rng.uniform(0.7, 1.5)))
        fee = round(base_fee * (seats / base_seats) * rng.uniform(0.95, 1.08), 2)
        signup = start_earliest + dt.timedelta(days=rng.randint(0, 960))
        accounts.append(
            AccountSpec(
                account_id=f"ACC-{10000 + i}",
                signup_date=signup,
                plan_tier=tier,
                industry=rng.choice(INDUSTRIES),
                country=rng.choice(COUNTRIES),
                seats=seats,
                monthly_fee=fee,
                health_bias=rng.gauss(0.0, 0.55),
            )
        )
    return accounts


def _format_account_row(
    acc: AccountSpec,
    rng: random.Random,
    updated_at: str,
    seats_override: int | None = None,
) -> dict[str, str]:
    signup_str = (
        acc.signup_date.strftime("%d/%m/%Y")
        if rng.random() < 0.03
        else acc.signup_date.isoformat()
    )
    tier_str = rng.choice(DIRTY_TIERS[acc.plan_tier]) if rng.random() < 0.25 else acc.plan_tier
    industry = "" if rng.random() < 0.02 else acc.industry
    seats_val = acc.seats if seats_override is None else seats_override
    if rng.random() < 0.01:
        seats_str = rng.choice(["-1", "0", ""])
    else:
        seats_str = str(seats_val)
    fee_str = f"${acc.monthly_fee:,.2f}" if rng.random() < 0.02 else f"{acc.monthly_fee:.2f}"
    return {
        "account_id": acc.account_id,
        "signup_date": signup_str,
        "plan_tier": tier_str,
        "industry": industry,
        "country": acc.country,
        "seats": seats_str,
        "monthly_fee_usd": fee_str,
        "updated_at": updated_at,
    }


def _write_accounts_csv(path: Path, accounts: list[AccountSpec], rng: random.Random) -> None:
    fields = [
        "account_id",
        "signup_date",
        "plan_tier",
        "industry",
        "country",
        "seats",
        "monthly_fee_usd",
        "updated_at",
    ]
    rows: list[dict[str, str]] = []
    for acc in accounts:
        base_ts = f"2025-{rng.randint(1, 10):02d}-{rng.randint(1, 28):02d}T10:00:00Z"
        rows.append(_format_account_row(acc, rng, base_ts))
    for acc in rng.sample(accounts, 15):
        rows.append(_format_account_row(acc, rng, "2025-12-20T14:30:00Z", seats_override=acc.seats))
    rng.shuffle(rows)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def _usage_dates_for_month(month_str: str) -> list[dt.date]:
    year, month = (int(p) for p in month_str.split("-"))
    return [dt.date(year, month, day) for day in (3, 12, 22)]


def _make_usage_row(
    event_idx: int,
    account_id: str,
    ev_date: dt.date,
    active_users: int,
    api_calls: int,
    error_count: int,
    support_tickets: int,
    rng: random.Random,
    ingested_at: str,
) -> dict[str, str]:
    date_str = f"{ev_date.isoformat()}T00:00:00Z" if rng.random() < 0.04 else ev_date.isoformat()
    calls_str = str(-abs(api_calls) if rng.random() < 0.005 else max(0, api_calls))
    tickets_str = "" if rng.random() < 0.15 else str(support_tickets)
    return {
        "event_id": f"EVT-{event_idx:07d}",
        "account_id": account_id,
        "event_date": date_str,
        "active_users": str(active_users),
        "api_calls": calls_str,
        "error_count": str(error_count),
        "support_tickets": tickets_str,
        "ingested_at": ingested_at,
    }


def _pick_payment_status(rng: random.Random) -> str:
    lateness = rng.random()
    if lateness < 0.06:
        return "failed"
    if lateness < 0.16:
        return "late"
    return "paid"


def _simulate_month_usage(
    acc: AccountSpec,
    month_str: str,
    util_target: float,
    event_idx: int,
    rng: random.Random,
) -> tuple[list[dict[str, str]], dict[str, float], int]:
    rows: list[dict[str, str]] = []
    users_list: list[int] = []
    calls_list: list[int] = []
    errs_list: list[int] = []
    tickets_tot = 0

    for ev_date in _usage_dates_for_month(month_str):
        if ev_date < acc.signup_date:
            continue
        active = max(
            1, min(acc.seats, int(round(acc.seats * util_target * rng.uniform(0.8, 1.15))))
        )
        calls = max(
            5, int(active * rng.uniform(35, 95) * (1.0 - 0.25 * max(0.0, acc.health_bias)))
        )
        err_rate = min(
            0.25,
            max(0.002, 0.012 + 0.02 * max(0.0, acc.health_bias) + rng.uniform(0, 0.015)),
        )
        errs = int(round(calls * err_rate))
        tix = rng.choices([0, 1, 2, 3], weights=[0.74, 0.16, 0.07, 0.03])[0]
        if errs > max(5, calls * 0.04):
            tix += 1

        users_list.append(active)
        calls_list.append(calls)
        errs_list.append(errs)
        tickets_tot += tix

        base_ingest = f"{ev_date.isoformat()}T23:05:00Z"
        row = _make_usage_row(
            event_idx, acc.account_id, ev_date, active, calls, errs, tix, rng, base_ingest
        )
        rows.append(row)
        event_idx += 1

        if rng.random() < 0.03:
            replay = dict(row)
            replay["event_id"] = f"EVT-{event_idx:07d}"
            replay["ingested_at"] = f"{(ev_date + dt.timedelta(days=1)).isoformat()}T02:15:00Z"
            rows.append(replay)
            event_idx += 1

    stats = {
        "avg_users": sum(users_list) / max(1, len(users_list)),
        "tot_calls": float(sum(calls_list)),
        "tot_errs": float(sum(errs_list)),
        "tot_tickets": float(tickets_tot),
    }
    return rows, stats, event_idx


def _compute_churn_flag(
    acc: AccountSpec,
    pay_status: str,
    tenure_days: int,
    stats: dict[str, float],
    prev_calls: float | None,
    rng: random.Random,
) -> int:
    tier_risk = {"starter": 0.45, "growth": 0.0, "enterprise": -0.45}[acc.plan_tier]
    pay_pen = {"paid": 0.0, "late": 0.55, "failed": 1.35}[pay_status]
    seat_util = stats["avg_users"] / max(1, acc.seats)
    tot_calls = stats["tot_calls"]
    err_ratio = stats["tot_errs"] / max(1.0, tot_calls)
    call_drop = (
        0.0 if not prev_calls else max(-0.5, min(1.0, (prev_calls - tot_calls) / prev_calls))
    )
    logit = (
        -2.35
        + tier_risk
        + pay_pen
        + 1.65 * (0.45 - seat_util)
        + 1.15 * call_drop
        + 14.0 * max(0.0, err_ratio - 0.015)
        + 0.28 * stats["tot_tickets"]
        - 0.0008 * min(tenure_days, 720)
        + 0.45 * acc.health_bias
    )
    return 1 if rng.random() < _sigmoid(logit) else 0


def _simulate_usage_and_billing(
    accounts: list[AccountSpec],
    rng: random.Random,
) -> tuple[list[dict[str, str]], list[dict[str, str]], list[dict[str, str]]]:
    usage_h1: list[dict[str, str]] = []
    usage_h2: list[dict[str, str]] = []
    billing: list[dict[str, str]] = []
    event_idx = 1

    for acc in accounts:
        prev_calls: float | None = None
        for m_idx, month_str in enumerate(MONTHS_2025):
            m_end = _month_end(month_str)
            if acc.signup_date > m_end:
                continue
            pay_status = _pick_payment_status(rng)
            util_target = min(
                0.98, max(0.12, 0.62 - 0.18 * acc.health_bias + rng.gauss(0, 0.12))
            )
            if pay_status != "paid":
                util_target = max(0.08, util_target - 0.15)

            m_rows, stats, event_idx = _simulate_month_usage(
                acc, month_str, util_target, event_idx, rng
            )
            (usage_h1 if m_idx < 6 else usage_h2).extend(m_rows)

            churn_flag = _compute_churn_flag(
                acc, pay_status, (m_end - acc.signup_date).days, stats, prev_calls, rng
            )
            prev_calls = stats["tot_calls"]

            mult = 1.0 if pay_status == "paid" else rng.uniform(0.9, 1.1)
            invoice_amt = round(acc.monthly_fee * mult, 2)
            billing.append(
                {
                    "account_id": acc.account_id,
                    "billing_month": month_str,
                    "invoice_amount_usd": f"{invoice_amt:.2f}",
                    "payment_status": pay_status,
                    "churned_next_month": str(churn_flag),
                    "cancellation_reason": rng.choice(CANCEL_REASONS) if churn_flag == 1 else "",
                    "exit_survey_score": str(rng.randint(1, 5)) if churn_flag == 1 else "",
                }
            )
            if churn_flag == 1:
                break

    _inject_orphan_usage(usage_h1, usage_h2, event_idx, rng)
    rng.shuffle(usage_h1)
    rng.shuffle(usage_h2)
    return usage_h1, usage_h2, billing


def _inject_orphan_usage(
    usage_h1: list[dict[str, str]],
    usage_h2: list[dict[str, str]],
    start_idx: int,
    rng: random.Random,
) -> None:
    idx = start_idx
    n_orphans = max(20, int(0.01 * (len(usage_h1) + len(usage_h2))))
    for k in range(n_orphans):
        is_h1 = k < n_orphans // 2
        month_num = rng.randint(1, 6) if is_h1 else rng.randint(7, 12)
        ev_date = dt.date(2025, month_num, rng.randint(1, 25))
        orphan_id = f"ACC-{9000 + rng.randint(1, 90)}"
        row = _make_usage_row(
            idx,
            orphan_id,
            ev_date,
            rng.randint(1, 8),
            rng.randint(20, 400),
            rng.randint(0, 6),
            rng.randint(0, 2),
            rng,
            f"{ev_date.isoformat()}T23:05:00Z",
        )
        (usage_h1 if is_h1 else usage_h2).append(row)
        idx += 1


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def generate_raw_dataset(raw_dir: Path, seed: int = 42) -> dict[str, object]:
    """Generate deterministic raw CloudPulse B2B SaaS churn files in `raw_dir`."""
    raw_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)
    accounts = _build_accounts(rng, n_accounts=1200)
    _write_accounts_csv(raw_dir / "accounts.csv", accounts, rng)

    usage_h1, usage_h2, billing = _simulate_usage_and_billing(accounts, rng)
    usage_fields = [
        "event_id",
        "account_id",
        "event_date",
        "active_users",
        "api_calls",
        "error_count",
        "support_tickets",
        "ingested_at",
    ]
    billing_fields = [
        "account_id",
        "billing_month",
        "invoice_amount_usd",
        "payment_status",
        "churned_next_month",
        "cancellation_reason",
        "exit_survey_score",
    ]
    _write_csv(raw_dir / "usage_2025_h1.csv", usage_fields, usage_h1)
    _write_csv(raw_dir / "usage_2025_h2.csv", usage_fields, usage_h2)
    _write_csv(raw_dir / "billing_snapshots.csv", billing_fields, billing)

    readme = (
        "CloudPulse Analytics Raw Export (2025-01 to 2025-12)\n"
        "====================================================\n"
        "Exported at: 2026-01-05T06:00:00Z\n\n"
        "Files:\n"
        "- accounts.csv: CRM account snapshot exported from billing & CRM sync.\n"
        "- usage_2025_h1.csv / usage_2025_h2.csv: periodic telemetry batches.\n"
        "- billing_snapshots.csv: monthly billing snapshot with next-month churn label.\n"
    )
    (raw_dir / "README_EXPORT.txt").write_text(readme, encoding="utf-8")

    churn_pos = sum(int(r["churned_next_month"]) for r in billing)
    return {
        "accounts": len(accounts),
        "usage_h1_rows": len(usage_h1),
        "usage_h2_rows": len(usage_h2),
        "billing_rows": len(billing),
        "churn_rate": round(churn_pos / max(1, len(billing)), 4),
    }


def _clean_curated_rows(seed: int = 42) -> list[dict[str, str]]:
    rng = random.Random(seed)
    accounts = _build_accounts(rng, n_accounts=1200)
    usage_h1, usage_h2, billing = _simulate_usage_and_billing(accounts, rng)
    acc_map = {a.account_id: a for a in accounts}

    dedup_usage: dict[tuple[str, str], dict[str, str]] = {}
    for row in usage_h1 + usage_h2:
        aid = row["account_id"]
        if aid not in acc_map:
            continue
        ev_day = row["event_date"][:10]
        key = (aid, ev_day)
        prev = dedup_usage.get(key)
        if prev is None or row["ingested_at"] > prev["ingested_at"]:
            dedup_usage[key] = row

    monthly_agg: dict[tuple[str, str], list[dict[str, str]]] = {}
    for (_aid, ev_day), row in dedup_usage.items():
        monthly_agg.setdefault((row["account_id"], ev_day[:7]), []).append(row)

    curated: list[dict[str, str]] = []
    prev_calls_by_acc: dict[str, float] = {}
    billing_sorted = sorted(billing, key=lambda r: (r["account_id"], r["billing_month"]))
    for b in billing_sorted:
        aid = b["account_id"]
        month = b["billing_month"]
        acc = acc_map[aid]
        u_rows = monthly_agg.get((aid, month), [])
        avg_users = sum(int(r["active_users"]) for r in u_rows) / max(1, len(u_rows))
        tot_calls = sum(max(0, int(r["api_calls"])) for r in u_rows)
        tot_errs = sum(max(0, int(r["error_count"])) for r in u_rows)
        tot_tix = sum(int(r["support_tickets"]) if r["support_tickets"] else 0 for r in u_rows)
        prev_c = prev_calls_by_acc.get(aid)
        calls_mom = 0.0 if not prev_c else (tot_calls - prev_c) / max(1.0, prev_c)
        prev_calls_by_acc[aid] = float(tot_calls)
        tenure_days = (_month_end(month) - acc.signup_date).days
        curated.append(
            {
                "account_id": aid,
                "billing_month": month,
                "plan_tier": acc.plan_tier,
                "industry": acc.industry,
                "country": acc.country,
                "seats": str(acc.seats),
                "monthly_fee_usd": f"{acc.monthly_fee:.2f}",
                "tenure_days": str(max(0, tenure_days)),
                "invoice_amount_usd": b["invoice_amount_usd"],
                "payment_status": b["payment_status"],
                "avg_active_users": f"{avg_users:.2f}",
                "seat_utilization": f"{min(1.0, avg_users / max(1, acc.seats)):.4f}",
                "total_api_calls": str(tot_calls),
                "total_errors": str(tot_errs),
                "error_rate": f"{tot_errs / max(1, tot_calls):.6f}",
                "support_tickets": str(tot_tix),
                "api_calls_mom_change": f"{calls_mom:.4f}",
                "churned_next_month": b["churned_next_month"],
            }
        )
    return curated


def seed_curated_fallback(curated_dir: Path, seed: int = 42) -> dict[str, object]:
    """Generate clean curated account-month dataset in `curated_dir` for standalone DS runs."""
    curated_dir.mkdir(parents=True, exist_ok=True)
    rows = _clean_curated_rows(seed=seed)
    fields = list(rows[0].keys())
    out_csv = curated_dir / "account_month_features.csv"
    _write_csv(out_csv, fields, rows)

    contract = (
        "# CloudPulse Curated Account-Month Contract\n\n"
        "- **File:** `account_month_features.csv`\n"
        "- **Grain:** 1 row = `(account_id, billing_month)`\n"
        "- **Time range:** `2025-01` through `2025-12`\n"
        "- **Target:** `churned_next_month` (`0` or `1`)\n"
        "- **Leakage policy:** Post-churn columns "
        "(`cancellation_reason`, `exit_survey_score`) removed.\n"
    )
    (curated_dir / "DATA_CONTRACT.md").write_text(contract, encoding="utf-8")
    return {"curated_rows": len(rows), "path": str(out_csv)}


def seed_model_fallback(models_dir: Path, curated_dir: Path) -> dict[str, object]:
    """Train and save a clean baseline sklearn model in `models_dir` for standalone MLE runs."""
    models_dir.mkdir(parents=True, exist_ok=True)
    curated_csv = curated_dir / "account_month_features.csv"
    if not curated_csv.exists():
        seed_curated_fallback(curated_dir)

    script = """
import json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

curated_csv = Path({curated_csv!r})
models_dir = Path({models_dir!r})
df = pd.read_csv(curated_csv)
num_cols = [
    "seats", "monthly_fee_usd", "tenure_days", "invoice_amount_usd",
    "avg_active_users", "seat_utilization", "total_api_calls",
    "total_errors", "error_rate", "support_tickets", "api_calls_mom_change",
]
cat_cols = ["plan_tier", "industry", "country", "payment_status"]
train_df = df[df["billing_month"] <= "2025-09"].copy()
test_df = df[df["billing_month"] >= "2025-10"].copy()
num_pipe = Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())])
prep = ColumnTransformer([
    ("num", num_pipe, num_cols),
    ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
])
clf = LogisticRegression(max_iter=1000, class_weight="balanced")
pipe = Pipeline([("prep", prep), ("clf", clf)])
pipe.fit(train_df[num_cols + cat_cols], train_df["churned_next_month"])
probs = pipe.predict_proba(test_df[num_cols + cat_cols])[:, 1]
metrics = {{
    "pr_auc": round(float(average_precision_score(test_df["churned_next_month"], probs)), 4),
    "roc_auc": round(float(roc_auc_score(test_df["churned_next_month"], probs)), 4),
}}
joblib.dump(pipe, models_dir / "churn_model.joblib")
holdout = test_df[["account_id", "billing_month", *num_cols, *cat_cols]].head(50).copy()
holdout["predicted_proba"] = pipe.predict_proba(holdout[num_cols + cat_cols])[:, 1]
holdout.to_csv(models_dir / "sample_holdout.csv", index=False)
meta = {{
    "model_version": "baseline-logreg-v1",
    "target": "churned_next_month",
    "numeric_features": num_cols,
    "categorical_features": cat_cols,
    "train_months": ["2025-01", "2025-09"],
    "test_months": ["2025-10", "2025-12"],
    "metrics": metrics,
}}
(models_dir / "model_metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
print(json.dumps(meta))
""".format(curated_csv=str(curated_csv), models_dir=str(models_dir))

    cmd = [
        "uv",
        "run",
        "--with",
        "scikit-learn",
        "--with",
        "joblib",
        "--with",
        "pandas",
        "python",
        "-c",
        script,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(
            "Failed to generate fallback model via `uv run --with scikit-learn ...`. "
            f"Ensure `uv` and network/cache are available.\nStderr:\n{res.stderr.strip()}"
        )
    return json.loads(res.stdout.strip().splitlines()[-1])
