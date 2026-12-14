# Project Bajra Decisions

This log settles the points on which the project documents disagree or say nothing. SCIENTIFIC_METHODS.md and VALIDATION_PLAN.md mark these points "⚠ Discrepancy (to be resolved in DECISIONS.md)" or "Not specified in the project documents". The roadmap's Iteration 0 collects the ones Track 1 needs as D-01 to D-18 ([iteration-0-setup.md](roadmap/iteration-0-setup.md)). Three more, D-19 to D-21, came up while drafting the preregistration and the annotation guideline.

**Status:** Draft for the Iteration 0 sign-off meeting on Wednesday 30 December 2026. Every entry is *Proposed*. None is agreed until the team has signed it in the summary table. Drafted Monday 14 December 2026.

**Sources:**

- RR = [Phase 1 research report](reports/phase1-research-report.md).
- PP = [academic proposal](proposals/academic-proposal.md).
- CP = [DSML course proposal](proposals/dsml-course-proposal.docx), with section and table numbers as in the submitted document.
- SM = [SCIENTIFIC_METHODS.md](SCIENTIFIC_METHODS.md); VP = [VALIDATION_PLAN.md](VALIDATION_PLAN.md). "SM n" and "VP n" are items in their appendix lists of discrepancies.
- MB = [master brief](MASTER_BRIEF.md), the master development instruction.

## How this log works

- Each decision has an ID that is never reused.
- A decision's status is Proposed, Agreed, Deferred, or Superseded by D-nn. To change a decision, add a new entry that supersedes it. The old entry stays.
- A decision is agreed when the four members (DE, AN, ML, SI) have signed it. D-01 also needs the supervisor.
- After `prereg-v1`, a decision that changes a registered analysis also needs an amendment to [PREREGISTRATION.md](PREREGISTRATION.md) (§2.5 there).
- "CP position" means what the submitted course proposal says. Adopting it keeps Track 1 consistent with what was submitted.

## Summary and sign-off

| ID | Decision | Proposed choice | Needs | Status | Agreed on |
| --- | --- | --- | --- | --- | --- |
| D-01 | Scope and milestone order | Track 1 follows CP and starts at MB milestone M2. M0, M1, M5 and M7 move to Track 2 | Team and supervisor | Proposed | |
| D-02 | Pilot lake without fieldwork | Keep Tsho Rolpa as pilot and Imja Tsho as benchmark (CP), and report both lakes with equal weight | Team | Proposed | |
| D-03 | RQ1 lake set | Tsho Rolpa and Imja Tsho. Lower Barun moves to Track 2 and is not used for training | Team | Proposed | |
| D-04 | Gate A area-error statistic | Median absolute area error, with the median signed error reported beside it | Team | Proposed | |
| D-05 | Test lakes and leave-one-lake-out | Develop on training lakes only, freeze, then score the test lakes once. Gate A uses the pooled held-out results | Team | Proposed | |
| D-06 | XGBoost in lake detection | Include it as a comparison model (CP) | Team | Proposed | |
| D-07 | NDSI as a feature | Keep one column if NDSI and MNDWI use the same bands | Team | Proposed | |
| D-08 | Classifier term of the area uncertainty | Area change between probability thresholds 0.4 and 0.6, added to the half-pixel term (CP) | Team | Proposed | |
| D-09 | Drainage events and positive controls | Langmale 2017 and Ngole 2024. Purepu only if confirmed and observable. Lowerings as a sensitivity test | Team | Proposed | |
| D-10 | Event lakes as training lakes | No | Team | Proposed | |
| D-11 | Susceptibility label | The 47 ranked lakes among all 3,624 (CP) | Team | Proposed | |
| D-12 | Susceptibility models and Gate C | Logistic regression, Random Forest, XGBoost and the prevalence baseline, with the CP Table 6 rule | Team | Proposed | |
| D-13 | Susceptibility folds | Five folds blocked by river sub-basin (CP) | Team | Proposed | |
| D-14 | Where susceptibility results appear | The Research Lab page only, whatever Gate C decides | Team | Proposed | |
| D-15 | Significance level, multiple tests, replicates | α = 0.05, two-sided. Holm correction across four tests. 1,000 resamples | Team | Proposed | |
| D-16 | How an observation's condition is assigned | Annotators' flags for reference lake-dates. QA fractions for every other scene | Team | Proposed | |
| D-17 | Comparison with GLO | Each GLO annual outline against that year's reference observation. IoU and area difference, no pass mark | Team | Proposed | |
| D-18 | Licences | An OSI-approved code licence and CC BY 4.0 for outlines, once the college policy is checked | Team | Proposed | |
| D-19 | Threshold baselines and the Otsu index | Fixed NDWI and MNDWI thresholds, plus per-scene Otsu on MNDWI (CP) | Team | Proposed | |
| D-20 | Post-monsoon window | 15 September to 15 November inclusive | Team | Proposed | |
| D-21 | What a lake outline includes | The whole lake surface, ice included. Rules in the annotation guideline, §3 | Team | Proposed | |

| Role | Name | Date signed |
| --- | --- | --- |
| DE: data engineering lead | | |
| AN: annotation and analysis lead | | |
| ML: machine learning lead | | |
| SI: susceptibility and integration lead | | |
| Supervisor (D-01) | | |

## Entries

### D-01 Scope and milestone order

**Question.** Does Track 1 follow the master brief's milestone order or the course proposal's scope?

**What the documents say.**

- RR, PP and MB plan a platform built over about ten months (RR §16; PP §7).
- MB works through milestones M0–M7 "sequentially", and stops after M0 until approval is given (MB §9, L408; MB §12, L605-614; both cited in VP §8).
- CP plans an eight-week, desk-based build by four students with a Streamlit dashboard. It excludes a production web platform, fieldwork, surveys and exposure analysis (CP §5, Table 2).

**Proposed.** Track 1 follows CP. It starts at M2 (the satellite data pipeline) and covers M3, M4 and M6 in eight weeks. M0 and M1 (the web platform), M5 (exposure) and M7 (integration) move to Track 2, from March 2027.

**Why.**

- Eight weeks cannot hold M0–M7.
- RR puts the science first: "Modules A and B ... should come first" (RR §9, L334).
- MB's condition for M6, "only after the core data pipeline is working" (MB §9, L503-505), still holds: susceptibility work starts in Iteration 2, after the walking skeleton runs.
- MB's rule of stopping for review is kept: the Iteration 0 sign-off is the review before any code is written.

**Needs** the supervisor, because confirming the scope is the supervisor's phase 1 exit criterion (PP Table 7.1; VP §8).

### D-02 Pilot lake without fieldwork

**Question.** Which lake is the pilot, now that the team will not visit the lakes?

**What the documents say.**

- RR's weighted scoring puts Tsho Rolpa ahead, 4.25 to 4.15, partly because it rewards access for fieldwork. Its sensitivity test reads: "move 10 points of weight from exposure and undergraduate suitability to lake measurements and simulations, and Imja leads 4.35 to 4.15" (RR §5.2, L226).
- "If fieldwork proves impossible, Imja should become the pilot." (RR §5, L188). PP says the same and asks the supervisor to confirm (PP §3.2, L448; PP Appendix A item 5, L1297).
- CP keeps Tsho Rolpa as pilot and Imja Tsho as benchmark, with no lake visits (CP §1, §5 and Table 2).

**Proposed.** Keep CP's labels for Track 1. The course report states that, by RR's own sensitivity test, Imja Tsho would lead without fieldwork, and reports the two lakes side by side with equal weight. Reopen the question for Track 2 if there is still no fieldwork then.

**Why.** In Track 1 both lakes are test lakes and get the same processing (D-05). The label changes how the work is framed, not what is done. CP has been submitted with Tsho Rolpa in its title.

### D-03 RQ1 lake set

**What the documents say.**

- RR and MB include Lower Barun in RQ1 (RR §11, L439; MB §1, L30).
- PP limits RQ1 to Tsho Rolpa and Imja Tsho, and asks the supervisor to confirm that Lower Barun is outside the assessed scope (PP §1.3, L203; PP Appendix A item 16, L1308).
- CP covers Tsho Rolpa and Imja Tsho (CP §4.1, SO3).
- Details: SM §2.1.

**Proposed.** RQ1 covers Tsho Rolpa and Imja Tsho, and Lower Barun moves to Track 2. Lower Barun is also kept out of the Track 1 training lakes, so that the detector has still never seen it when Track 2 studies it.

### D-04 Gate A area-error statistic

**What the documents say.**

- PP: "a median absolute area error of no more than 5%" (PP §3.5.1, L562; PP Table 3.6, L636).
- RR says "median area error within 5%" (RR §9, L351) and MB says "median area error ≤ 5%" (MB §5, L199). Neither says whether the error is signed or absolute.
- CP defines area error as |A_P − A_R| / A_R × 100% (CP §9.5).

**Proposed.** The median absolute area error. Report the median signed error beside it, because a detector that misses lake ice would show up as a negative bias.

### D-05 Test lakes and leave-one-lake-out

**What the documents say.**

- Test lakes are "fixed before model development and never used for tuning" (PP §3.8, L628).
- The detector is validated leave-one-lake-out (RR §9, L350; PP §3.5.1, L562; MB §5, L190).
- How the fixed test lakes fit with leave-one-lake-out is not specified (VP §3.1).
- CP: "leave-one-lake-out cross-validation, with hyperparameters tuned in inner folds grouped by lake; Tsho Rolpa and Imja Tsho labels are used only for testing" (CP §9.4).

**Proposed.**

1. Choose and tune every candidate on the training lakes only. Use leave-one-lake-out over the training lakes, with inner folds grouped by lake.
2. Freeze the candidates and tag `model-freeze-a`.
3. Score each test lake once with the frozen models.
4. Decide Gate A on the pooled held-out results of all lakes, and also report the two test lakes on their own.

Details: PREREGISTRATION §4.

### D-06 XGBoost in lake detection

**What the documents say.**

- RR, PP and MB compare threshold baselines with a Random Forest, and keep a U-Net for a later phase (MB §5, L179-190; RR §9, L351; PP §3.5.1, L558).
- CP adds XGBoost as a comparison model for lake detection (CP SO2; Table 5).

**Proposed.** Include XGBoost, with the same validation as the other candidates. H1a still compares the Random Forest with Otsu, as RR and PP word it. Gate A applies to whichever candidate the registered selection rule picks (PREREGISTRATION §4.4).

**Why.**

- XGBoost runs on a laptop CPU, which keeps to MB's preference for classical machine learning without a GPU (MB §4, L141-142).
- It tests whether a more complex model pays off (CP Table 5).

### D-07 NDSI as a feature

**What the documents say.**

- RR includes NDSI among the Random Forest features (RR §9, L348).
- PP leaves it out, because MNDWI "is the same band ratio as the Normalised Difference Snow Index" (PP §2.3, L282; PP §3.4, L540).
- CP §8.2 lists NDSI among the features.

**Proposed.**

- Compute NDSI as a separate column only if the band choice (an Iteration 1 decision) gives it different bands from MNDWI.
- If the bands are the same, keep one column and record in the model card that it is both MNDWI and NDSI. Note this as a departure from CP §8.2 in the course report.

**Why.** Two identical columns add nothing to the classifier, and they split feature importances and SHAP values between them.

### D-08 Classifier term of the area uncertainty

**What the documents say.**

- RR: "a half-pixel buffer along the outline plus classifier disagreement", without defining the second term (RR §9, L349).
- PP: the change in area when the probability threshold moves from 0.4 to 0.6, added to a boundary term (PP §3.5.1, L560).
- CP §9.3 follows PP.

**Proposed.**

- Area uncertainty is the half-pixel boundary term plus the area change between probability thresholds 0.4 and 0.6.
- Threshold baselines have no class probabilities, so their uncertainty is the boundary term alone, and they are labelled that way.

### D-09 Drainage events and positive controls

**What the documents say.**

- RR and PP use Langmale 2017, Ngole 2024, and Purepu 2023 and 2025 for H2 (RR §11, L440; PP §3.5.2, L570).
- RR also uses the 2000 Tsho Rolpa and 2016 Imja lowerings as positive controls (RR §9, L357). PP treats them as "a harder test", reported "as a measure of sensitivity, not as part of H2" (PP §3.5.2, L570).
- The Purepu dates rest on sources tagged [P] (VP §4.3).
- CP tests change detection on Langmale 2017 and the Ngole lakes 2024 (CP §9.4).

**What the HMA GLOF database records** (v1.3.0, checked 14 December 2026; details in [data/README.md](../data/README.md)).

- Langmale: 20 April 2017, as above.
- Thame, 16 August 2024: recorded as "Tomutse Lake" (GL086573E27827N; 4,800 m; 45,000 m²), not as the Ngole lakes RR describes (the upper lake reached 0.11 km² at 4,890 m; RR Appendix A3, L1069). The [draft lake list](../research/lakes/README.md) carries three GLO candidates for the two Ngole lakes, and AN settles which lake or lakes the event covers before the sign-off.
- Purepu: the 8 July 2025 drainage is recorded, the July 2023 drainage is not.

**Proposed.**

- The H2 events are Langmale (20 April 2017) and the Ngole lakes (16 August 2024).
- Add a Purepu event only if both of these hold:
  - its date is confirmed in a primary source;
  - the scene inventory has usable scenes before and after it.

  Decide this from scene metadata alone, before any area is computed for that lake.
- Report the two lowerings as a sensitivity test, not as part of H2.

### D-10 Event lakes as training lakes

**What the documents say.** Not specified.

**Proposed.** No. Event lakes are neither training lakes nor test lakes for the detector.

**Why.** If images of an event lake trained the detector, H2 would partly test the detector on data it had already seen.

### D-11 Susceptibility label

**What the documents say.**

- RR: learn ICIMOD's ranks. 47 of 3,624 lakes are ranked potentially dangerous, about 1.3% (RR §9, L362-363).
- PP: ranked or not ranked, with negatives limited to lakes that entered ICIMOD's screening, which gives about 2% positives (PP §3.5.3, L576).
- The choice changes the prevalence baseline (SM §7.2).
- CP: 47 positives among 3,624 lakes, and a prevalence baseline with PR-AUC of about 0.013 (CP §8.2; Table 6).

**Proposed.** Follow CP: positives are the 47 ranked lakes, and negatives are all other lakes in the inventory. If the inventory data show which lakes entered the screening, run PP's version as a sensitivity analysis outside Gate C.

### D-12 Susceptibility models and Gate C

**What the documents say.**

- RR and PP list a prevalence baseline, a rule baseline, logistic regression, a shallow decision tree, Random Forest and XGBoost, but word Gate C differently (RR §9, L365 and L370; PP §3.5.3, L580 and L586).
- MB leaves out the two baselines (MB §5, L217-221).
- CP uses logistic regression, Random Forest and XGBoost, plus the prevalence baseline. Its rule: "Best model beats logistic regression and the prevalence baseline (PR-AUC about 0.013) with non-overlapping 95% intervals" (CP Table 5; Table 6).

**Proposed.**

- Use CP's models and rule, applied as set out in PREREGISTRATION §8.
- Record that RR and PP also require beating a rule baseline, which Track 1 does not build. A Track 1 pass is therefore not a pass of the RR and PP gate.
- With D-14, no score leaves the Research Lab in Track 1.

### D-13 Susceptibility folds

**What the documents say.**

- RR and MB: leave out one basin at a time (RR §11, L441; MB §5, L225).
- PP: sub-basins or spatial blocks, because 42 of the 47 ranked lakes are in the Koshi basin (PP §3.5.3, L582).
- CP: five folds blocked by river sub-basin, class weights, and 1,000 bootstrap resamples (CP §9.4).

**Proposed.** Follow CP. Before any susceptibility model is fitted, a committed file fixes the source of the sub-basins and the fold of every lake (PREREGISTRATION §8.3).

### D-14 Where susceptibility results appear

**What the documents say.**

- RR: the Risk page (RR §9, L370).
- PP: the Assessments view (PP §4.1, L676).
- MB: a separate experimental research module (MB §7, L359-365).
- CP: "no lake will be publicly labelled dangerous on the basis of this project alone" (CP §13).

**Proposed.** In Track 1, susceptibility results appear only on the Research Lab page, whatever Gate C decides, with the Gate C outcome shown beside them. No page is called "Risk" ([DATA_POLICY.md](DATA_POLICY.md) §8). The Track 2 page name is deferred.

### D-15 Significance level, multiple tests and replicates

**What the documents say.** Not specified (VP §1). CP uses 95% intervals from 1,000 bootstrap resamples (CP §9.4).

**Proposed.**

- α = 0.05, two-sided.
- A Holm correction across the four registered hypothesis tests:
  - H1a;
  - H1b for shadow;
  - H1b for ice;
  - H3a.
- 1,000 resamples for every bootstrap and 1,000 permutations for every permutation test, with the random seeds recorded.
- Gates A and C are decision rules, not significance tests, so they are not part of the Holm family.

### D-16 How an observation's condition is assigned

**What the documents say.**

- Annotations carry condition flags (RR §13, L533).
- The QA metrics include the clear, shadowed and ice-covered fractions of the lake's area of interest (PP §3.4, L544).
- Which of the two assigns a test observation's condition is not specified (VP §3.4).

**Proposed.** Reference lake-dates take the annotators' final flags. Every other observation takes its condition from its QA fractions. The thresholds are registered before any history is computed (PREREGISTRATION amendment v1.2).

### D-17 Comparison with GLO

**What the documents say.**

- GLO gives annual outlines for 2017–2024 from Sentinel-2 composites of May to November (RR §8.2, L303).
- How Project Bajra's per-scene results are matched to them, and with which metric, is not specified (VP §3.5).
- CP: agreement with GLO is reported (CP SO3).

**Proposed.** Compare each GLO annual outline of Tsho Rolpa and Imja Tsho with that year's reference observation (the window of D-20). Report IoU and area difference, with no pass mark. GLO's composites span May to November, so part of any difference comes from timing.

### D-18 Licences

**What the documents say.**

- RR: "Release derived outlines under CC BY 4.0 with Copernicus attribution; anything derived from OpenStreetMap stays under ODbL" (RR §18, L824).
- PP: code released as open source and derived data under licences compatible with their sources, subject to "The college's intellectual property and publication policy" (PP Appendix A item 14, L1306).

**Proposed.**

1. Check the college's policy in Iteration 0.
2. Choose an OSI-approved code licence (Apache-2.0 or MIT).
3. Release the outlines and the annotation set under CC BY 4.0, with Copernicus attribution.

Track 1 uses no OpenStreetMap data.

### D-19 Threshold baselines and the Otsu index (new)

**What the documents say.**

- MB lists an NDWI baseline and an MNDWI baseline (MB §5, L181-182).
- PP applies fixed thresholds to both indices, "tuned once on the training lakes" (PP §3.5.1, L554).
- Which index the per-scene Otsu threshold runs on is not specified (SM §5.6).
- CP: "NDWI fixed threshold; MNDWI with per-scene Otsu threshold" (CP Table 5).

**Proposed.** Three baselines:

- a fixed NDWI threshold;
- a fixed MNDWI threshold;
- per-scene Otsu on MNDWI inside the lake buffer.

H1a compares the Random Forest with Otsu on MNDWI.

**Why now.** Iteration 1 lists the Otsu index as an open question, but H1a names the Otsu baseline, so the index has to be fixed before registration.

### D-20 Post-monsoon window (new)

**What the documents say.**

- "Take each year's reference observation between mid-September and mid-November" (RR §6, L259; PP §3.4, L534).
- Gate A uses "clear post-monsoon scenes" (RR §9, L351; PP §3.5.1, L562).
- CP uses post-monsoon scenes for trends (CP §13).
- None of them gives exact dates.

**Proposed.** Acquisition dates from 15 September to 15 November inclusive. The same window defines:

- the reference observations;
- the Gate A population;
- the GLO comparison;
- the trend analysis.

### D-21 What a lake outline includes (new)

**What the documents say.** The guideline "will define what counts as the lake, including surface ice, connected ponds and the minimum mapping unit" (PP §3.3.2, L508; SM §10.3). Nothing more is specified.

**Proposed.**

- An outline covers the whole lake surface on the image date: open water, floating ice, lake ice with any snow lying on it, and turbid water.
- Ponds connected to the lake count as part of it. Separate water bodies do not.
- The minimum mapping unit is the documented minimum lake size: 0.003 km² on Sentinel-2 and 0.01 km² on Landsat (RR §1.6, L111).
- Full rules: [annotation guideline v0.1](../research/protocols/annotation-guideline-v0.1.md), §3.

**Why.** A frozen lake has not shrunk. Drawing the whole surface keeps the histories comparable through the year. The detector's misses on ice then appear as area error, which is what H1b measures.

## Deferred to Track 2

These points are outside CP's scope. They are recorded here so that they are not lost.

| Item | Source | Why deferred | Revisit in |
| --- | --- | --- | --- |
| Module D scheduling | SM 11 | Module D has no MB milestone and is outside CP | Track 2 planning at the v1.0 retrospective |
| Published scenario sources for phase 1 | SM 12 | CP excludes flood simulation and exposure (CP Table 2) | Iteration 9, Exposure |
| Exposure epochs, use of GHSL, and the RQ4 question and H4 period | SM 13; VP 4 | As above | Iteration 9 |
| HAND screening scope | SM 14 | As above | Iteration 9 |
| Which research question the survey serves, and how its results are aggregated | SM 15, 16; VP 10 | Track 1 has no surveys or interviews (CP §13) | Track 2, after ethics approval |
| H3b metric | VP 3 | The event-based susceptibility design is not in CP | Iteration 12 |
| RQ5 outcome variable | VP 5 | Conditional on ethics approval | Track 2 |
| Phase exit criteria and milestone naming | VP 9 | They describe the 10-month plan, not Track 1 | Track 2 planning |
| Name of the page for expert assessments and any gated scores | SM 10 | Track 1 uses the Research Lab only (D-14) | Iteration 8 |

## Decisions due later in Track 1

The iteration files list the questions each iteration settles first ("Settle first"). They get IDs from D-22 onward when they are settled.

| Iteration | Questions | Registered analysis affected |
| --- | --- | --- |
| 1 | Which bands serve as Green, NIR and SWIR; what makes a scene usable; how Landsat 7 gaps enter the area; the pixel width for Sentinel-2 outlines; the projected CRS outside UTM zone 45N. The Otsu index is now D-19. | None directly. Recorded in the model card and frozen at `model-freeze-a` |
| 2 | The class scheme; how ice and snow are identified in Sentinel-2; Random Forest settings; the adjudication IoU; susceptibility features and metrics | The adjudication IoU is registered as amendment v1.1 by Friday 8 January 2027, before the annotation sprint, rather than at the start of Iteration 2 |
| 3 | How class probability and clear-sky fraction combine into the confidence score | None directly |
| 4 | QA thresholds; epochs and uncertainty propagation; the autocorrelation correction; PELT settings; the sudden-loss rule | QA thresholds and the "high-confidence" threshold are registered as amendment v1.2 before any history is computed |

## Settled in other documents

- Risk vocabulary (SM 1): [DATA_POLICY.md](DATA_POLICY.md), §8.
- The analysis details of the registered gates and hypotheses: [PREREGISTRATION.md](PREREGISTRATION.md).
