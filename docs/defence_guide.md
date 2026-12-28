# Individual defence preparation
Understand the project; do not memorize only the answers. Each member should show their own real contribution and be able to explain the overall workflow.

| Question | Short answer to adapt in your own words |
|---|---|
| What are we forecasting? | Seven future daily mean temperatures in °C and rainfall totals in mm for Phnom Penh. |
| Why seven dates but leads 8–14? | The reanalysis may be delayed. We simulate a seven-day difference between last observation and issue date; tomorrow is then lead 8. The same protocol is used in comparison and final issuance. |
| Why historical ERA5? | It provides consecutive daily gridded weather history over many annual cycles. It is not an exact local station measurement. |
| Why chronological split? | We train on the past and evaluate future dates. Random splitting can leak later weather into earlier predictions. |
| What is the retrospective limitation? | Earlier prototypes inspected 2026. Lecturer approved the disclosed retrospective evaluation, so it is not a newly unseen holdout. |
| Why use baselines? | A simple reference shows whether complex methods improve prediction. |
| What is naïve? | The last observed value is the point forecast at every future lead. |
| What is SES? | Simple exponential smoothing updates a level by weighting the latest actual and previous level. The multi-step level forecast is constant. |
| What are ARIMA and SARIMA? | ARIMA models autoregressive, differencing and moving-average behaviour; SARIMA adds seasonal structure. We implemented restricted forms with predeclared orders rather than arbitrary order search. |
| Why choose different methods per target? | Temperature and rainfall behave differently; each is selected by its own validation MAE on the same eligible forecasts. |
| What won? | Development validation selected naïve temperature (1.086°C MAE, tied SES) and SES rainfall (3.535 mm MAE). Verify actual merged metrics and defend the simplicity rule. |
| MAE vs RMSE? | MAE averages absolute errors in original units; RMSE gives larger errors more weight. Lower is better within the same target and protocol. |
| How did you prevent leakage? | Training fits only, forecasts use data through their own origin, no future actuals as predictors, freeze before formal test, no test-based tuning. |
| Why are some forecast values identical? | The chosen level-based methods produce a fixed-origin level prediction; this is not a coding error. Error bands can vary by lead. |
| What are the error bands? | Add the validation 10th and 90th error percentiles for each lead to the forecast. This is an approximate 80% empirical band, not guaranteed future coverage. |
| What did the test show? | Read and explain the actual results from Notebook 05. Do not guess numbers. |
| How useful is the forecast? | A limited planning aid; not a substitute for official forecasts or warnings. |
| What did you do? | Show your actual code/document and PR or commit, explain a key line and why you used it, identify one peer's contribution and review feedback. |

Practice before defence: run the notebook setup and data checks, explain why changing a date split is not a random split, read one MAE calculation, describe one model using a simple numerical example, and explain a real chart. Do not change the frozen evaluation just to demonstrate a variation; use a separate practice copy.
