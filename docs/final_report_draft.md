# Final forecasting portfolio — Phnom Penh daily rainfall and temperature
Group 07 | TSA301 Time Series Analysis | RUPP
Draft: update numerical test and forecasting sections after the real run. No pending item is claimed as completed.

## 1. Problem and intended decision
Predict daily mean air temperature (°C) and total rainfall (mm) for seven future local calendar dates in Phnom Penh. Residents, event organisers and people planning routine outdoor operations may use this to consider scheduling, rain preparation, and backup plans. These statistical forecasts are educational and must not replace official weather information.

## 2. Dataset and suitability
Historical Open-Meteo ERA5 daily reanalysis, downloaded 14 December 2026. Requested 2015-01-01 through 2026-12-12; 4,364 daily rows, of which 4,360 are complete through 8 December (four fully empty final dates removed). Returned grid 11.50°N, 105.00°E, Asia/Bangkok UTC+7. Eleven complete years and additional 2026 observations allow investigation of annual patterns and validation across seasons. Raw snapshot preserved. See data README and Notebook 01 for actual training plots, physical checks and source attribution.

Training 3,287 days (2015–2023); validation 731 (2024–2025); approved retrospective test 342 (1 January–8 December 2026). Previous prototypes accessed the retrospective period; therefore this is not a genuinely unseen holdout. The selected methods and protocol are reviewed and frozen before the revised evaluation.

## 3. Methods and fair comparison
Seven future dates are predicted at leads 8–14 from the last observation, using a fixed seven-calendar-day observation-to-issue delay. This simulates the publication delay of historical data; actual historical release times were not verified. Training-only parameters, rolling origins and identical (origin, date, lead, target) keys ensure comparable methods. Forecast states use only observations through each origin. We compare naïve, calendar-year seasonal naïve, SES, additive seasonal smoothing, restricted ARIMA, and restricted SARIMA. See Notebook 04 and forecast_models.py for exact equations/settings.

## 4. Validation evidence (development result)
| Method | Temperature MAE (°C) | Temperature RMSE (°C) | Rainfall MAE (mm) | Rainfall RMSE (mm) |
|---|---:|---:|---:|---:|
| Naïve | 1.086 | 1.378 | 4.345 | 7.690 |
| Seasonal naïve | 1.410 | 1.729 | 4.459 | 7.544 |
| SES | 1.086 | 1.378 | 3.535 | 5.842 |
| Seasonal smoothing | 1.297 | 1.653 | 3.568 | 5.875 |
| ARIMA | 1.092 | 1.386 | 4.287 | 6.183 |
| SARIMA | 1.344 | 1.657 | 4.513 | 7.728 |

These development results come from the revised CP3 package; verify them against the actual regenerated comparison. For temperature, naïve ties SES (alpha=1), so choose the simpler model. For rainfall, SES (alpha=0.2) has the lowest MAE: about 0.81 mm (18.6%) below naïve, and lower RMSE. A more complex model is not automatically a better forecast. MAE is mean absolute prediction error; RMSE emphasizes large errors. Different units make direct rainfall-vs-temperature metric ranking meaningless.

## 5. Approved retrospective evaluation
Pending actual execution by Member 3. Insert the selected model comparison from docs/final_results_summary.md, and actual plots/results/test_selected_lead_metrics.csv. Explain whether the test errors are higher or lower than validation, identify which leads were difficult, and discuss variability. Do not retune or claim newly unseen testing. Real approval and freeze evidence should be recorded in the checkpoint review.

## 6. Seven future daily forecasts
Pending real operational snapshot and Notebook 06 run. Insert the real issue date, observation cutoff, dates, units, forecast values and empirical interval bounds from docs/final_results_summary.md and both final forecast figures. The final method uses the original fit and updates states with available observations; it does not refit from test scores. The empirical 80% error bands use validation errors separately by lead; report retrospective coverage from actual results. Not a guarantee of 80% future coverage.

## 7. Practical implications and limitations
Naïve holds the last temperature; SES estimates a smoothed level of rainfall, so their multi-step point forecasts may be flat. Rainfall totals and extremes are harder to anticipate because the models do not use future atmospheric drivers. ERA5 estimates gridded weather, not exact station observations; data latency affects forecast reliability. The approximate intervals reflect past error, not a mechanistic weather forecast, and may transfer poorly to unusual weather. Overlapping forecasts create dependence. An outdoor planner can use the point forecasts and ranges to prepare alternate arrangements but should check local official forecasts and warnings before important decisions. Longer-term improvements could include verified publication timestamps, truly unseen future observations, and known-at-issue meteorological predictors.

## 8. Reproducibility and acknowledgement
The shared GitHub repository uses lecturer scaffold, data/raw and data/processed, Notebooks 01–06, results and docs. Install requirements; run in order on the original evaluated snapshot. Use the operational file and recorded issue date for the archived final forecast; current-issue code rejects past dates unless they match the recorded issue, data hash and freeze evidence. Record actual contributions, PRs, actual run evidence and submission SHA. Acknowledge Open-Meteo ERA5 data, lecturer materials, FPP, pandas/statsmodels and GitHub resources, and AI drafting and testing assistance. Members verify, interpret and explain the work themselves.
