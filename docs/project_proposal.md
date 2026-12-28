# A3.1 — Project proposal

**Course:** TSA301 Time Series Analysis, DSE Year 3 – M1  
**Group:** G07 (existing DSSA group)  
**Project:** Forecasting Daily Rainfall and Temperature in Phnom Penh  
**Checkpoint deadline:** 21 December 2026  
**Repository:** https://github.com/khemarin-dse/TSA301-M1-G07-PhnomPenhWeatherForecasting

## 1. Forecasting problem and intended decision

People and organizations planning outdoor activities in Phnom Penh may benefit from an estimate of temperature and rainfall over the next seven days. The project investigates whether historical daily weather observations can support short-term planning, such as adjusting activity schedules or preparing for possible rain and heat.

**Forecasting question:** How accurately can traditional time series methods estimate daily mean temperature and daily rainfall for seven future calendar dates, using observations available at each forecast origin? The revised evaluation simulates a seven-day delay, giving leads 8–14 from the last used observation.

- **Preferred-topic targets (approved):** Daily mean temperature (°C) and daily rainfall total (mm).
- **Scope:** The preferred topic covering temperature and rainfall is approved, as confirmed by the group. The series will be modeled and evaluated separately; if the lecturer requires a single primary target, document the choice before model selection.
- **Time index and frequency:** Daily local calendar dates (UTC+7).
- **Forecast horizon:** Seven future daily targets; leads 8–14 from the last used observation under the revised delay simulation, not an entire year of daily weather.
- **Intended use:** One input for short-term activity planning, not a guarantee or substitute for official weather services.

## 2. Dataset and suitability

The dataset comes from the [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api) with ERA5 reanalysis as the documented model. Open-Meteo specifies CC BY 4.0 for API data; attribution applies. See [data documentation](../data/README.md) for the download settings, original raw file, column schema, license and limitations.

The CSV was originally downloaded on 14 December 2026. The downloaded calendar covers 2015-01-01 to 2026-12-12 (4,364 daily dates). Four fully empty trailing records are excluded, leaving 4,360 usable daily observations up to 2026-12-08. The returned grid point is 11.50°N, 105.00°E (timezone Asia/Bangkok, UTC+7).

Notebook 01 reports no duplicate or missing daily timestamps. After removing the empty trailing dates, there are no missing values. The training data pass the stated physical-range checks. Plausible extremes and zero rainfall remain in the data. The history spans several annual cycles and supports chronological evaluation of a short forecast horizon.

## 3. Initial exploration (training data only)

The [data exploration notebook](../notebooks/project/01_data_exploration.ipynb) establishes these preliminary findings for 2015–2023:

- Mean daily temperature is 28.74°C and mean daily rainfall is 3.88 mm.
- April is the warmest month on average (30.57°C), and December is the coolest (27.32°C).
- October has the greatest average monthly rainfall total (249.41 mm), while February has the lowest (13.29 mm).
- Approximately 30.4% of training days have zero rainfall.
- One-day autocorrelation is approximately 0.89 for temperature and 0.48 for rainfall, indicating stronger short-term persistence for temperature. Annual lag correlations are approximately 0.43 and 0.22, respectively.

Training-data figures:
- [Daily temperature](../results/figures/training_temperature.png)
- [Daily rainfall](../results/figures/training_rainfall.png)
- [Monthly temperature](../results/figures/training_monthly_temperature.png)
- [Monthly rainfall](../results/figures/training_monthly_rainfall.png)
- [Selected-lag autocorrelation](../results/figures/training_autocorrelation.png)

These are descriptive observations, not proof of a climate trend or evidence that a specific method is best. ERA5 reanalysis differs from direct station measurements, and rainfall spikes are difficult to reproduce with simple historical methods.

## 4. Forecasting methodology and evaluation (updated 28 Dec 2026)

Original Checkpoint 2 candidate methods:
- Naïve forecasting as a recent-value benchmark.
- Seasonal naïve forecasting as a seasonal benchmark, subject to training evidence.
- Simple exponential smoothing (SES) as an additional taught method. It gives recent observations more weight but has no explicit seasonal component.

The split is chronological: training 2015–2023 (3,287 days); validation 2024–2025 (731 days); retrospective test 2026-01-01 to 2026-12-08 (342 days). We use training data for initial modelling choices, compare candidates on validation with MAE and RMSE, and freeze selection and evaluation rules before formal testing. All methods must use matching origin, target date, lead time and information availability.

**Revised Checkpoint 3:** additive seasonal smoothing, restricted ARIMA(1,1,0) for temperature / (1,0,0) for rainfall, and restricted SARIMA(1,0,0)(0,1,0)[365] for both targets were added. Six comparable validation models were evaluated. Naïve temperature and SES rainfall were selected on validation MAE; see [full comparison](../results/model_comparison.csv). Earlier prototypes and archived evaluations inspected 2026. The 2026 exercise is a disclosed retrospective test, not a newly unseen holdout. No model selection or parameter tuning uses the revised test outputs. The group reported that the lecturer approved the disclosed retrospective 2026 test. The uploaded Notebook 05 still contains an approval placeholder, and the actual dated approval/reference and pre-test group-review details have not been supplied in the repository. Record the truthful evidence before submission. The successful technical freeze check does not certify approval.

The final operational CSV was downloaded on 28 December 2026 and supplies 13 additional days through 21 December. The original assessment data are preserved. The archived issue on 28 December predicts 29 December–4 January, with uncertainty documented in [final results](final_results_summary.md). This update records implementation progress without changing the approved topic.

## 5. Topic registration — due 17 December

| Field | Preferred topic | Alternative topic |
|---|---|---|
| Topic | Forecasting Daily Rainfall and Temperature in Phnom Penh | Forecasting Daily Relative Humidity in Phnom Penh (tentative alternative; confirm registration) |
| Category | Weather and Climate | Weather and Climate (proposed) |
| Dataset | https://open-meteo.com/en/docs/historical-weather-api | Same Open-Meteo dataset (proposed) |
| Target | Daily mean temperature (°C) and daily rainfall (mm) | Daily mean relative humidity (%) (proposed) |
| Frequency | Daily | Daily (proposed) |
| Horizon | 7 days | 7 days (proposed) |
| Intended decision | Short-term outdoor/weather-sensitive activity planning | Humidity-sensitive outdoor and daily activity planning (proposed) |

- Registration and duplicate/category capacity check: [CONFIRM against class registration list].
- Preferred-topic approval status: Approved (confirmed by group member).
- Target approval date: 18 December.
- Confirm the exact alternative entry and category/duplicate status against the registration sheet; the humidity alternative is tentative and not represented as separately approved.
- Retrospective test range: 2026-01-01 to 2026-12-08; previously examined, as disclosed above.

## 6. Team plan and milestones

Use the existing DSSA group and the actual agreed team roles. The following is a proposed division of the remaining work, to be confirmed at group review. Do not present it as completed individual work.

| Assignment | Planned responsibility |
|---|---|
| Member responsible for A3.1 | Prepare data documentation, Notebook 01, proposal and checkpoint evidence. |
| Team leader | Confirm registered topic, repository access, coordinate group review and pull requests. |
| Assigned A3.2 contributors | Complete preparation, baseline and taught-model implementation in Notebooks 02–04. |
| Assigned A3.3 contributors | Review fair evaluation and complete Notebook 05. |
| Assigned A4 contributors | Complete Notebook 06, final documentation and presentation; all members prepare for individual defence. |

Record member names, GitHub usernames and confirmed responsibilities in the main README and [contribution log](team_contributions.md). [Fill in the group members, GitHub usernames and agreed assignment of remaining notebooks.]

| Milestone | Due |
|---|---|
| Topic registration | 17 Dec 2026 |
| A3.1 – Problem and data suitability | 21 Dec 2026 |
| A3.2 – Baseline and models | 25 Dec 2026 |
| A3.3 – Validation and evaluation | 30 Dec 2026 |
| A4.1/A4.2 – Portfolio and individual defence | 4 Jan 2027 |

The lecturer has accepted the repository invitation, as confirmed by the group member. At the A3.1 review, the group will verify access, contributions, registration details and reproducibility, then submit one repository link and dated commit/tag via the lecturer's announced channel.

## 7. Sources and academic integrity

- Open-Meteo Historical Weather API: https://open-meteo.com/en/docs/historical-weather-api
- Lecturer's Final Project Guide v9 and official Project Scaffold v9.
- Forecasting: Principles and Practice – [Time series graphics](https://otexts.com/fpp3/graphics.html) and [Forecasting toolbox](https://otexts.com/fpp3/toolbox.html).
- pandas [time series tutorial](https://pandas.pydata.org/docs/getting_started/intro_tutorials/09_timeseries.html).

ChatGPT assisted with drafting documentation, adapting code and explaining results. Each group member must verify the analysis, identify their real work and be able to explain the code and modelling choices. Practice materials and fictional data remain outside the assessed repository.
