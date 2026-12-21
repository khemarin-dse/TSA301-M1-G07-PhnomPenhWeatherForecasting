# Results

## Checkpoint 2: validation only (2024–2025)

| File | Contents |
|---|---|
| `baseline_validation_predictions.csv` | Origin, target date, lead, actual values, naïve and seasonal naïve forecasts |
| `baseline_validation_metrics.csv` | MAE and RMSE for the two baselines |
| `validation_predictions.csv` | Matching baseline rows plus SES forecasts |
| `validation_model_comparison.csv` | MAE and RMSE by target/model across lead days 8–14 |
| `ses_parameters.csv` | Training-estimated SES alpha for each target |
| `figures/validation_baseline_temperature.png` and `validation_baseline_rainfall.png` | Lead-8 actual-versus-baseline plots |
| `figures/validation_ses_temperature.png` and `validation_ses_rainfall.png` | Lead-8 actual-versus-all-three-models plots |

All three methods use the same 5,047 eligible validation forecast rows per target. Metrics pool eligible lead days 8–14, whereas plots display lead 8 for readability.

| Target | Unit | Model | MAE | RMSE |
|---|---|---|---:|---:|
| Mean temperature | °C | Naïve | 1.086 | 1.378 |
| Mean temperature | °C | Seasonal naïve | 1.410 | 1.729 |
| Mean temperature | °C | SES | 1.086 | 1.378 |
| Rainfall | mm | Naïve | 4.345 | 7.690 |
| Rainfall | mm | Seasonal naïve | 4.459 | 7.544 |
| Rainfall | mm | SES | 3.535 | 5.842 |

Temperature SES (alpha = 1.00) equals naïve, so naïve is the simpler preliminary candidate. Rainfall SES (alpha = 0.20) reduces validation MAE by about 18.6% relative to naïve, and has the lowest RMSE among these three models. Rainfall extremes remain difficult. These results are preliminary, not final model selections or future-weather guarantees.

Seven consecutive forecast dates (lead days 8–14 measured from the last complete observed date). The seven-day observation-to-issuance gap is a fixed historical simulation chosen to reflect the archived 15 December example: complete observations ended 8 December, so then-future dates were 16–22 December. This is not a forecast issued today; actual historical data publication delays were not reconstructed. At each rolling origin, use only observations available through that origin, never observations inside its forecast horizon. All three models use identical origin, date, lead and actual-value keys. The 2024–2025 validation set yields 5,047 eligible origin/target-date rows per target (10,094 total), with origins on or after the training cutoff and target dates within validation. Metrics pool leads 8–14; plots show lead 8 for readability.

Retain all previous A3.1 training figures. Regenerate these A3.2 files by running Notebooks 02, 03 and 04 in order.

## Later checkpoints

- `model_comparison.csv`: one row per target/model, evaluation period/protocol, horizon, validation MAE/RMSE and approved final test metrics. Generate or update only with the formally frozen revised evaluation procedure in Notebook 05; preserve earlier archives.
- `forecasts.csv`: genuine future timestamp, forecast value, target units, and interval bounds if appropriate. Do not relabel historical validation/test predictions as future forecasts.
- Add labelled final test and forecast figures and discuss limitations.

Do not fill final results with fictional practice data or tune based on test performance.

The group confirmed that the lecturer approved the disclosed retrospective test (1 January–8 December 2026). Earlier prototypes and an archived retrospective evaluation already used 2026, so it is not newly unseen evidence. No 2026 model predictions or scores are produced or used for selection in this Checkpoint 2 revision. For Checkpoint 3, compare extra candidates on training and validation only and freeze the revised model and protocol before any agreed retrospective re-evaluation. Do not use prior test outcomes for tuning.
