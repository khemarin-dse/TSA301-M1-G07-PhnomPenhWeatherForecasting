# A3.3 — Revised evaluation protocol (freeze before test)

Group 07, TSA301. **Draft for actual team review; fill this record before the selection freeze.** Deadline 30 December 2026.

## Data and forecast task
- Original Open-Meteo ERA5 snapshot downloaded 14 December; requested through 12 December, usable through 8 December 2026. Keep the original snapshot unchanged.
- Training: 1 Jan 2015–31 Dec 2023 (3,287 days); validation: 1 Jan 2024–31 Dec 2025 (731 days); retrospective test: 1 Jan–8 Dec 2026 (342 days).
- Daily mean temperature (°C) and daily rainfall (mm), separately. Seven forecast dates, leads 8–14 from last complete observed date. Fixed seven-calendar-day observation-to-issue delay is a historical simulation, not verified historical availability. At every rolling origin, observed values after the origin are unavailable; no horizon actuals are used. The same (origin, date, lead, target, actual) rows are compared.
- Earliest target dates with origin before fitting cutoff are excluded. Validation: 5,047 eligible rows per target, 10,094 total. Test uses the same rule from the end of development. No random split, fabricated observations or test-informed tuning.

## Methods and selection
- Naïve, calendar-year seasonal naïve (Feb 29 maps to Feb 28), and SES as Checkpoint 2; additive seasonal smoothing and restricted conditional-least-squares ARIMA(1,1,0) temperature / ARIMA(1,0,0) rainfall, SARIMA(1,0,0)(0,1,0)[365] both targets.
- Orders fixed in advance; SES and seasonal smoothing grid fit on 2015–2023 only. Coefficients retained during validation and test (no refit); states updated through each origin using available past observations. Rainfall predictions clipped at zero.
- Compare MAE first (round-off ties at 10 decimal places favor simple earlier method in the fixed list), RMSE secondarily for interpretation, residuals and practical suitability. Selected by this rule: **Naïve for temperature** (MAE 1.086487°C, RMSE 1.378482°C; tie with SES); **SES for rainfall** (MAE 3.534648 mm, RMSE 5.842050 mm). Check the actual locally regenerated selection file.
- Training one-step residuals and errors by lead are distinct; descriptive diagnostics and approximate unadjusted Ljung–Box references are not formal proofs. No test scoring of unselected models. No reselection from retrospective test results.
- Fixed-lag evaluation is educational, not an operational weather service; future forecasts require suitable latest available observations for the actual issue date.

## Approval, shared review and freeze
Earlier prototypes and the earlier archived evaluation used 2026. The group reported the lecturer approved this disclosed retrospective arrangement. Do NOT claim it is newly unseen. Record the real approval evidence (not invented): [actual dated approval/reference].
- Review date and members: [actual review]
- Member 1 modelling contribution and review: [PR / commit]
- Member 2 evaluation and selection contribution and review: [PR / commit]
- Agreement: selection above and forecast protocol fixed before this revised retrospective run: [actual confirmation]
- Team leader verifies complete candidate predictions, candidate settings, train/validation files and test-gated notebook 05 on reviewed main. Record freeze SHA in Notebook 05 and separate review after merge; don't change this frozen file afterward.
- Member 3 creates new branch from the frozen main, fills actual approval and SHA in Notebook 05 and runs only then. The gate checks actual Git ancestor, frozen code/settings/selection/data files and original raw data digest. Do not bypass a failed check; resolve discrepancies with the group.
- Protect the frozen selection, protocol and test code from tuning. Report numerical results and limitations in separate review and project README after test. Preserve archived prior evaluations and disclose the retrospective status.

References: TSA301 Final Project Guide v9 pp. 6–7, Week 12 Practical Forecasting, and Final Project Completion Workshop (28 Dec 2026); FPP2 chapters on accuracy, smoothing and ARIMA. ChatGPT drafted the technical package; members review, verify, and record actual contributions.
