# Final presentation — content plan with actual results
Group 07 | A4.1/A4.2, 4 January 2027
Suggested 8 slides, adjust to lecturer's announced duration. Use actual verified results from the 28 December final run; this is preparation, not the submitted PDF. Export completed slides to docs/presentation.pdf.

| Slide | Main point and evidence | Suggested speaker (confirm with team) |
|---|---|---|
| 1. Forecasting daily weather in Phnom Penh | Problem: estimate seven daily future temperatures (°C) and rainfall totals (mm) to support routine outdoor planning. Group and course. | Prior data contributor |
| 2. Data and problem suitability | Open-Meteo ERA5 2015–2026, 4,360 complete days, 4 trailing empty dates dropped. Show monthly training temperature and rainfall plots from Notebook 01. Explain grid and missing values. | Prior data contributor |
| 3. Chronological evaluation | Diagram: train 2015–2023 → validate 2024–2025 → approved retrospective 2026. Mark seven-day observation-to-issue delay and leads 8–14. Disclose earlier 2026 exposure; fixed origin uses only available history. | Baseline/data preparation contributor |
| 4. Baselines and models | Naïve: last value; seasonal naïve: same calendar date previous year; SES: smoothed level; seasonal smoothing, ARIMA and SARIMA: additional candidates. Show one ACF/PACF or training diagnostic figure from 04; explain why comparing is necessary. | CP3 modelling contributor |
| 5. Validation comparison | Two separate MAE comparisons with units (temperature and rainfall), actual values from cp3_validation_model_comparison.csv. Naïve temperature 1.086°C (tie SES), SES rainfall 3.535mm versus naïve 4.345mm. Explain selection rule and freeze; verify actual results. | CP3 validation contributor |
| 6. Retrospective testing | Use actual validation and retrospective MAE/RMSE table for selected models, actual test plot/lead error plot from Notebook 05. Explain interpretation and limitations; no claim of newly unseen data. Naïve temperature: test MAE 1.071°C / RMSE 1.365°C. SES rainfall: test MAE 3.812 mm / RMSE 7.108 mm. | CP3 retrospective evaluation contributor |
| 7. Final seven future dates | Real issue date and observation cutoff; show final temperature and rainfall plots, table of 7 dates with point values/units and approximate interval bands. State measured retrospective coverage, its limitations, and practical decision. Issue 28 Dec; origin 21 Dec; 29 Dec–4 Jan. Point estimates 28.00°C and 0.32 mm; retrospective coverage 80.6% temperature and 79.0% rainfall. | Final forecast contributor |
| 8. Conclusion and contribution evidence | Simpler models won selection; rainfall is uncertain; use official weather for safety-critical decisions. Show repository run order, actual team member contributions / PRs, AI and source acknowledgement. | All members contribute |

Use legible chart labels; avoid crowded screenshots of code and unrounded metrics. The actual figures and all numerical claims should agree with the merged repository. Show the relevant notebook during demonstration. Prepare a backup saved copy of the actual results for the presentation.

Demo: show Notebook 01's quality check; then model selection file and a Notebook 05 actual test table; finish with Notebook 06's genuine forecast, CSV and chart. Do not rerun a current-issue forecast during the presentation unless new suitable data and a new issue date are deliberately recorded. Show archived genuine outputs if demonstrating the earlier forecast.


See presentation_outline.md for the complete actual seven-day table and selected-model comparison. Record truthful approval and contribution evidence before final PDF.
