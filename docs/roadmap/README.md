# Project Bajra roadmap

This roadmap breaks the build of Project Bajra into short iterations. Each iteration ends with something that works and can be shown, and each is reviewed before the next one begins.

- **Track 1, the course build** (Iterations 0–5, 15 December 2026 to 28 February 2027) is the 8-week, desk-based build described in the Data Science and Machine Learning course proposal: four students, no lake visits, and a Streamlit dashboard.
- **Track 2, the platform** (Iterations 6–12, March to October 2027) grows the same science library into the platform described in the research report, the academic proposal and the master brief. Its dates are only a guide, and Track 2 is planned in detail at the end of Track 1.

**Status:** Iteration 0 has not started, and nothing has been built or validated yet. Every threshold and figure in these files is a target, not a result.

## How to use this folder

- Each iteration has its own file. Tick tasks off as they are done.
- At the end of an iteration, fill in its review log, then re-plan the next iteration in its own file.
- Record decisions in `docs/DECISIONS.md`, not here. These files link to the decisions.
- Change a date only at an iteration review, and note the change in the review log.

## Files

| File | Iteration | Dates |
| --- | --- | --- |
| [iteration-0-setup.md](iteration-0-setup.md) | 0 Setup and decisions | 15 Dec 2026 – 3 Jan 2027 |
| [iteration-1-walking-skeleton.md](iteration-1-walking-skeleton.md) | 1 Walking skeleton | 4–17 Jan 2027 |
| [iteration-2-reference-set.md](iteration-2-reference-set.md) | 2 Reference set and first model | 18–31 Jan 2027 |
| [iteration-3-gate-a.md](iteration-3-gate-a.md) | 3 Gate A | 1–7 Feb 2027 |
| [iteration-4-histories.md](iteration-4-histories.md) | 4 Histories, change and Gate C | 8–21 Feb 2027 |
| [iteration-5-release.md](iteration-5-release.md) | 5 Release v1.0 | 22–28 Feb 2027 |
| [track-2-platform.md](track-2-platform.md) | 6–12 Platform | 1 Mar – 15 Oct 2027 |

## Sources and abbreviations

| Short name | Document |
| --- | --- |
| RR | [Phase 1 research and technical feasibility report](../reports/phase1-research-report.md) |
| PP | [Academic project proposal](../proposals/academic-proposal.md) |
| CP | [Course proposal](../proposals/dsml-course-proposal.docx) for Data Science and Machine Learning (its working copy is a Claude Doc; see the root README) |
| MB | [Master brief](../MASTER_BRIEF.md), the master development instruction |
| SCIENTIFIC_METHODS | [Scientific methods](../SCIENTIFIC_METHODS.md) |
| VALIDATION_PLAN | [Validation plan](../VALIDATION_PLAN.md) |

These files cite other documents by section, not by line number, so they stay correct when those documents change length.

## What "best" means for Project Bajra

The project has four ambitions. Each one gets:

- **groundwork** in Track 1 that costs little;
- a **stretch item** in Track 1, attempted only if Gate A is decided on time;
- a **full version** in Track 2.

| Ambition | Track 1 groundwork | Track 1 stretch | Track 2 |
| --- | --- | --- | --- |
| Scientific credibility | Gates and tests registered before testing (`prereg-v1`); a guard test against leakage of test lakes into training; generated gate reports; the results register | Review of the annotation guideline by a DHM or ICIMOD glaciologist | External review; methods, data and software papers (Iteration 12) |
| Living monitor: lake records that stay current as new scenes arrive, with human review before anything is published, and never an alert | A detection pipeline that skips scenes already processed, so re-running it is safe | A weekly scheduled run that puts new scenes into the review queue | Scheduled ingestion through to publication (Iteration 11) |
| Showcase UI | One visual language: information-class badges, one accent colour, colour-blind-safe palettes | Before/after image swipe; a 3D terrain view for display only | Mapbox 3D Explorer (Iteration 7) |
| Startup readiness | A `SceneSource` interface, so imagery is not tied to Earth Engine; a licence recorded for every source | A STAC scene source that passes the same tests | STAC by default for commercial work; licence audit; legal review of disclaimers (Iterations 11–12) |

## Quality bars

Every iteration must meet these standards. They are what make the results trustworthy.

1. **Registered before tested.** Gate thresholds, test lakes, folds, metrics, the significance level and bootstrap counts are committed in `docs/PREREGISTRATION.md` and tagged `prereg-v1` before anyone sees test data. Test-lake labels are opened once, after the detector is frozen (tag `model-freeze-a`). A guard test fails if a test lake enters training. The first result of each gate stays on record, and anything changed afterwards is reported as post hoc.
2. **Every number traces back.** Each result carries an uncertainty, exactly one information class and a provenance record (code commit and dataset version), and it can be regenerated from a fresh clone. Report tables and figures are generated by code, never typed by hand.
3. **Honest reporting.** Errors are reported by condition (clear, shadow, ice, turbid, cloud edge) and by sensor, not only as averages. Negative results are published. Targets are never presented as results.
4. **One science library.** All science code lives in `packages/glofcore`, which the pipelines, notebooks, dashboard and later the API import. Nothing the product depends on lives only in a notebook.
5. **Checked on every pull request.** CI runs ruff, mypy and pytest, including tests on small "golden" rasters whose correct answers are known. Changes reach `main` only through a reviewed pull request with green CI. A wording test fails on forecast or warning language, and every page states that Project Bajra is not an early-warning system.
6. **Open by default.** That means an open-source code licence, decision records in `docs/adr/`, model cards, a data dictionary, and a dataset DOI at v1.0.

## Calendar

Iterations start on Mondays. Demos, gates and releases fall on Fridays.

```mermaid
gantt
  title Project Bajra roadmap, December 2026 to October 2027
  dateFormat YYYY-MM-DD
  axisFormat %b %Y
  section Track 1 course build
  0 Setup and decisions            :i0, 2026-12-15, 2027-01-03
  1 Walking skeleton               :i1, 2027-01-04, 2027-01-17
  2 Reference set and first model  :i2, 2027-01-18, 2027-01-31
  3 Gate A                         :i3, 2027-02-01, 2027-02-07
  4 Histories change and Gate C    :i4, 2027-02-08, 2027-02-21
  5 Release v1.0                   :i5, 2027-02-22, 2027-02-28
  section Track 2 platform
  6 Platform foundation            :i6, 2027-03-01, 2027-03-21
  7 3D Explorer                    :i7, 2027-03-22, 2027-04-18
  8 Lake Intelligence and Lab      :i8, 2027-04-19, 2027-05-16
  9 Exposure                       :i9, 2027-05-17, 2027-06-13
  10 MVP hardening                 :i10, 2027-06-14, 2027-07-02
  11 Living monitor                :i11, 2027-07-05, 2027-08-01
  12 Validation and publication    :i12, 2027-08-02, 2027-10-15
  section Gates and releases
  Sign-off                         :milestone, m0, 2026-12-30, 0d
  Gate A                           :milestone, ga, 2027-02-05, 0d
  Gate C                           :milestone, gc, 2027-02-19, 0d
  v1.0 and course submission       :milestone, v1, 2027-02-26, 0d
  MVP demo                         :crit, milestone, mvp, 2027-07-02, 0d
  Final demo and paper draft       :milestone, fin, 2027-10-15, 0d
```

The table below gives the same dates for viewers that do not render Mermaid.

| Iteration | Dates | Goal | Ends with |
| --- | --- | --- | --- |
| 0 Setup and decisions | 15 Dec 2026 – 3 Jan 2027 | Decisions, accounts and protocols in place so that coding starts on day 1 | Sign-off, Wed 30 Dec 2026 |
| 1 Walking skeleton | 4–17 Jan 2027 (weeks 1–2) | One real Tsho Rolpa scene goes from Earth Engine to the dashboard with provenance | Demo, Fri 15 Jan |
| 2 Reference set and first model | 18–31 Jan (weeks 3–4) | Reference set labelled; Random Forest compared with the baselines, holding out one lake at a time | Demo, Fri 29 Jan |
| 3 Gate A | 1–7 Feb (week 5) | Decide which detector builds the histories, by the registered rule | **Gate A, Fri 5 Feb** |
| 4 Histories, change and Gate C | 8–21 Feb (weeks 6–7) | Per-scene 1988–2026 histories for both lakes; trends; the susceptibility gate | **Gate C, Fri 19 Feb** |
| 5 Release v1.0 | 22–28 Feb (week 8) | A reproducible, documented release; course submission | **v1.0, Fri 26 Feb** |
| 6–12 Platform | 1 Mar – 15 Oct 2027 | The same core grown into the full platform | **MVP demo, Fri 2 Jul**; **final, Fri 15 Oct** |

Track 1 starts at master-brief milestone M2 (the satellite data pipeline), because the course build does not need the web platform. M0 and M1 move to Track 2. This departs from the master brief's step-by-step milestone order (VALIDATION_PLAN §8) and is decision D-01 in Iteration 0.

## Team roles

Roles follow CP Table 8. The team adds names in Iteration 0.

| Code | Role | Main responsibilities |
| --- | --- | --- |
| DE | Data engineering lead | Earth Engine extraction, preprocessing, data quality checks |
| AN | Annotation and analysis lead | Annotation guideline and schedule, exploratory analysis, change analysis |
| ML | Machine learning lead | Lake detection models, tuning, evaluation |
| SI | Susceptibility and integration lead | Susceptibility models and SHAP, results store, dashboard |

Everyone annotates (two members draw each outline) and shares the literature review, the report and the presentation.

## How each iteration runs

1. **First day:** read the iteration file together, settle its "Settle first" items in `docs/DECISIONS.md`, and put a name on every task.
2. **During the iteration:** make small pull requests, each reviewed by another member, and raise blockers the same day.
3. **Friday demo:** show what works from a fresh checkout, not from slides.
4. **Review:** fill in the review log: what shipped, what slipped and why, changes to the results register, decisions taken, and changes to the next iteration.
5. **Re-plan** the next iteration in its own file.

### Definition of done

A task is done when all of these hold:

- Its code is in `glofcore` or calls `glofcore`, with type hints and tests, including golden data for any numerical result.
- Docstrings cite the spec section the code implements.
- Every output carries an information class and provenance, and no value is invented or hard-coded.
- The pull request has been reviewed and CI is green.
- The data dictionary, an ADR or a model card has been updated where relevant.

## Where each commitment is met

| Commitment | Source | Iteration |
| --- | --- | --- |
| SO1: about 150 annotated lake-dates (minimum 100) across at least 12 lakes, with inter-annotator IoU reported | CP §4.2 | 1–2 |
| SO2: threshold baselines, Random Forest and XGBoost compared by leave-one-lake-out validation | CP §4.2 | 2–3 |
| SO3: per-scene histories, 1988–2026, for Tsho Rolpa and Imja Tsho, with uncertainty, confidence and condition flags | CP §4.2 | 4 |
| SO4: trends, change points, recall of documented drainages and false-flag rate | CP §4.2 | 4 |
| SO5: susceptibility models compared by PR-AUC under spatially blocked validation, with SHAP | CP §4.2 | 2–4 |
| Task A target: median IoU ≥ 0.85 and median area error ≤ 5% for lakes over 0.1 km² on clear post-monsoon scenes | CP Table 6 | 3 (Gate A) |
| Task B targets: every documented drainage flagged in the first clear scene after it; fewer than one false flag per ten lake-years | CP Table 6 | 4 |
| Task C rule: the best model beats logistic regression and the prevalence baseline with non-overlapping 95% intervals | CP Table 6 | 4 (Gate C) |
| Streamlit dashboard | CP §5 | 1–5 |
| M0 Project foundation | MB §9; VALIDATION_PLAN §9 | 6 |
| M1 Geospatial foundation | MB §9; VALIDATION_PLAN §9 | 7 |
| M2 Satellite data pipeline | MB §9; VALIDATION_PLAN §9 | 1 |
| M3 Reference dataset and ML | MB §9; VALIDATION_PLAN §9 | 2–3 |
| M4 Historical lake intelligence | MB §9; VALIDATION_PLAN §9 | 4 (analysis); 8 (platform views) |
| M5 Exposure platform | MB §9; VALIDATION_PLAN §9 | 9 |
| M6 Experimental susceptibility | MB §9; VALIDATION_PLAN §9 | 2–4 |
| M7 Integration and final validation | MB §9; VALIDATION_PLAN §9 | 10, 12 |

## Main risks in Track 1

| Risk | Likelihood | Mitigation |
| --- | --- | --- |
| Earth Engine access is slow to arrive | Medium | Register in Iteration 0; cache every chip with a checksum; keep the `SceneSource` interface so that a STAC source can stand in |
| Annotation takes longer than planned | High | Start on 11 January; floor of 100 lake-dates; hard cases first; post a daily count |
| The detector misses Gate A | Low to medium | Pre-agreed 3-day contingency; restrict histories to clear scenes if needed; report the shortfall as a finding |
| ICIMOD's 2020 lake outlines cannot be downloaded | Medium | Use GLO outlines matched by ICIMOD lake ID (CP §8) |
| Stretch work crowds out core work | Medium | Start stretch items only if Gate A is decided on time; move everything else to Track 2 |
| Iteration 0 falls over the holidays | High | Keep tasks small, so members can do them on their own time; hold one sign-off meeting, on 30 December |
| A member is unavailable for a week | Medium | Every task has a second member who reviews it and can take it over; decisions and data live in the repository, not in chat |
