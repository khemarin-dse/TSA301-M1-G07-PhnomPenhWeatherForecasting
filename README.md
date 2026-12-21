# Forecasting Daily Rainfall and Temperature in Phnom Penh

**TSA301 – Time Series Analysis | DSE Year 3 – M1 | Group 07**  
**Current stage:** Checkpoint 2 (A3.2) – Baseline and Models, due 25 December 2026. Technical package verified 21 December 2026; group review/submission pending.

## Project Overview

This project aims to forecast daily rainfall and mean temperature in Phnom Penh, Cambodia, using historical weather data and traditional time series forecasting techniques. Short-term estimates can support decisions by people and organizations planning outdoor activities and weather-sensitive daily operations.

The preferred topic is approved, as confirmed by our group. The forecasts are educational estimates and are not a substitute for official weather forecasts or warnings.

## Objectives

- Analyze historical temperature and rainfall patterns using training data.
- Examine data quality, seasonality and relationships with past values.
- Develop and compare a simple baseline and suitable traditional forecasting methods.
- Evaluate forecast accuracy with chronological validation and a fixed evaluation procedure.
- Generate seven-day weather forecasts and explain their practical limitations.

## Dataset Information

| Attribute | Description |
|---|---|
| Data Source | [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api) |
| Original download date | 14 December 2026 |
| Location | Phnom Penh, Cambodia (returned grid point: 11.50°N, 105.00°E) |
| Weather Model | ERA5 reanalysis (ECMWF / Copernicus Climate Change Service) |
| Downloaded period | 1 January 2015 – 12 December 2026 |
| Usable period | 1 January 2015 – 8 December 2026 |
| Total valid observations | 4,360 daily records |
| Frequency | Daily (UTC+7, Asia/Bangkok) |
| Target variables | Daily mean temperature (°C) and rainfall total (mm), modeled separately |
| Forecast horizon | Seven daily targets (lead days 8–14 from the last complete observation; fixed 7-day observation-to-issuance gap) |
| Licence | Open-Meteo API data: CC BY 4.0; attribute Open-Meteo and the underlying ERA5 source |

Dataset retrieval, metadata, missing-value treatment and limitations are recorded in [data/README.md](data/README.md).

## Methodology

The project follows the lecturer's official scaffold, using the six project notebooks:

| Notebook | Purpose | Checkpoint |
|---|---|---|
| [01_data_exploration.ipynb](notebooks/project/01_data_exploration.ipynb) | Forecasting problem, data audit, chronological split and training-only exploration | A3.1 |
| [02_data_preparation.ipynb](notebooks/project/02_data_preparation.ipynb) | Repeatable data preparation and split | A3.2 |
| [03_baseline_forecasting.ipynb](notebooks/project/03_baseline_forecasting.ipynb) | Implement baseline forecasts | A3.2 |
| [04_model_implementation.ipynb](notebooks/project/04_model_implementation.ipynb) | Implement additional taught model and compare on validation | A3.2 |
| [05_model_evaluation.ipynb](notebooks/project/05_model_evaluation.ipynb) | Fair comparison, freeze selection and evaluate test results | A3.3 |
| [06_final_forecast.ipynb](notebooks/project/06_final_forecast.ipynb) | Final forecast, limitations and decision support | A4.1 |

### Chronological evaluation plan

| Partition | Dates | Days | Purpose |
|---|---|---:|---|
| Training | 2015–2023 | 3,287 | Exploration and model fitting |
| Validation | 2024–2025 | 731 | Model comparison and selection |
| Planned retrospective test | 1 Jan–8 Dec 2026 | 342 | Approved retrospective evaluation of frozen method; not newly unseen |

We avoid random splitting and compare methods at matching forecast origins, target timestamps and forecast horizons. Observations after the forecast origin are not used in that forecast.

**Evaluation integrity:** The group confirmed that the lecturer approved the disclosed retrospective test (1 January–8 December 2026). Earlier prototypes and an archived retrospective evaluation already used 2026, so it is not newly unseen evidence. No 2026 model predictions or scores are produced or used for selection in this Checkpoint 2 revision. For Checkpoint 3, compare extra candidates on training and validation only and freeze the revised model and protocol before any agreed retrospective re-evaluation. Do not use prior test outcomes for tuning.

## Forecasting Models

We implemented three traditional time-series forecasting methods:

- **Naïve (persistence):** uses the most recent available observation for every forecast lead.
- **Seasonal naïve:** uses the corresponding calendar date of the previous year (29 February maps to 28 February if necessary).
- **Simple Exponential Smoothing (SES):** smooths recent observations to estimate the current level. Training-only one-step MSE selects alpha from 0.05 to 1.00 in increments of 0.05; the initial level is the first training observation. Alpha remains fixed during validation.

The training EDA supports comparing recent-value and annual seasonal baselines. SES is an additional taught method which provides a smoothed level benchmark without complex features. It does not explicitly represent seasonal cycles or weather drivers; comparison with both baselines is important.

Week 12 teaches naïve, seasonal naïve, exponential smoothing, ARIMA and SARIMA. For A3.2, the two benchmarks and SES meet the baseline-plus-learned-model objective. The pandas SES recurrence is conceptually equivalent to the classroom implementation, but its initial level and alpha fitting procedure differ. In A3.3, consider suitable statistical candidates (including ARIMA/SARIMA and seasonal smoothing) with training-only stationarity, differencing, ACF/PACF and appropriate residual diagnostics; retain only justified methods.

## Checkpoint 1: Initial results

Notebook 01 found four fully missing trailing records (9–12 December 2026). After removing them, the dataset contains 4,360 complete daily dates. Data are kept in chronological order; valid zero rainfall and physically plausible extremes are retained.

Preliminary exploration was restricted to training years 2015–2023:

- Mean daily temperature: 28.74°C.
- Mean daily rainfall: 3.88 mm.
- Temperature exhibits a recurring warmer period around April; average rainfall is highest in October and lowest in February.
- One-day autocorrelation is approximately 0.89 for temperature and 0.48 for rainfall, suggesting stronger short-term persistence for temperature.
- Rainfall is intermittent, and extreme rainfall remains difficult to estimate from historical values alone.

These findings justify comparing simple recent-value and seasonal methods. No final forecast accuracy or future forecasts are reported for A3.1.

### Figures

- [Daily temperature: training period](results/figures/training_temperature.png)
- [Daily rainfall: training period](results/figures/training_rainfall.png)
- [Average monthly temperature](results/figures/training_monthly_temperature.png)
- [Average monthly rainfall](results/figures/training_monthly_rainfall.png)
- [Selected-lag autocorrelation](results/figures/training_autocorrelation.png)

## Checkpoint 2: Preliminary validation results

Seven consecutive forecast dates (lead days 8–14 measured from the last complete observed date). The seven-day observation-to-issuance gap is a fixed historical simulation chosen to reflect the archived 15 December example: complete observations ended 8 December, so then-future dates were 16–22 December. This is not a forecast issued today; actual historical data publication delays were not reconstructed. At each rolling origin, use only observations available through that origin, never observations inside its forecast horizon. All three models use identical origin, date, lead and actual-value keys. The 2024–2025 validation set yields 5,047 eligible origin/target-date rows per target (10,094 total), with origins on or after the training cutoff and target dates within validation. Metrics pool leads 8–14; plots show lead 8 for readability.

| Target | Unit | Model | MAE | RMSE |
|---|---|---|---:|---:|
| Mean temperature | °C | Naïve | 1.086 | 1.378 |
| Mean temperature | °C | Seasonal naïve | 1.410 | 1.729 |
| Mean temperature | °C | SES | 1.086 | 1.378 |
| Rainfall | mm | Naïve | 4.345 | 7.690 |
| Rainfall | mm | Seasonal naïve | 4.459 | 7.544 |
| Rainfall | mm | SES | 3.535 | 5.842 |

Temperature SES (alpha = 1.00) equals naïve, so naïve is the simpler preliminary candidate. Rainfall SES (alpha = 0.20) reduces validation MAE by about 18.6% relative to naïve, and has the lowest RMSE among these three models. Rainfall extremes remain difficult. These results are preliminary, not final model selections or future-weather guarantees.

- [Validation comparison](results/validation_model_comparison.csv)
- [SES parameters](results/ses_parameters.csv)
- [Temperature actual vs baseline (lead 8)](results/figures/validation_baseline_temperature.png)
- [Rainfall actual vs baseline (lead 8)](results/figures/validation_baseline_rainfall.png)
- [Temperature actual vs all three models (lead 8)](results/figures/validation_ses_temperature.png)
- [Rainfall actual vs all three models (lead 8)](results/figures/validation_ses_rainfall.png)

The validation comparison is preliminary. Notebook 04 also displays a single example origin (17 December 2025) with all seven matched forecasts, illustrating the Week 12 fixed-origin concept. The group confirmed that the lecturer approved the disclosed retrospective test (1 January–8 December 2026). Earlier prototypes and an archived retrospective evaluation already used 2026, so it is not newly unseen evidence. No 2026 model predictions or scores are produced or used for selection in this Checkpoint 2 revision. For Checkpoint 3, compare extra candidates on training and validation only and freeze the revised model and protocol before any agreed retrospective re-evaluation. Do not use prior test outcomes for tuning.

## Intended Decision

Estimated temperature and rainfall can inform short-term weather-related planning for outdoor activities, agriculture and daily operations. Users should account for uncertainty, the spatial resolution and publication delay of reanalysis data, and local weather variability. The model is not intended for safety-critical decisions or official weather warnings.

## Team Members

Group 07 – Time Series Analysis (existing DSSA group)

| Member | Name | GitHub username | Primary responsibility |
|---|---|---|---|
| Member 1 (Team Leader) | [Name] | [GitHub username] | Team coordination and review |
| Member 2 | [Name] | [GitHub username] | [Agreed responsibility] |
| Member 3 | [Name] | [GitHub username] | [Agreed responsibility] |
| Member 4 | [Name] | [GitHub username] | [Agreed responsibility] |
| Member 5 | [Name] | [GitHub username] | [Agreed responsibility] |

A3.1 coordinator: [Your name / GitHub username]. Confirm actual roles with the group and record them here. See [team contribution log](docs/team_contributions.md) for actual work and evidence.

The lecturer has accepted the repository invitation, as confirmed by the group.

## Project documentation

- [Project proposal](docs/project_proposal.md)
- [Data documentation](data/README.md)
- [Team contributions](docs/team_contributions.md)
- [Official checkpoint checklist](docs/checkpoint_checklist.md)
- [Getting started](docs/getting_started.md)

## How to reproduce Checkpoints 1 and 2

1. Clone or update the group repository: https://github.com/khemarin-dse/TSA301-M1-G07-PhnomPenhWeatherForecasting
2. Open the repository folder in VS Code, select a Python 3 kernel, and install the dependencies in the repository terminal:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Keep the original CSV in `data/raw/Phnom_Penh_Weather_2015_2026.csv`. Do not replace it or change split dates.
4. Run Notebook 01 for the data audit and training-only EDA. For A3.2, open Notebooks 02, 03 and 04 in order and choose **Run All** in each.
5. Notebook 02 exports `data/processed/train.csv` and `validation.csv`. Notebook 03 exports baseline predictions, MAE/RMSE and plots. Notebook 04 exports aligned validation predictions, all-model metrics, SES parameters and plots. See [results documentation](results/README.md).
6. Check that the regenerated results match the expected tables and that all members review the work. Record the actual contributor, dependency versions and commit/PR evidence before submitting the dated checkpoint commit or tag.

Technical rerun of code cells from a fresh folder (21 December 2026): Python 3.12.16, pandas 2.2.3, NumPy 2.3.5, Matplotlib 3.10.8. Notebooks 02, 03 and 04 executed 10, 10 and 11 code cells respectively without errors. All seven generated CSV tables matched the archived lead-8–14 validation evidence. The group must confirm reproducibility in its own VS Code/Jupyter environment. Keep existing working dependencies.

Raw CSV SHA-256 for snapshot verification: `e3f1e1f404788875dcb3f4ec821f47e78b760a1b47908a5c06eb728944bb3097`.

The separately distributed Learning Materials and fictional practice data are not part of the assessed project.

## References and AI Assistance

- [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api); [Open-Meteo Terms and Licence](https://open-meteo.com/en/terms). ERA5 reanalysis source: ECMWF / Copernicus Climate Change Service.
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*, [Time Series Graphics](https://otexts.com/fpp3/graphics.html) and [The Forecaster's Toolbox](https://otexts.com/fpp3/toolbox.html).
- [pandas Time Series Tutorial](https://pandas.pydata.org/docs/getting_started/intro_tutorials/09_timeseries.html).
- [statsmodels Exponential Smoothing Examples](https://www.statsmodels.org/stable/examples/notebooks/generated/exponential_smoothing.html), as a conceptual reference for SES; our equivalent recurrence is implemented using pandas.
- Lecturer's TSA301 Final Project Guide v9, official GitHub Project Scaffold v9 and separate learning exercises; TSA301 Week 12 Practical Forecasting (21 December 2026).

ChatGPT assisted with adapting the notebook, drafting code and documentation, and explaining the analysis. The team verifies the results and must be able to explain the work and actual individual contributions.

## Project Status

- **A3.1:** data audit and exploration prepared; preserve the group's existing checkpoint review/submission evidence.
- **A3.2:** Notebooks 02–04 and preliminary results verified in a clean rerun. Team review, contributor details, local reproducibility confirmation and dated submission evidence remain to be recorded.
- **A3.3:** revised statistical candidate comparison, diagnostics, selection freeze and any agreed retrospective re-evaluation remain pending. A separate earlier archived evaluation exists; do not treat it as new unseen evidence.
- **A4.1/A4.2:** revised future forecast, portfolio and individual defence remain pending; the earlier forecast archive is preserved separately.
