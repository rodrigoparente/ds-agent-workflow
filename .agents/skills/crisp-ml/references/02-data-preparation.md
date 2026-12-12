# Phase 2: Data Preparation (CRISP-ML Data Engineering)

Scoped to ML dataset construction, cleaning, splitting, feature engineering, and train/serving parity (not general warehouse orchestration).

## Key Questions
- What dependence structure governs the rows (time order, repeated entity IDs, hierarchical clusters, or true i.i.d.)?
- Could any join introduce fan-out (1:many explosion), duplicate keys, or point-in-time leakage?
- Which missing values carry signal vs. corruption, and how should unseen categories or out-of-range inputs behave at inference?
- Are all feature transforms reproducible identically at both training and scoring time from shared `src/` code?

## Defaults & Decision Rules
- **Match split to structure:** Use chronological/expanding-window splits for time-ordered problems, `GroupKFold`/entity-grouped splits when entities recur, and stratified splits only for i.i.d. data; lock an untouched holdout test set first.
- **Strict fit-on-train boundary:** Fit imputers, scalers, encoders, target/frequency stats, feature selectors, and resamplers inside training folds only (e.g., `sklearn.pipeline.Pipeline` / `ColumnTransformer`).
- **Imbalance without synthetic distortion by default:** Prefer class weights, proper scoring rules, and validation threshold tuning over SMOTE/oversampling unless ablation proves lift on untouched validation.
- **Preserve missingness signal:** Add binary missingness indicators when missingness is informative; never silently drop rows without logging and checking bias.
- **Validated joins & snapshots:** Specify `validate=` on `merge` and `direction="backward"` (with `allow_exact_matches` checked) on `merge_asof`; pin dataset snapshots via file hash or versioned paths.

## Failure Modes & Anti-Patterns
- **Pre-split preprocessing:** Scaling, imputing, computing target encodings, or selecting features on the full dataset before splitting.
- **Silent join fan-out or row loss:** Inner joins or unvalidated merges changing row counts silently.
- **Train/serving skew:** Duplicating feature logic in a training notebook and a separate inference script with slightly different defaults or timezone handling.
- **Over-cleaning training-only artifacts:** Filtering outliers in training using rules that cannot execute—or cause crashes—on single-row production payloads.

## Spec Checks & QA Gates
- `Train, validation, and test splits are disjoint by time/group` · `notebooks/py/<NN-name>.py` or `src/` · `assert max(train.ts) < min(val.ts) and max(val.ts) < min(test.ts)` (or group set intersection empty)
- `Joins preserve expected row grain without fan-out` · `src/features.py` · `tests/test_features.py::test_join_cardinality`
- `Preprocessing fits on training fold only (no leakage)` · `src/features.py` · `tests/test_features.py::test_no_leakage_synthetic`
- `Unseen categories, nulls, and boundary values transform without NaNs/crashes` · `src/features.py` · `tests/test_features.py::test_edge_cases`
- `Prepared dataset satisfies schema, dtype, and non-null target invariants` · `notebooks/py/<NN-name>.py` or `src/` · `assert schema & target checks`
