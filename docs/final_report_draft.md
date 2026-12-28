# Final forecasting report — Phnom Penh daily rainfall and temperature

Group 07 | TSA301 Time Series Analysis | RUPP | Results issued 28 December 2026

## Problem and data

The project forecasts daily mean temperature in °C and rainfall totals in mm as an educational short-term planning aid. Original Open-Meteo ERA5 history covers 2015-01-01 to 2026-12-12, leaving 4,360 complete days through 8 December after removing four empty trailing dates. The 28 December updated CSV contains 4,373 complete days through 21 December. Both use returned grid 11.50°N, 105.00°E and UTC+7; elevation metadata differs (14 m vs 7 m), and the original overlapping records are preserved.

Training: 2015–2023 (3,287 days); validation: 2024–2025 (731 days); retrospective evaluation: 1 Jan–8 Dec 2026 (342 days). Training means: 28.74°C and 3.88 mm/day. April is the warmest average month; October is wettest. Lag-1 dependence is stronger for temperature than rainfall; rainfall has many zero days and occasional high extremes. These findings justify baseline and seasonal comparison.

## Methodology

Seven future daily target dates. The protocol simulates a fixed seven-calendar-day gap from the last usable observation to issuance, so the eligible leads are 8–14 from the observation origin (not 1–7). Actual historical release times were not reconstructed. Six candidates: naïve, seasonal naïve, SES, additive seasonal smoothing, restricted ARIMA and SARIMA. Models are fitted on training only. ACF/PACF, differencing and training residual diagnostics inform the assessment; matched rolling-origin validation compares 5,047 rows per target. MAE selects models; exact ties favour simpler methods. No data after the observation origin are used in forecasts.

## Validation and retrospective evaluation

| Candidate | Temp MAE (°C) | Temp RMSE (°C) | Rain MAE (mm) | Rain RMSE (mm) |
| --- | --- | --- | --- | --- |
| Naïve | 1.086 | 1.378 | 4.345 | 7.690 |
| Seasonal naïve | 1.410 | 1.729 | 4.459 | 7.544 |
| SES | 1.086 | 1.378 | 3.535 | 5.842 |
| Seasonal smoothing | 1.297 | 1.653 | 3.568 | 5.875 |
| ARIMA | 1.092 | 1.386 | 4.287 | 6.183 |
| SARIMA | 1.344 | 1.657 | 4.513 | 7.728 |

Naïve and SES tie for temperature (alpha=1), so choose naïve. Rainfall SES (alpha=0.2) reduces validation MAE by approximately 18.6% relative to naïve. More complex seasonal/ARIMA models did not improve MAE.

| Target | Selected method | Validation MAE | Validation RMSE | Retrospective MAE | Retrospective RMSE |
| --- | --- | --- | --- | --- | --- |
| Mean temperature (°C) | Naïve | 1.086 | 1.378 | 1.071 | 1.365 |
| Rainfall (mm) | SES | 3.535 | 5.842 | 3.812 | 7.108 |

Each selected model has 2,324 retrospective forecast rows. Temperature test MAE/RMSE are slightly lower than validation, while rainfall MAE rises by about 7.8% and RMSE by about 21.7%. Larger rainfall errors remain important: the higher RMSE is consistent with difficulty predicting large deviations. Model choices remain unchanged because selection used validation MAE, not test performance. Earlier prototypes and archived evaluations inspected 2026. The 2026 exercise is a disclosed retrospective test, not a newly unseen holdout. No model selection or parameter tuning uses the revised test outputs. The group reported that the lecturer approved the disclosed retrospective 2026 test. The uploaded Notebook 05 still contains an approval placeholder, and the actual dated approval/reference and pre-test group-review details have not been supplied in the repository. Record the truthful evidence before submission. The successful technical freeze check does not certify approval.

## Final forecast and uncertainty

Issue date 28 December; last observation 21 December; final dates 29 December 2026–4 January 2027. The fitted model choices and original assessment data are unchanged. The operational update contributes only the new 13 days.

| Date | Temp (°C) | Approx. 80% band (°C) | Rain (mm) | Approx. 80% band (mm) |
| --- | --- | --- | --- | --- |
| 2026-12-29 | 28.00 | 26.23–29.60 | 0.32 | 0.00–6.34 |
| 2026-12-30 | 28.00 | 26.20–29.50 | 0.32 | 0.00–6.44 |
| 2026-12-31 | 28.00 | 26.20–29.50 | 0.32 | 0.00–6.22 |
| 2027-01-01 | 28.00 | 26.20–29.60 | 0.32 | 0.00–6.08 |
| 2027-01-02 | 28.00 | 26.10–29.70 | 0.32 | 0.00–6.30 |
| 2027-01-03 | 28.00 | 26.10–29.70 | 0.32 | 0.00–6.18 |
| 2027-01-04 | 28.00 | 25.90–29.70 | 0.32 | 0.00–6.18 |

The fixed-origin naïve model holds the last observed daily mean temperature (28.00°C); SES estimates a smoothed rainfall level (about 0.32 mm). Constant point forecasts are expected. Approximate 80% empirical bands, based on validation error quantiles by lead, vary across dates. They covered 80.6% of temperature and 79.0% of rainfall retrospective forecasts (2,324 per target); this is not a guarantee of future coverage. Low rainfall point estimates do not rule out heavier rain. Use the forecast as one input to routine outdoor planning and consult official weather forecasts/warnings.

The forecast uses only simple historical levels, not atmospheric predictors. Rainfall extremes, gridded data, publication delays, prior test exposure, and potentially changing error distributions limit transfer. Possible improvements are genuinely unseen future evaluation, verifying release times, local observations and known-at-issue atmospheric predictors.

## Reproducibility and contributions

See the root README for the run order, frozen commit and dependencies; original and operational checksums in data README; complete result files and run record. The uploaded saved notebooks contain executed results; a separate audit recomputed all 4,648 retrospective predictions, 14 forecast rows, intervals and coverage. Actual team review, contributions, approval details and presentation PDF must be completed before submission. Group members must be able to explain their portion and acknowledge ChatGPT-assisted code, verification and documentation, lecturer materials and Open-Meteo/ERA5. The filename remains the existing scaffold-compatible draft path; the numerical findings above are populated from real outputs.
