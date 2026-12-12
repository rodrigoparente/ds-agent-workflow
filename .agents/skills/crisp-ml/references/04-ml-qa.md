# Phase 4: Quality Assurance for ML Applications

Verify generalization, calibration, robustness, interpretability, and software contracts on unseen data before deployment or closeout.

## Key Questions
- Does the frozen model + threshold pass the business and technical acceptance bar on a truly untouched holdout test set?
- Which data slices, time windows, or minority/high-cost cohorts degrade most, and what is the worst-case failure pattern?
- Are predicted probabilities well-calibrated for downstream thresholds or expected-value calculations?
- How does the model behave under realistic input noise, missingness, or domain perturbations?

## Defaults & Decision Rules
- **Single-use holdout discipline:** Evaluate the test set once after model, features, and threshold are frozen; report CV variance or bootstrap confidence intervals alongside raw sample counts.
- **Mandatory slice & error audit:** Break down metrics across key segments (time periods, entity sizes, minority classes, high-cost segments) and inspect top false positives/false negatives.
- **Audit calibration explicitly:** Plot reliability curves and compute Brier score / ECE whenever probabilities inform decisions; fit post-hoc calibration (Platt/isotonic) on validation folds only.
- **Behavioral & robustness testing:** Write automated checks for prediction bounds, invariance (e.g., irrelevant ID changes), expected directional sanity, and graceful degradation under noisy or missing inputs.
- **Grounded explainability:** Use permutation importance or SHAP to spot leakage proxies and sanity-check domain behavior; state explicitly in `report` that feature attributions are correlational, not causal.

## Failure Modes & Anti-Patterns
- **Test-set peeking:** Iterating on features, thresholds, or architectures after inspecting holdout test scores.
- **Aggregate-metric masking:** High overall AUC hiding collapse on recent months, small cohorts, or high-value segments.
- **Overconfident raw scores:** Treating uncalibrated classifier scores (e.g., tree margins/deep logits) as true probabilities.
- **Software/data blind spots:** Validating offline metrics while skipping unit tests for NaN inputs, constant columns, or empty batches.

## Spec Checks & QA Gates
- `Held-out test set meets acceptance bar with raw counts and uncertainty` · `notebooks/py/<NN-name>.py` or `src/eval.py` · `user run: held-out metrics & confusion/slice table`
- `No critical slice falls below minimum guardrail threshold` · `src/eval.py` / `notebooks/` · `user run: slice audit table`
- `Inference outputs satisfy shape, finite, and range invariants` · `src/predict.py` · `tests/test_predict.py::test_output_invariants`
- `Behavioral, perturbation, and invariance checks pass` · `src/predict.py` · `tests/test_predict.py::test_behavioral_robustness`
- `Calibration curve and Brier/ECE logged on validation and holdout` · `notebooks/py/<NN-name>.py` or `src/eval.py` · `user run: printed calibration metrics & reliability plot`
