# Results and interpretation

This folder contains actual outputs from project Notebooks 01–06. The files named baseline/validation without a cp3 prefix are retained as Checkpoint 2 evidence, not competing final selection results. The revised selection is in `model_selection.csv`; the assessed original raw snapshot and frozen files are unchanged.

## Results inventory

| Files | Contents |
|---|---|
| `baseline_validation_predictions.csv`, `baseline_validation_metrics.csv` | Checkpoint 2 baselines |
| `validation_predictions.csv`, `validation_model_comparison.csv`, `ses_parameters.csv` | Three-model preliminary comparison |
| `cp3_training_diagnostics.csv`, `cp3_training_residuals.csv`, `cp3_residual_diagnostics.csv` | Training-only differencing/ACF, fitted residuals and descriptive residual checks |
| `cp3_model_settings.csv` | Frozen training model parameters |
| `cp3_validation_predictions.csv`, `cp3_candidate_validation_metrics.csv`, `cp3_validation_model_comparison.csv` | Six candidates, comparable validation evidence |
| `model_selection.csv`, `cp3_validation_lead_metrics.csv` | Selected model and lead-specific validation errors |
| `model_comparison.csv` | All candidate validation scores, selected-model retrospective scores only |
| `test_predictions.csv`, `test_selected_lead_metrics.csv` | 4,648 actual/predicted retrospective rows; 14 lead/target metrics |
| `forecasts.csv` | 14 current-issue forecast rows (7 dates × 2 targets), archived 28 Dec |
| `forecast_run_record.csv` | Issue, origin, raw snapshot hash, data revisions and freeze |
| `forecast_interval_coverage.csv` | Retrospective empirical interval coverage |

Seven future daily target dates. The protocol simulates a fixed seven-calendar-day gap from the last usable observation to issuance, so the eligible leads are 8–14 from the observation origin (not 1–7). Actual historical release times were not reconstructed. Earlier prototypes and archived evaluations inspected 2026. The 2026 exercise is a disclosed retrospective test, not a newly unseen holdout. No model selection or parameter tuning uses the revised test outputs. Unselected candidates have empty test columns by design, not missing computations.

## Validation comparison

| Candidate | Temp MAE (°C) | Temp RMSE (°C) | Rain MAE (mm) | Rain RMSE (mm) |
| --- | --- | --- | --- | --- |
| Naïve | 1.086 | 1.378 | 4.345 | 7.690 |
| Seasonal naïve | 1.410 | 1.729 | 4.459 | 7.544 |
| SES | 1.086 | 1.378 | 3.535 | 5.842 |
| Seasonal smoothing | 1.297 | 1.653 | 3.568 | 5.875 |
| ARIMA | 1.092 | 1.386 | 4.287 | 6.183 |
| SARIMA | 1.344 | 1.657 | 4.513 | 7.728 |

## Selected-model retrospective evaluation

| Target | Selected method | Validation MAE | Validation RMSE | Retrospective MAE | Retrospective RMSE |
| --- | --- | --- | --- | --- | --- |
| Mean temperature (°C) | Naïve | 1.086 | 1.378 | 1.071 | 1.365 |
| Rainfall (mm) | SES | 3.535 | 5.842 | 3.812 | 7.108 |

Temperature test MAE/RMSE are slightly lower than validation, while rainfall MAE rises by about 7.8% and RMSE by about 21.7%. Larger rainfall errors remain important: the higher RMSE is consistent with difficulty predicting large deviations. Model choices remain unchanged because selection used validation MAE, not test performance. The selected temperature MAE varies from about 1.037 to 1.112°C across retrospective leads; SES rainfall MAE ranges from 3.733 to 3.889 mm. Overlapping horizons produce dependent forecast errors. The residual diagnostics are training one-step descriptive diagnostics, not direct tests of multi-step forecast accuracy.

## Forecast and uncertainty

Issued 28 Dec 2026 using observations through 21 Dec. The fixed-origin naïve model holds the last observed daily mean temperature (28.00°C); SES estimates a smoothed rainfall level (about 0.32 mm). Constant point forecasts are expected. Approximate 80% empirical bands, based on validation error quantiles by lead, vary across dates. They covered 80.6% of temperature and 79.0% of rainfall retrospective forecasts (2,324 per target); this is not a guarantee of future coverage. Low rainfall point estimates do not rule out heavier rain. Use the forecast as one input to routine outdoor planning and consult official weather forecasts/warnings.

| Date | Temp (°C) | Approx. 80% band (°C) | Rain (mm) | Approx. 80% band (mm) |
| --- | --- | --- | --- | --- |
| 2026-12-29 | 28.00 | 26.23–29.60 | 0.32 | 0.00–6.34 |
| 2026-12-30 | 28.00 | 26.20–29.50 | 0.32 | 0.00–6.44 |
| 2026-12-31 | 28.00 | 26.20–29.50 | 0.32 | 0.00–6.22 |
| 2027-01-01 | 28.00 | 26.20–29.60 | 0.32 | 0.00–6.08 |
| 2027-01-02 | 28.00 | 26.10–29.70 | 0.32 | 0.00–6.30 |
| 2027-01-03 | 28.00 | 26.10–29.70 | 0.32 | 0.00–6.18 |
| 2027-01-04 | 28.00 | 25.90–29.70 | 0.32 | 0.00–6.18 |

## Figures

- Training patterns and lag dependence: `figures/training_*.png` (Notebook 01).
- Preliminary comparison: `figures/validation_baseline_*.png`, `figures/validation_ses_*.png`.
- Additional candidate diagnostics: `figures/cp3_training_acf_pacf_*.png`, `figures/cp3_residuals_*.png`.
- Selected validation: [temperature](figures/cp3_validation_selected_temperature_mean.png), [rainfall](figures/cp3_validation_selected_rainfall.png).
- Retrospective actual vs forecast: [temperature](figures/test_forecast_temperature_mean.png), [rainfall](figures/test_forecast_rainfall.png).
- Retrospective forecast errors: [temperature](figures/test_errors_temperature_mean.png), [rainfall](figures/test_errors_rainfall.png).
- Final issue: [temperature](figures/final_forecast_temperature_mean.png), [rainfall](figures/final_forecast_rainfall.png).

See [final numerical summary](../docs/final_results_summary.md), [data documentation](../data/README.md), and [review](../docs/checkpoint3_review.md). The original run evidence has been retained. The group reported that the lecturer approved the disclosed retrospective 2026 test. The uploaded Notebook 05 still contains an approval placeholder, and the actual dated approval/reference and pre-test group-review details have not been supplied in the repository. Record the truthful evidence before submission. The successful technical freeze check does not certify approval.
