# Independent project checkpoints
## Registration — Due 17 Dec (ungraded)
- [ ] Preferred and alternative topics, sources and categories registered; no duplicate
- [ ] Category limit checked (maximum two groups); substantially identical dataset/target/objective combinations excluded
- [ ] Status recorded; first suitable proposal gets priority; target approval 18 Dec
- [ ] Preliminary data checks and setup may continue while pending; do not finalize topic or model until approved; flag pending status in A3.1

## A3.1 — Due 21 Dec (5%)
Work in `notebooks/project/01_data_exploration.ipynb`.
- [ ] Real-world decision, target, units, frequency and forecast horizon
- [ ] Data source, access/licence, date range, observation count, missing values, duplicate timestamps and gaps
- [ ] Reserve final test dates before target-pattern exploration for model selection; use training data for modelling EDA
- [ ] Initial time plot with labelled axes/units and interpretation; suitable dataset justification
- [ ] GitHub README, proposal, team roles, contribution log and data documentation

## A3.2 — Due 25 Dec (5%)
Complete project notebooks 02–04.

### Technical evidence verified on the original dataset
- [x] Chronological split with dates and no random shuffling: training 2015–2023, validation 2024–2025, planned retrospective test 1 Jan–8 Dec 2026 (Notebook 02).
- [x] Naïve and seasonal naïve baselines for lead days 8–14 (seven forecast dates after a fixed observation delay) (Notebook 03).
- [x] Additional previously learned model: SES with justified training-only alpha selection (Notebook 04).
- [x] Comparable preliminary validation predictions, MAE/RMSE, labelled actual-versus-forecast plots and interpretation (Notebooks 03–04 and results folder).
- [x] All 31 code cells rerun in a clean folder on 21 December; seven CSV tables matched archived lead-8–14 validation outputs. Fixed-origin example verifies the seven matched forecast dates.
- [x] No new test predictions or test scores generated in Notebooks 02–04. Previous exploratory and archived retrospective evaluations are disclosed; do not claim 2026 is untouched.

### Group confirmation before submission
- [x] Lecturer approval of disclosed retrospective 2026 testing reported by group member. Record the actual approval evidence if available; avoid test-based tuning.
- [ ] Run 02–04 locally in sequence; review results, interpretations and dependency information.
- [ ] Preserve/update README and earlier checkpoint records; verify actual member tasks, shared review and contribution links in the team log.
- [ ] Confirm that the lecturer has access and that all members can explain their assigned work.
- [ ] Merge reviewed changes into the shared repository; record the dated checkpoint commit or tag and submit the repository link via the lecturer's announced channel.

**Status:** technical draft verified; team confirmation and submission pending. No advanced models required.

## A3.3 — Due 30 Dec (5%)
Extend suitable taught statistical models in Notebook 04 as needed and complete project Notebook 05 for the revised evaluation. Consider stationarity/differencing, ACF/PACF and residual diagnostics from Week 12.
- [ ] Forecast origins, horizon, timestamp alignment and observation availability documented consistently for all models
- [ ] Preprocessing and model selection use training/validation only; no test-based tuning
- [ ] Freeze revised model selection and evaluation protocol before any agreed retrospective re-evaluation; report the previous evaluation and avoid test-driven tuning
- [ ] MAE and RMSE, comparison table, plots, residual/error checks as appropriate, limitations and decision-use interpretation
- [ ] Update team contributions and record checkpoint commit/tag

## A4.1 / A4.2 — Due 4 Jan 2027 (20% + 10%)
Complete project notebook 06 and verify the entire project workflow.
- [ ] Complete README, data provenance/retrieval, notebooks, dependency versions and run order
- [ ] `results/model_comparison.csv`, `results/forecasts.csv` and labelled plots in `results/figures/`
- [ ] Forecast dates, units, intended decision, uncertainty and limitations explained
- [ ] `docs/presentation.pdf` and contribution evidence; every member prepared for individual defence
- [ ] AI assistance, external code and data acknowledged; optional deployment is ungraded
- [ ] Repository accessible; checkpoint commit/tag recorded; each member ready to demonstrate work

For **each** checkpoint, submit the repository link with a dated commit or tag via the lecturer-announced channel. The registration is ungraded. See `assessment_rubrics.md` for the existing criteria and five performance levels.
