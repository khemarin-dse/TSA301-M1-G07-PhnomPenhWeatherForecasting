# Forecasting Daily Rainfall and Temperature in Phnom Penh

**TSA301 – Time Series Analysis | DSE Year 3 – M1 | Group 07**

**Status (28 December 2026):** Six project notebooks executed; validation, retrospective evaluation and final seven-day forecast outputs present. Approval evidence, team contribution confirmation, final presentation PDF and recorded submission still require review.

## Project objective

Forecast daily mean temperature (°C) and total rainfall (mm) separately to support short-term planning for outdoor activities and routine operations in Phnom Penh, Cambodia. This is an educational statistical forecasting project, not an official weather service.

## Dataset

| Attribute | Original assessment snapshot | Operational forecast snapshot |
|---|---|---|
| Provider | Open-Meteo Historical Weather API, ERA5 | Open-Meteo historical weather, same returned grid |
| Download date | 14 Dec 2026 | 28 Dec 2026 (run record) |
| Requested/returned dates | 2015-01-01–2026-12-12 | 2015-01-01–2026-12-21 (returned) |
| Complete daily observations | 4,360 through 8 Dec 2026 | 4,373 through 21 Dec 2026 |
| Returned grid | 11.50°N, 105.00°E; elevation 14 m | 11.50°N, 105.00°E; elevation 7 m |
| Timezone | Asia/Bangkok (UTC+7) | Asia/Bangkok (UTC+7) |

The original CSV is preserved unchanged. Four fully empty trailing days were removed during preparation; valid zero rainfall and plausible extremes were retained. The operational CSV supplies 13 additional complete days. Across the original usable overlap, 1,968 daily mean temperatures differ by at most 0.1°C and rainfall is identical. The old snapshot is retained for all overlapping dates and only new observations are appended for the forecast state. See [data documentation](data/README.md) and [source](https://open-meteo.com/en/docs/historical-weather-api).

## Chronological methodology

| Partition | Period | Days | Purpose |
|---|---|---:|---|
| Train | 2015–2023 | 3,287 | EDA and fitting |
| Validation | 2024–2025 | 731 | Candidate comparison and selection |
| Retrospective test | 1 Jan–8 Dec 2026 | 342 | Evaluate selected procedures |
| Operational update | 9–21 Dec 2026 | 13 | Update forecast state only |

Seven future daily target dates. The protocol simulates a fixed seven-calendar-day gap from the last usable observation to issuance, so the eligible leads are 8–14 from the observation origin (not 1–7). Actual historical release times were not reconstructed. All candidates use matched rolling origins, target dates and leads with parameters fitted on training alone. There are 5,047 eligible validation forecasts per target and 2,324 retrospective forecasts per target, excluding target/lead combinations whose origin predates the relevant fitting cutoff. No random shuffle is used.

Earlier prototypes and archived evaluations inspected 2026. The 2026 exercise is a disclosed retrospective test, not a newly unseen holdout. No model selection or parameter tuning uses the revised test outputs. Frozen selection commit: `46a3ca8b91d8125b559d5e798b92928c866a1440`. Notebook 05 and 06 saved outputs report the successful freeze and data checks. The group reported that the lecturer approved the disclosed retrospective 2026 test. The uploaded Notebook 05 still contains an approval placeholder, and the actual dated approval/reference and pre-test group-review details have not been supplied in the repository. Record the truthful evidence before submission. The successful technical freeze check does not certify approval.

## Training-data findings (Checkpoint 1)

- Mean temperature 28.74°C; hottest average month April (30.57°C).
- Mean daily rainfall 3.88 mm; October is wettest on average (249.41 mm/month), February driest (13.29 mm/month).
- Lag-1 autocorrelation: temperature about 0.89, rainfall about 0.48. Temperature is more persistent; seasonal comparisons are useful.
- Rainfall is intermittent; about 30.4% of training days have zero rain.

[Training temperature](results/figures/training_temperature.png) · [Training rainfall](results/figures/training_rainfall.png) · [Monthly temperature](results/figures/training_monthly_temperature.png) · [Monthly rainfall](results/figures/training_monthly_rainfall.png) · [Autocorrelation](results/figures/training_autocorrelation.png)

## Baselines and statistical models (Checkpoints 2 and 3)

- **Naïve:** use the latest observation for every lead.
- **Seasonal naïve:** use the same calendar date in the prior year (Feb 29 maps to Feb 28).
- **SES:** exponentially smoothed level; training alpha = 1.00 for temperature, 0.20 for rainfall.
- **Additive seasonal smoothing:** level plus seasonal component, period 365; training grid fit.
- **Restricted ARIMA:** ARIMA(1,1,0) for temperature; ARIMA(1,0,0) for rainfall, conditional least squares.
- **Restricted SARIMA:** SARIMA(1,0,0)(0,1,0)[365] for both targets.

Training stationarity/differencing, ACF/PACF and residual diagnostics informed the candidate assessment. Comparison selects lowest validation MAE; near-exact ties favour the simpler method. RMSE emphasizes large errors and is used for interpretation. See [model settings](results/cp3_model_settings.csv) and [evaluation protocol](docs/evaluation_protocol.md).

| Candidate | Temp MAE (°C) | Temp RMSE (°C) | Rain MAE (mm) | Rain RMSE (mm) |
| --- | --- | --- | --- | --- |
| Naïve | 1.086 | 1.378 | 4.345 | 7.690 |
| Seasonal naïve | 1.410 | 1.729 | 4.459 | 7.544 |
| SES | 1.086 | 1.378 | 3.535 | 5.842 |
| Seasonal smoothing | 1.297 | 1.653 | 3.568 | 5.875 |
| ARIMA | 1.092 | 1.386 | 4.287 | 6.183 |
| SARIMA | 1.344 | 1.657 | 4.513 | 7.728 |

Temperature: naïve ties SES and is simpler. Rainfall: SES improves MAE by approximately 18.6% relative to naïve. More complex methods did not improve the selection metric. Residual diagnostics show remaining dependence, especially rainfall; the chosen models do not represent atmospheric processes.

### Selected-model retrospective results

| Target | Selected method | Validation MAE | Validation RMSE | Retrospective MAE | Retrospective RMSE |
| --- | --- | --- | --- | --- | --- |
| Mean temperature (°C) | Naïve | 1.086 | 1.378 | 1.071 | 1.365 |
| Rainfall (mm) | SES | 3.535 | 5.842 | 3.812 | 7.108 |

Temperature test MAE/RMSE are slightly lower than validation, while rainfall MAE rises by about 7.8% and RMSE by about 21.7%. Larger rainfall errors remain important: the higher RMSE is consistent with difficulty predicting large deviations. Model choices remain unchanged because selection used validation MAE, not test performance.

[Full comparison](results/model_comparison.csv) · [Test predictions](results/test_predictions.csv) · [Errors by lead](results/test_selected_lead_metrics.csv) · [Temperature test plot](results/figures/test_forecast_temperature_mean.png) · [Rainfall test plot](results/figures/test_forecast_rainfall.png) · [Review](docs/checkpoint3_review.md)

## Final seven-day forecast (A4.1)

Issued 28 December 2026 (UTC+7); last used observation 21 December. Forecast dates: 29 December 2026–4 January 2027, leads 8–14. These are the archived forecasts issued on that date, not a continually updated weather service.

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

![Temperature forecast](results/figures/final_forecast_temperature_mean.png)

![Rainfall forecast](results/figures/final_forecast_rainfall.png)

[Forecast CSV](results/forecasts.csv) · [Run record](results/forecast_run_record.csv) · [Interval coverage](results/forecast_interval_coverage.csv) · [Final numerical summary](docs/final_results_summary.md)

## Reproducibility and run order

Clone/update the shared Git repository and open its root in VS Code. The final evaluation checks Git ancestry, frozen files and original raw file hash, so a downloaded ZIP alone cannot rerun these checks.

```powershell
python -m pip install -r requirements.txt
```

| Notebook | Purpose |
|---|---|
| [01](notebooks/project/01_data_exploration.ipynb) | Problem, data audit and training-only EDA |
| [02](notebooks/project/02_data_preparation.ipynb) | Chronological preparation and train/validation CSVs |
| [03](notebooks/project/03_baseline_forecasting.ipynb) | Baselines |
| [04](notebooks/project/04_model_implementation.ipynb) | SES and additional statistical candidates |
| [05](notebooks/project/05_model_evaluation.ipynb) | Fair comparison, selection and retrospective evaluation |
| [06](notebooks/project/06_final_forecast.ipynb) | Archived final forecast with uncertainty |

Preserve the frozen files and both raw snapshots. Use the verified repository and existing run configuration to reproduce Notebook 05/06. Notebooks 01–04 may regenerate numerical files with small differences in other environments; do not replace frozen committed outputs with incompatible versions. See [getting started](docs/getting_started.md). The final run record stores the original issue and operational hash; later runs must match that archived record, or explicitly make a new current issue with suitable data. No test-based tuning. The technical audit recomputed all 4,648 test rows, 14 final forecasts and interval coverage from the archived inputs and confirmed agreement with CSVs.

## Limitations and improvement

ERA5 is reanalysis, not a local station reading; errors can reflect grid, resolution and publication delay. Rainfall is intermittent, extreme events are hard to estimate, and overlapping forecasts are dependent. The empirical interval method assumes historical error distributions are relevant; performance may differ in changing conditions. Potential improvements include true unseen future observations, verified historical release times, local station checks, and atmospheric predictors available at issuance.

## Team and submission

| Member | Name / GitHub username | Responsibility |
|---|---|---|
| Phat Khemarin (Team Leader) | khemarin-dse | Team coordination, model validation, model selection and pull request reviews |
| Chrin Bunsotepisey | chrinbunsotepisey-maker | Data collection, data cleaning, exploratory data analysis, final evaluation and forecasting |
| Phan Sokunreaksa | ReaksaDD | Data preparation, baseline forecasting and simple exponential smoothing |
| Kong Tana | tanajr2006-cloud | Statistical model implementation, ARIMA, SARIMA and model diagnostics |
| Sum Sophearanut | sumsophearanut | Retrospective evaluation and final forecasting notebook preparation |

See [contributions](docs/team_contributions.md) and [final checklist](docs/final_portfolio_checklist.md). Finish recording actual approval and review evidence, member details, submission reference and presentation PDF. A3.3 is due 30 Dec; A4.1/A4.2 due 4 Jan 2027. Lecturer access was reported accepted; reconfirm before submission.

## References

Open-Meteo Historical Weather API and ERA5 (ECMWF/Copernicus); lecturer's TSA301 Final Project Guide v9, Week 12 Practical Forecasting and Final Project Completion Workshop; Forecasting: Principles and Practice, pandas, statsmodels and GitHub learning resources. See [resources](docs/resources.md) and [data licence/attribution](data/README.md). 