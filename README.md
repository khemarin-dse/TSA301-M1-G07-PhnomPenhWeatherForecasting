# Forecasting Daily Rainfall and Temperature in Phnom Penh

**TSA301 – Time Series Analysis | DSE Year 3 – M1 | Group 07**  
**Current stage:** Checkpoint 1 (A3.1) – Problem and Data Suitability, due 21 December 2026.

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
| Forecast horizon | 7 days (lead days 1–7) |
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
| Planned retrospective test | 1 Jan–8 Dec 2026 | 342 | Evaluate frozen method, subject to lecturer confirmation |

We avoid random splitting and compare methods at matching forecast origins, target timestamps and forecast horizons. Observations after the forecast origin are not used in that forecast.

**Evaluation integrity:** Early prototypes have already reported some 2026 model results; these are exploratory and not newly unseen evidence. The official Notebook 01 does not evaluate 2026. We will freeze model selections without tuning on those prior results and confirm with the lecturer whether the planned test dates are acceptable or a genuinely unseen later holdout is required.

## Forecasting Models

The following are proposed candidates for Checkpoint 2, not finalized models:

- Naïve (persistence) forecasting — baseline.
- Seasonal naïve forecasting — seasonal baseline.
- Simple Exponential Smoothing (SES) — additional taught forecasting method.

We will compare the candidates using validation MAE and RMSE and justify the final selection. Advanced machine learning, ARIMA and SARIMA are not required at this stage.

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

## How to reproduce Checkpoint 1

1. Clone or open the group repository: https://github.com/khemarin-dse/TSA301-M1-G07-PhnomPenhWeatherForecasting
2. From the repository root, install the dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Keep the original dataset in `data/raw/Phnom_Penh_Weather_2015_2026.csv`.
4. Open `notebooks/project/01_data_exploration.ipynb` in VS Code or Jupyter. Select **Run All** to execute the notebook in order and save the labelled training figures in `results/figures/`.
5. Record the actual Python and package versions after verifying the local run. The separate Learning Materials ZIP and its fictional practice data are not included in the assessed repository.

## References

- [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api); [Open-Meteo Terms and Licence](https://open-meteo.com/en/terms). ERA5 reanalysis source: ECMWF / Copernicus Climate Change Service.
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*, [Time Series Graphics](https://otexts.com/fpp3/graphics.html) and [The Forecaster's Toolbox](https://otexts.com/fpp3/toolbox.html).
- [pandas Time Series Tutorial](https://pandas.pydata.org/docs/getting_started/intro_tutorials/09_timeseries.html).
- [statsmodels Exponential Smoothing Examples](https://www.statsmodels.org/stable/examples/notebooks/generated/exponential_smoothing.html), for the next checkpoint.
- Lecturer's TSA301 Final Project Guide v9, official GitHub Project Scaffold v9 and separate learning exercises.

## Project Status

**In progress: Checkpoint 1 (A3.1).** The data audit and training-only exploration notebook have been prepared and run. Confirm team details, alternative registration, shared review, and checkpoint commit/submission before marking A3.1 complete. Later checkpoints will implement and compare the forecasting models and produce the final forecast.
