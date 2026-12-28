# A3.3 — Evaluation review (28 December 2026)

## Scope and freeze
Seven future daily target dates. The protocol simulates a fixed seven-calendar-day gap from the last usable observation to issuance, so the eligible leads are 8–14 from the observation origin (not 1–7). Actual historical release times were not reconstructed. Earlier prototypes and archived evaluations inspected 2026. The 2026 exercise is a disclosed retrospective test, not a newly unseen holdout. No model selection or parameter tuning uses the revised test outputs.
Model-selection freeze SHA recorded in actual Notebook 05/06 outputs: `46a3ca8b91d8125b559d5e798b92928c866a1440`. The saved notebook prints verification of frozen model, code, protocol and snapshot. The final uploaded archive retains the same frozen files and original normalized raw hash as the earlier merged ZIP. The ZIP lacks Git history, so the leader should retain/confirm the true reviewed pre-test commit and actual review evidence. Do not edit the frozen `docs/evaluation_protocol.md` now.

## Results

| Target | Selected method | Validation MAE | Validation RMSE | Retrospective MAE | Retrospective RMSE |
| --- | --- | --- | --- | --- | --- |
| Mean temperature (°C) | Naïve | 1.086 | 1.378 | 1.071 | 1.365 |
| Rainfall (mm) | SES | 3.535 | 5.842 | 3.812 | 7.108 |

Each target had 5,047 eligible validation forecast rows and 2,324 retrospective forecast rows. Unselected candidates were not scored on retrospective data. Temperature test MAE/RMSE are slightly lower than validation, while rainfall MAE rises by about 7.8% and RMSE by about 21.7%. Larger rainfall errors remain important: the higher RMSE is consistent with difficulty predicting large deviations. Model choices remain unchanged because selection used validation MAE, not test performance.

Temperature error by lead fluctuates rather than strictly increasing in the retrospective period. Rainfall errors remain substantially variable; the level-based forecast does not anticipate every storm. The approximate interval retrospective coverage is 80.6% for temperature and 79.0% for rainfall. See [comparison](../results/model_comparison.csv), [lead metrics](../results/test_selected_lead_metrics.csv) and [figures](../results/figures/).

## Evidence and checks
- Actual uploaded notebooks 01–06 have executed cells with no saved errors. A separate audit independently reproduced test values/metrics, all 14 final forecasts and error bands from the raw observations and frozen implementation.
- PR #4 (feature/statistical-models), PR #5 (feature/model-validation) and PR #6 (feature/retrospective-evaluation) appeared in the group-provided Git log: merges 51b84e0, 46a3ca8 and f033659 respectively. Actual contributors and review dates must be recorded by members.
- The group reported that the lecturer approved the disclosed retrospective 2026 test. The uploaded Notebook 05 still contains an approval placeholder, and the actual dated approval/reference and pre-test group-review details have not been supplied in the repository. Record the truthful evidence before submission. The successful technical freeze check does not certify approval.
- [ ] Record real approval communication/date/reference and replace the placeholder in Notebook 05 (no test logic change).
- [ ] Record actual selection review/confirmation and member evidence in team_contributions.md.
- [ ] Leader reviews final PR, verifies lecturer access, records dated submission commit/tag and submits through announced channel by 30 December.

The final report and presentation should use the actual retrospective numbers and explicitly disclose prior exposure, not describe 2026 as unseen. ChatGPT assisted drafting and verification; group members should explain their own work.
