# Data documentation

## Dataset record

- **Dataset title:** Historical daily weather in Phnom Penh (2015–2026)
- **Provider:** Open-Meteo Historical Weather API, using ERA5 reanalysis (ECMWF / Copernicus Climate Change Service).
- **Source URL:** https://open-meteo.com/en/docs/historical-weather-api
- **Original download date:** 14 December 2026 (confirmed by the group member who supplied the CSV)
- **License:** Open-Meteo specifies CC BY 4.0 for its API data; attribute Open-Meteo and the underlying ERA5 source when redistributing or using the data. See https://open-meteo.com/en/terms and https://creativecommons.org/licenses/by/4.0/.
- **Raw file:** `data/raw/Phnom_Penh_Weather_2015_2026.csv`
- **Requested period:** 2015-01-01 to 2026-12-12 (inclusive).
- **Usable period:** 2015-01-01 to 2026-12-08 (inclusive).
- **Number of downloaded daily rows:** 4,364.
- **Number of complete daily rows:** 4,360.
- **Frequency:** Daily, indexed by calendar date.
- **Approved preferred topic targets:** Daily mean temperature (°C) and daily rainfall total (mm), modeled separately. The preferred topic is approved, as confirmed by the group. If the lecturer requests a single primary target, record that decision before model selection.
- **Forecast horizon:** Seven future daily targets; leads 8–14 from the last used observation (a simulated seven-day observation-to-issue gap).
- **Returned grid point:** latitude 11.50°N, longitude 105.00°E, elevation 14 m.
- **Timezone:** Asia/Bangkok (UTC+7), as recorded in the CSV.

## How to retrieve the data

1. Open the [Historical Weather API page](https://open-meteo.com/en/docs/historical-weather-api).
2. Select Phnom Penh, Cambodia. The documented requested coordinates from our project are 11.5564°N and 104.9282°E; verify these against the original download settings. The CSV reports the returned grid point above, which differs from the requested point.
3. Select 2015-01-01 through 2026-12-12 and the ERA5 historical model (approximately 25 km resolution), as documented in the existing project notebook and root README. Verify the original spatial settings if available.
4. Set the timezone to Asia/Bangkok (UTC+7). Select daily variables only, using the variables and units in the table below.
5. Download the CSV and retain it in `data/raw/`. The original dataset snapshot used in the project is preserved. A later API retrieval may contain corrections or newly published records; do not silently replace the assessed dataset.
6. Record the original generated API request URL if available. It is not embedded in the supplied CSV.

## Column definitions

The first two metadata rows describe the returned location and timezone, followed by a blank line and then the daily data header. In Notebook 01, the metadata is read separately and the weather table is read with `skiprows=3`.

| Original variable | Cleaned column | Description | Unit |
|---|---|---|---|
| time | date | Local calendar date | YYYY-MM-DD |
| temperature_2m_mean | temperature_mean | Daily mean air temperature at 2 m (target candidate) | °C |
| temperature_2m_max | temperature_max | Daily maximum air temperature at 2 m | °C |
| temperature_2m_min | temperature_min | Daily minimum air temperature at 2 m | °C |
| rain_sum | rainfall | Daily total rainfall (target candidate) | mm |
| relative_humidity_2m_mean | humidity | Daily mean relative humidity at 2 m | % |
| pressure_msl_mean | pressure | Daily mean sea-level pressure | hPa |
| wind_speed_10m_mean | wind_speed | Daily mean wind speed at 10 m | km/h |
| cloud_cover_mean | cloud_cover | Mean daily cloud cover | % |
| dew_point_2m_mean | dew_point | Mean daily dew-point temperature at 2 m | °C |
| shortwave_radiation_sum | solar_radiation | Daily total shortwave radiation | MJ/m² |

## Quality checks and preparation

See [Notebook 01](../notebooks/project/01_data_exploration.ipynb) for the executable audit and interpretation.

- The calendar contains no duplicate dates, invalid dates, or missing daily timestamps.
- Each of the ten weather columns has four missing values, on 9–12 December 2026. These are fully empty trailing rows, removed rather than fabricated or interpolated.
- After removing these rows, the dataset contains 4,360 complete consecutive days, with no remaining missing values.
- Dates are parsed and made the chronological index; weather columns are renamed without changing their units.
- Physical quality checks on training data include rainfall nonnegativity, valid humidity/cloud cover percentages, consistent daily temperature ranges, and nonnegative wind speed. No violations were identified.
- Zero rainfall is a valid measurement. Plausible extreme weather is retained rather than automatically treated as invalid or removed.
- No optional treatment or learned preprocessing is fitted using validation or test outcomes.

## Chronological split and suitability

| Partition | Start | End | Days | Purpose |
|---|---|---|---:|---|
| Training | 2015-01-01 | 2023-12-31 | 3,287 | Exploration and model fitting |
| Validation | 2024-01-01 | 2025-12-31 | 731 | Compare models and select a method |
| Retrospective test | 2026-01-01 | 2026-12-08 | 342 | Evaluate frozen method; prior 2026 exposure disclosed |

The history contains multiple complete annual seasonal cycles and permits chronological evaluation at a seven-day horizon. Temperature and rainfall have different variability and short-term dependence, so their forecast accuracy should be assessed separately for both approved preferred-topic targets.

**Evaluation integrity:** Earlier prototypes and archived evaluations inspected 2026. The 2026 exercise is a disclosed retrospective test, not a newly unseen holdout. No model selection or parameter tuning uses the revised test outputs. The group reported that the lecturer approved the disclosed retrospective 2026 test. The uploaded Notebook 05 still contains an approval placeholder, and the actual dated approval/reference and pre-test group-review details have not been supplied in the repository. Record the truthful evidence before submission. The successful technical freeze check does not certify approval.

## Operational forecast snapshot (Notebook 06)

| Attribute | Value |
|---|---|
| File | `data/raw/Phnom_Penh_Weather_Operational.csv` |
| Download/issue date recorded by Notebook 06 | 28 December 2026 |
| Returned period | 2015-01-01–2026-12-21 |
| Complete daily rows | 4,373 |
| Duplicate timestamps / missing daily dates / missing values | 0 / 0 / 0 |
| Returned grid and elevation | 11.50°N, 105.00°E, 7 m |
| Timezone | Asia/Bangkok (UTC+7) |
| New complete dates used | 9–21 December 2026 (13 days) |
| Last used observation | 21 December 2026 |
| Forecast dates | 29 December 2026–4 January 2027 |
| Original snapshot overlap | 4,360 days; 1,968 mean temperature differences (maximum 0.1°C), 0 rainfall differences |

The updated retrieval used the documented ERA5 settings and ten daily variables (no hourly series); the CSV itself does not identify the model or contain the exact request URL. Record the generated API URL and requested dates if available; verify spatial/elevation options. The original grid coordinates and timezone match, but returned elevation differs (14 m vs 7 m). Do not infer the cause from the CSV alone. Preserve original overlapping observations and append only 9–21 December for forecast state; do not overwrite the assessed dataset or refit on 2026. Both snapshots are kept in the repository.

Normalized-line-ending SHA-256 (CRLF normalized to LF):
- Original: `e3f1e1f404788875dcb3f4ec821f47e78b760a1b47908a5c06eb728944bb3097`
- Operational: `671c0f459d0c4d59ffcce36eb002a603ff978706df49c11ff6a137a7b57cfac0`

See [forecast run record](../results/forecast_run_record.csv) for provenance. Seven future daily target dates. The protocol simulates a fixed seven-calendar-day gap from the last usable observation to issuance, so the eligible leads are 8–14 from the observation origin (not 1–7). Actual historical release times were not reconstructed.

## Limitations

ERA5 provides gridded reanalysis estimates rather than direct station measurements at the exact project location. Recent observations may be delayed; the final forecast origin must reflect observations actually available. Rainfall is variable and local extremes may be difficult to predict. The project is educational and is not an official weather forecast or warning.

## Attribution and reproducibility

Source: Open-Meteo Historical Weather API (ERA5 reanalysis; ECMWF / Copernicus Climate Change Service). This project renames columns, audits availability, removes fully empty trailing rows, and produces training-only plots; the raw dataset is preserved unchanged. Run the official project notebooks in order. Any updated file, settings, or date range should be recorded and the results regenerated before submission.
