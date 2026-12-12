# Phase 6: Monitoring & Maintenance

Continuously verify live data integrity, distribution stability, and predictive efficacy to catch model staleness before business KPIs degrade.

## Key Questions
- How long is the delay between prediction and ground-truth outcome, and what leading proxy signals exist while labels are pending?
- Which upstream schema breaks, missingness spikes, or covariate shifts happen first in this domain?
- What concrete threshold separates normal noise from actionable data drift, concept drift, or model staleness?
- When an alert fires, is the action rollback/fallback, upstream data fix, or scheduled retraining—and what QA gate blocks bad retrains?

## Defaults & Decision Rules
- **Monitor four layers:** (1) System health (latency, error rate, timeouts), (2) Input quality & covariate drift (schema, null rates, unseen categories, PSI/KS/Wasserstein on top features), (3) Prediction/calibration drift, and (4) Ground-truth performance + leading proxies.
- **Log every prediction immutably:** Persist `(request_or_entity_id, timestamp, model_version, feature_snapshot_or_hash, prediction, outcome_join_key)` to enable drift audits and future training sets without leakage.
- **Guard against blind auto-retraining:** Never trigger automatic retraining when input schema checks fail or upstream null rates spike—halt/fallback and fix upstream data first.
- **Gate every retrain with Phase 4 QA:** Treat retrained models as challengers that must pass offline holdout, slice guardrails, and parity tests against the current champion before promotion.
- **Watch feedback loops:** Account for selection bias/censoring when a deployed model changes which entities receive interventions or observed labels.

## Failure Modes & Anti-Patterns
- **Monitoring only HTTP 200s:** Missing silent feature corruption, unit changes, or all-constant predictions because the service didn't crash.
- **Unlogged inference inputs:** Being unable to reproduce production errors or detect covariate shift because inputs weren't recorded at decision time.
- **Retraining on poisoned data:** Automated schedules promoting degraded models trained on broken upstream feeds or unverified label shifts.
- **Alert fatigue:** Setting drift alerts on every minor feature without severity tiers, persistence windows, or runbook actions.

## Spec Checks & QA Gates
- `Prediction log records id, timestamp, model_version, features/hash, and score` · `src/monitor.py` · `tests/test_monitor.py::test_prediction_log_schema`
- `Drift detector flags synthetic distribution shift and stays quiet on baseline fixture` · `src/monitor.py` · `tests/test_monitor.py::test_drift_sensitivity`
- `Outage/schema-break guard blocks auto-retrain and triggers fallback` · `src/monitor.py` · `tests/test_monitor.py::test_no_retrain_on_corrupt_input`
- `Retrain promotion gate blocks challenger worse than current champion` · `src/monitor.py` · `tests/test_monitor.py::test_challenger_promotion_gate`
