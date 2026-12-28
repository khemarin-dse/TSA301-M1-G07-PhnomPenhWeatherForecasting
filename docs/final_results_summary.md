# Final numerical results — Group 07

Issued 2026-12-28 (UTC+7), last used observation 2026-12-21; updated CSV downloaded 2026-12-28.

Forecast dates 2026-12-29 to 2027-01-04. Freeze commit: 46a3ca8b91d8125b559d5e798b92928c866a1440.

## Validation and approved retrospective test

| target | unit | model | validation_MAE | validation_RMSE | test_MAE | test_RMSE |
| --- | --- | --- | --- | --- | --- | --- |
| rainfall | mm | SES | 3.535 | 5.842 | 3.812 | 7.108 |
| temperature_mean | °C | Naive | 1.086 | 1.378 | 1.071 | 1.365 |

Test range 2026-01-01 to 2026-12-08 was previously examined, not newly unseen.

## Seven future dates

| date | target | unit | model | forecast | lower_80 | upper_80 |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-29 | rainfall | mm | SES | 0.32 | 0.0 | 6.34 |
| 2026-12-30 | rainfall | mm | SES | 0.32 | 0.0 | 6.44 |
| 2026-12-31 | rainfall | mm | SES | 0.32 | 0.0 | 6.22 |
| 2027-01-01 | rainfall | mm | SES | 0.32 | 0.0 | 6.08 |
| 2027-01-02 | rainfall | mm | SES | 0.32 | 0.0 | 6.3 |
| 2027-01-03 | rainfall | mm | SES | 0.32 | 0.0 | 6.18 |
| 2027-01-04 | rainfall | mm | SES | 0.32 | 0.0 | 6.18 |
| 2026-12-29 | temperature_mean | °C | Naive | 28.0 | 26.23 | 29.6 |
| 2026-12-30 | temperature_mean | °C | Naive | 28.0 | 26.2 | 29.5 |
| 2026-12-31 | temperature_mean | °C | Naive | 28.0 | 26.2 | 29.5 |
| 2027-01-01 | temperature_mean | °C | Naive | 28.0 | 26.2 | 29.6 |
| 2027-01-02 | temperature_mean | °C | Naive | 28.0 | 26.1 | 29.7 |
| 2027-01-03 | temperature_mean | °C | Naive | 28.0 | 26.1 | 29.7 |
| 2027-01-04 | temperature_mean | °C | Naive | 28.0 | 25.9 | 29.7 |

Approximate 80% empirical validation-error bands, not guaranteed.

## Retrospective coverage of the predeclared bands

| target | nominal_coverage | retrospective_coverage | forecast_rows |
| --- | --- | --- | --- |
| rainfall | 0.8 | 0.79 | 2324 |
| temperature_mean | 0.8 | 0.806 | 2324 |

## Decision support and limitations

The selected level-based methods cannot anticipate individual storms or changing atmospheric conditions. Use the forecasts as one planning input and consult official warnings. The assumed observation delay is simulated; the original snapshot is preserved. The empirical intervals are derived from overlapping validation forecasts and may not transfer to future weather.

Add your actual interpretation of errors and decisions, real contribution evidence, and citations to the README and final presentation.
