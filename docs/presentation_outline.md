# Team presentation — actual result outline

Group 07 | TSA301 | 4 January 2027. This outline is ready to turn into slides, but is not the required PDF. Use the archived 28 December issue, not a claim about weather after the presentation date.

1. **Problem and decision:** Forecast daily temperature (°C) and rainfall (mm) for seven future dates; educational outdoor planning aid.
2. **Data and EDA:** Original 4,360 usable days, 4 trailing empty rows; operational 4,373 days. Plot training monthly temperature/rainfall. Temperature mean 28.74°C, April hottest (30.57°C); October wettest (249.41 mm/month). Lag-1 0.89 temperature and 0.48 rain.
3. **Chronological evaluation:** 2015–2023 training, 2024–2025 validation, 2026 approved retrospective evaluation (reported approval, actual reference to record; prior exposure disclosed). Fixed observation-to-issue gap of 7 days; leads 8–14. Compare same origins/dates.
4. **Methods and diagnostics:** Naïve, seasonal naïve, SES, seasonal smoothing, ARIMA and SARIMA. Show ACF/PACF or residual chart; training fit only.
5. **Selection:** Compare six MAEs separately by unit. Naïve temperature 1.086°C (tie SES); SES rainfall 3.535 mm vs naïve 4.345 mm.
6. **Retrospective test:** Temperature 1.071°C MAE, 1.365°C RMSE; rainfall 3.812 mm MAE, 7.108 mm RMSE. Actual plots and interpretation; do not claim unseen evaluation.
7. **Final archived forecast:** 28 Dec issue, 21 Dec origin, 29 Dec–4 Jan, 28.00°C and 0.32 mm daily point forecasts. Show both labelled charts and uncertainty bands; their retrospective empirical coverage is 80.6% and 79.0%. Explain fixed level forecasts.
8. **Decision, limitations and teamwork:** Use as one outdoor planning input; not official weather guidance. Explain uncertainty and limitations, actual member contributions and PR evidence, sources and AI acknowledgement.

| Target | Selected method | Validation MAE | Validation RMSE | Retrospective MAE | Retrospective RMSE |
| --- | --- | --- | --- | --- | --- |
| Mean temperature (°C) | Naïve | 1.086 | 1.378 | 1.071 | 1.365 |
| Rainfall (mm) | SES | 3.535 | 5.842 | 3.812 | 7.108 |

| Date | Temp (°C) | Approx. 80% band (°C) | Rain (mm) | Approx. 80% band (mm) |
| --- | --- | --- | --- | --- |
| 2026-12-29 | 28.00 | 26.23–29.60 | 0.32 | 0.00–6.34 |
| 2026-12-30 | 28.00 | 26.20–29.50 | 0.32 | 0.00–6.44 |
| 2026-12-31 | 28.00 | 26.20–29.50 | 0.32 | 0.00–6.22 |
| 2027-01-01 | 28.00 | 26.20–29.60 | 0.32 | 0.00–6.08 |
| 2027-01-02 | 28.00 | 26.10–29.70 | 0.32 | 0.00–6.30 |
| 2027-01-03 | 28.00 | 26.10–29.70 | 0.32 | 0.00–6.18 |
| 2027-01-04 | 28.00 | 25.90–29.70 | 0.32 | 0.00–6.18 |

Use [final presentation plan](final_presentation_plan.md) for the suggested visuals and demo. Export actual reviewed slides to `docs/presentation.pdf` and check every chart/unit. Confirm timing/format with lecturer. Individual defence is each member's responsibility.
