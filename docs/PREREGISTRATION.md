# Project Bajra Preregistration: Track 1 gates and hypotheses

This document fixes how Track 1 will decide its two gates and test its four registered hypotheses: Gate A, H1a, H1b, H2, Gate C and H3a. It does so before anyone sees test data.

PP fixes its success thresholds "before any imagery has been processed", which "guards against the familiar temptation to adjust success criteria after seeing the results" (PP §3.1, L406). CP fixes the Task C success rule "before any test results are seen" (CP §9.5). This document adds the details those statements leave open, so that each result follows mechanically from the data.

**Status:** Draft v0.1, not yet registered. It is registered when the four members have signed §12 and the commit is tagged `prereg-v1`. That is planned for the Iteration 0 sign-off on Wednesday 30 December 2026, and must happen before coding starts on Monday 4 January 2027. Until then, any part may change.

**Registration record:** commit: not yet. Tag `prereg-v1`: not yet. Date: not yet. These are filled in at registration.

**Data seen when drafted (Monday 14 December 2026):** none. No imagery has been processed, no outline drawn and no model trained.

**Sources:**

- RR, PP, CP, SM and VP as in [DECISIONS.md](DECISIONS.md). D-nn means an entry there.
- This draft assumes the proposed choice of every decision. If the team changes a decision before registration, the sections it affects are updated before tagging.

**Convention:** "(proposed)" marks a detail that none of RR, PP, MB or CP specifies. It becomes binding at registration. Everything else is cited.

## 1. What is registered

| Item | Question | Lakes or folds | Metric and threshold | Test and replicates | If missed or not supported | Computed by (planned) |
| --- | --- | --- | --- | --- | --- | --- |
| Gate A | Is the detector good enough to build the lake histories? | Leave-one-lake-out over the training lakes. Tsho Rolpa and Imja Tsho scored once, after the freeze | Median IoU ≥ 0.85 and median absolute area error ≤ 5%, on clear post-monsoon lake-dates of lakes over 0.1 km² | Decision rule on the two medians. 95% intervals from 1,000 lake resamples are reported | Three-day contingency; the first result stays on record (§4.8) | `bajra evaluate gate-a` |
| H1a | Does the Random Forest beat per-scene Otsu on IoU? | As Gate A, all reference lake-dates | Per-lake median IoU | Wilcoxon signed-rank test, paired by lake; α = 0.05, two-sided, Holm-adjusted; interval from 1,000 lake resamples | Reported as not supported | `bajra evaluate h1` |
| H1b | Is area error larger on frozen and shadowed lake-dates? | As Gate A, all reference lake-dates | Absolute area error | Linear mixed model with lake as a random effect; Wald tests; α = 0.05, two-sided, Holm-adjusted | Reported as not supported | `bajra evaluate h1` |
| H2 | Are documented drainages flagged without frequent false flags? | Langmale 2017 and Ngole 2024 (Purepu if D-09 allows). False flags counted on Tsho Rolpa and Imja Tsho | All events flagged; fewer than one false flag per 10 lake-years | Compared with the targets; exact Poisson interval for the rate | Reported as not met; no tuning on event lakes afterwards | `bajra evaluate h2` |
| Gate C | Does a tree model beat logistic regression and the prevalence baseline? | Five folds blocked by river sub-basin | PR-AUC, with non-overlapping 95% intervals | 1,000 bootstrap resamples, stratified by label | Published as a negative finding in the Research Lab (§8.6) | `bajra evaluate gate-c` |
| H3a | Does XGBoost beat logistic regression on PR-AUC? | As Gate C | Difference in PR-AUC | Paired permutation test with 1,000 permutations; α = 0.05, two-sided, Holm-adjusted; interval from the Gate C resamples | Reported as not supported | `bajra evaluate gate-c` |

The commands do not exist yet. They are planned for Iterations 3 and 4, and their final names and paths are recorded with each result in the results register (VP §10).

Not registered in Track 1, because they are outside CP's scope:

- H3b: the event-based design is deferred (VP 3).
- H4: CP excludes exposure analysis (CP Table 2).
- H5: Track 1 has no surveys (CP §13).

Descriptive analyses, which have no pass mark, are listed in §9.

## 2. Rules for every analysis

### 2.1 Significance and multiple tests (D-15)

- α = 0.05, two-sided.
- A Holm correction runs across the four registered tests: H1a, H1b for shadow, H1b for ice, and H3a.
- A hypothesis is supported only if its Holm-adjusted p-value is below 0.05 and the estimate has the predicted sign.
- Gates A and C are decision rules, not significance tests, and are not in the Holm family. H2 is judged against its targets.

### 2.2 Intervals and resampling

- Intervals are 95% percentile intervals from 1,000 bootstrap resamples (CP §9.4). Permutation tests use 1,000 permutations (D-15).
- Module A resamples lakes rather than lake-dates, because the lake-dates of one lake are not independent (proposed).
- Module C resamples lakes stratified by label, so that every resample keeps 47 positives (proposed).
- Random seeds are fixed in the analysis configuration and reported with each result.

### 2.3 Blinding and leakage

1. The test lakes are fixed now: Tsho Rolpa (GL086476E27861N) and Imja Tsho (GL086925E27898N) (CP §9.4; identifiers from PP Table 3.1, L455). Their labels are used only for testing (D-05).
2. Event lakes are neither training lakes nor test lakes for the detector (D-10). Lower Barun is not a training lake (D-03).
3. Test-lake annotations are stored apart from training annotations. Code that builds training or tuning tables refuses test-lake identifiers, and a CI test fails if one appears (roadmap quality bar 1).
4. Before `model-freeze-a`:
   - nobody computes any metric on test-lake reference data;
   - no detector or baseline output is produced for a test-lake lake-date in the reference set;
   - the single Tsho Rolpa scene used for the Iteration 1 walking skeleton is left out of the reference set (proposed).
5. Annotators never see model output (PP §3.3.2, L508). They also draw without GLO or ICIMOD outlines on screen (annotation guideline, §2).
6. The Module C folds are fixed in a committed file before any susceptibility model is fitted (§8.3).

### 2.4 Deviations and post hoc results

- The first result of each registered item stays on record. Anything computed after a change made in the light of results is labelled post hoc (roadmap quality bar 1).
- Every deviation from this plan is listed with the result it affects and the reason for it.
- Negative results are reported in the same place, and in the same detail, as positive ones (VP §1).
- If the reference set ends below CP's floor of 100 lake-dates, the analyses still run and the shortfall is reported.

### 2.5 Amendments

An amendment may change only what the data it affects have not yet informed. Each amendment is a commit tagged `prereg-v1.n`, with an entry in §11 that says what changed and which data had been seen. Two amendments are scheduled:

| Amendment | What it fixes | Chosen using | Deadline |
| --- | --- | --- | --- |
| v1.1 | The IoU below which two outlines of the same lake-date go to adjudication (§3.3) | The week 1 pilot on training lakes | Friday 8 January 2027, before any test-lake lake-date is annotated |
| v1.2 | The QA thresholds and the "clear" rule for scenes outside the reference set (D-16); the confidence that counts as "high" in the sudden-loss rule (§7.2) | Results on the training lakes' reference lake-dates only | Before any area series is computed for an event lake, Tsho Rolpa or Imja Tsho (Iteration 4, from Monday 8 February 2027) |

Some methods are developed on training data only: features, hyperparameters, band choices and the like. They are not registered here. They are recorded in DECISIONS.md and the model cards, and frozen at `model-freeze-a`.

### 2.6 Reproducibility

The analyses run in Python 3.12 (CP Table 7) with locked package versions. Every result records its code commit and dataset versions, and can be regenerated from them (PP §4.3 NFR-02, L712).

## 3. Data and definitions

### 3.1 Lakes

- **Test lakes:** Tsho Rolpa and Imja Tsho.
- **Training lakes:** at least 10 GLO lakes covering shaded valleys, frequently frozen lakes, turbid proglacial lakes and small lakes (CP §8.2; CP Table 2). They come from the lake list committed in Iteration 0 ([research/lakes/lake-list.csv](../research/lakes/lake-list.csv)), whose commit is recorded here at registration.
- **Event lakes:** Langmale, and the upper and lower Ngole lakes. Purepu is added only under D-09.

### 3.2 Reference set

- About 150 lake-dates, with a minimum of 100, across at least 12 lakes (CP SO1).
- Stratified by sensor, season and condition (CP §8.2), with difficult conditions over-represented (PP §3.3.2, L508).
- Drawn under annotation guideline v1.0 or later. Every outline records its guideline version (SM §10.3).
- The sampling plan must give the Gate A population (§4.5) at least 30 lake-dates, with at least 5 from each test lake (proposed).

### 3.3 Reference outlines (proposed)

1. Two annotators draw each lake-date independently (CP SO1). When the lake-date is assigned, before drawing starts, one of them is chosen at random as the primary annotator.
2. If the two outlines reach the adjudication IoU (amendment v1.1) and their condition flags match, the primary annotator's outline and flags are the reference.
3. Otherwise, the two annotators agree a joint outline and flags, as CP says: "resolve disagreements together" (CP §8.2). A third member decides if they cannot agree. The joint outline becomes the reference and is marked as adjudicated (RR §13, L533).
4. Both original outlines are kept, and the inter-annotator IoU is computed from them.

### 3.4 Conditions (D-16)

- There are five conditions: clear, shadow, ice, turbid and cloud edge (PP §3.8, L628).
- The flags are not exclusive: a lake-date may carry several. "Clear" means none.
- Reference lake-dates take the reference flags (§3.3). Other scenes take their condition from their QA fractions (amendment v1.2).

### 3.5 Post-monsoon (D-20)

An acquisition date from 15 September to 15 November inclusive.

### 3.6 Metrics

- IoU = |P ∩ R| / |P ∪ R|, and absolute area error = |A_P − A_R| / A_R × 100%. P is the predicted outline, R the reference outline, and A_P and A_R their areas (CP §9.5).
- Signed area error = (A_P − A_R) / A_R × 100%, reported beside the absolute error (D-04).
- Areas are geodesic (RR §13, L574). IoU is computed in the lake's UTM zone (proposed).
- For the 0.1 km² cut, a lake's size is the area of its reference outline on that lake-date (proposed).
- Each outline is scored whole, within the lake buffer, not on the pixels sampled for training (proposed).

## 4. Gate A

### 4.1 Question

Is the detector good enough to build the lake histories? "Gate A decides which detector is used" (PP Table 6.1, L997), and "The detector proceeds to full processing only if" the gate is met (PP §3.5.1, L562).

### 4.2 Candidates

In order of simplicity:

1. a fixed NDWI threshold;
2. a fixed MNDWI threshold;
3. per-scene Otsu on MNDWI (D-19);
4. the Random Forest;
5. XGBoost (D-06).

### 4.3 Held-out predictions (D-05)

- **A training lake:** predictions of the candidate trained and tuned on the other training lakes, with inner folds grouped by lake (CP §9.4). A fixed threshold is set on the same lakes, at the value that maximises their pooled median IoU (proposed). Otsu needs no training.
- **A test lake:** predictions of the frozen candidate, trained and tuned on all the training lakes.

### 4.4 Choosing and freezing the detector

- **Choice (proposed).** The detector is the candidate with the highest pooled median IoU over the held-out predictions for the training lakes. The pool covers lakes over 0.1 km² in all conditions, because the histories keep flagged scenes (RR §6, L260). If two candidates come within 0.01 of each other, the simpler one is chosen, in the order of §4.2.
- **Freeze.** The tag `model-freeze-a`, planned for Wednesday 3 February 2027, marks the commit that holds:
  - every candidate's trained model, with checksums;
  - the selection report;
  - the model cards.

  All candidates are frozen, not only the chosen one, because H1a and H1b use them.
- **Test lakes.** The test lakes are then scored once, on Thursday 4 February 2027. If the scoring run fails before writing any metric, it may be re-run. Every run is logged.

### 4.5 Population

The population is the chosen detector's held-out predictions (§4.3) on reference lake-dates that are:

- clear (§3.4);
- post-monsoon (§3.5);
- of lakes over 0.1 km² (§3.6).

They are pooled over training and test lakes (D-05; RR §9, L351; PP §3.5.1, L562; CP Table 6).

### 4.6 Rule

Gate A is passed if, over the §4.5 population, the median IoU is at least 0.85 and the median absolute area error is at most 5%. Otherwise it is failed.

The rule uses the point estimates, as the documents state it. 95% intervals, with lakes resampled, are reported beside them but do not change the decision (proposed).

### 4.7 Reported with the decision

- The same two medians for each test lake on its own (D-05), and for each lake.
- The median signed area error (D-04).
- IoU, area error, and pixel precision, recall and F1, by condition and by sensor (CP Table 6; VP §3.4).
- The same figures for every other candidate, for comparison only. No candidate may replace the chosen one after the test lakes have been scored.

### 4.8 If Gate A is missed

- The first result is the registered Gate A outcome and stays on record.
- During the three-day contingency, Monday 8 to Wednesday 10 February 2027, the team may revise the features or labels and retrain (CP §7.3; PP Table 7.2, L1075). By then the test lakes have been seen, so a revised detector is re-evaluated by leave-one-lake-out over all lakes, and the result is reported as post hoc.
- If the revised detector still misses the targets, trends and change statistics use clear observations only, and the shortfall is reported as a finding (PP Table 7.2, L1075).

## 5. H1a

**Hypothesis.** "A Random Forest with DEM-modelled illumination achieves higher IoU than per-scene Otsu thresholding on held-out lakes, with the largest gain on shadowed scenes." (PP §1.3, L203; RR §11, L439)

- **Data.** Held-out predictions (§4.3) of the frozen Random Forest and of Otsu on MNDWI, for every reference lake-date of every lake, in every condition and at every size.
- **Test.**
  - For each lake, take each method's median IoU over that lake's lake-dates.
  - Compare the paired per-lake medians with a Wilcoxon signed-rank test (PP §3.8, L648), two-sided and Holm-adjusted (§2.1).
  - The effect size is the median of the per-lake differences, with a 95% interval from 1,000 lake resamples.
- **Supported** if the Holm-adjusted p-value is below 0.05 and the median difference is positive.
- **Shadow clause.** Reported descriptively. For each condition, report the median lake-date difference in IoU (Random Forest minus Otsu), with a 95% lake-resampled interval. The clause counts as consistent with the data if shadow has the largest point estimate. There is no separate test (VP §3.8).

## 6. H1b

**Hypothesis.** "Area error is larger for partly frozen and shadowed observations than for clear ones." (PP §1.3, L203; RR §11, L439)

- **Data.** The absolute area error (§3.6) of the chosen detector's held-out predictions, for every reference lake-date.
- **Model (proposed).** A linear mixed model, fitted by REML:

  `log(1 + absolute area error %) ~ shadow + ice + turbid + cloud_edge + log10(reference area) + (1 | lake)`

  - The condition flags are 0/1 indicators, so clear lake-dates are the baseline.
  - Lake is a random intercept (PP §3.8, L648).
  - The log transform reduces the skew of percentage errors.
  - The area term accounts for the larger errors of small lakes.
- **Test.** Wald tests of the shadow and ice coefficients, two-sided. Each is Holm-adjusted as a separate test (§2.1).
- **Supported** for a condition if its Holm-adjusted p-value is below 0.05 and its coefficient is positive. Shadow and ice are judged separately.
- **If the model does not converge,** the same fixed effects are fitted by ordinary least squares with standard errors clustered by lake. This is reported as a deviation (proposed).
- The same model is fitted to each of the other candidates and reported descriptively.

## 7. H2

**Hypothesis.** "The pipeline flags each documented drainage in the test set ... in the first clear post-event scene, with fewer than one false flag per ten lake-years at lakes with no reported event." (PP §1.3, L204; RR §11, L440)

### 7.1 Events (D-09)

| Event | Date | Source |
| --- | --- | --- |
| Langmale lake, upper Barun valley | 20 April 2017 | Byers et al. (2019), [E] (RR §2, L124) |
| Upper and lower Ngole lakes, Thame valley | 16 August 2024 | Khadka et al. (2026), [E] (RR §2, L122) |
| Purepu lake, Tibet (only if D-09 allows) | 12–15 July 2023; 8 July 2025 | [P] (RR §2, L121; RR Appendix A2, L1063) |

### 7.2 Flag rule

- "A sudden loss will be flagged when the area falls between two consecutive high-confidence observations by more than their combined uncertainty" (PP §3.5.2, L570).
- The combined uncertainty is √(u₁² + u₂²), the root sum of squares of the two observations' area uncertainties (proposed).
- "High-confidence" means a confidence at or above the threshold set in amendment v1.2.
- Every flag goes to manual review, never to an alert (RR §9, L357; MB §5, L211).

### 7.3 Event recall

An event counts as detected if the rule raises a flag at the first clear scene after the event (clear as defined in amendment v1.2), compared with the last high-confidence observation before it. The target is every event detected (PP Table 3.6, L640; CP Table 6).

### 7.4 False-flag rate (proposed sample)

- **Sample.** The full 1988–2026 series of Tsho Rolpa and Imja Tsho, the only full histories in Track 1. Neither lake appears in RR's table of documented events (RR §2, L118-132). Nor does the HMA GLOF database (v1.3.0, checked 14 December 2026). Its nearest recorded event is at Chokarma Tsho, which HMA names as a separate lake. HMA's lake point for it is about 1.5 km north-west of Imja Tsho, but its ICIMOD ID is 315 m from Imja Tsho's, so AN checks which lake it is before registration ([data/README.md](../data/README.md); [lake list](../research/lakes/README.md)).
- **Lowerings.** A flag whose interval spans a lowering (Tsho Rolpa in 2000, Imja Tsho in 2016) counts in the sensitivity test (§7.6), not as a false flag. That calendar year is left out of the lake-years.
- **Lake-years.** For each lake, the time between its first and last high-confidence observations, in years, minus any years left out.
- **Rate.** False flags per ten lake-years, with an exact Poisson 95% interval. The target is fewer than one (PP Table 3.6, L641; CP Table 6).
- **Sample size.** The sample is under 80 lake-years. The interval is reported so that a rate near the target is not over-read.

### 7.5 Judgement

H2 is met if every event is detected and the false-flag rate is below one per ten lake-years. With two events, recall can only be 0, 0.5 or 1, so the result is also reported event by event.

### 7.6 Sensitivity test (not part of H2)

The sensitivity test reports whether the rule flags the 2000 Tsho Rolpa and 2016 Imja Tsho lowerings (D-09; PP §3.5.2, L570).

## 8. Gate C and H3a

### 8.1 Data (D-11)

- **Lakes.** The 3,624 lakes of ICIMOD's 2020 inventory. The positives are the 47 lakes ranked potentially dangerous, and the negatives are all the others (CP §8.2).
- **Features.** About ten features per lake, from imagery up to 2015, matching the date of the ranking (CP §9.3). Their exact definitions are fixed in Iteration 2, before any model is fitted.
- **If ICIMOD's outlines cannot be downloaded,** GLO outlines are used instead (CP §8). GLO's outlines start in 2017 (RR §8.2, L303), so area and growth features taken from them would postdate the ranking. In that case, those features are recomputed from imagery up to 2015, or the deviation is reported.

### 8.2 Models (D-12)

- **Prevalence baseline:** every lake gets the same score.
- **L2-regularised logistic regression** on standardised features.
- **Random Forest.**
- **XGBoost.**

The models use class weights, without synthetic oversampling (CP Table 5; CP §9.3; CP §9.4).

### 8.3 Folds (D-13)

- There are five folds, blocked by river sub-basin (CP §9.4): every lake in a sub-basin falls in the same fold.
- Sub-basins are assigned to folds so that the positives are spread as evenly as the sub-basins allow. The assignment is greedy, with a fixed seed (proposed).
- The fold file names the source of the sub-basins and reports the number of positives in each fold. It is committed before any susceptibility model is fitted.
- Hyperparameters are tuned in inner folds, grouped by sub-basin, within each training split (proposed).

### 8.4 Metric

- PR-AUC is computed as average precision (scikit-learn `average_precision_score`) on the pooled out-of-fold scores (proposed). Per-fold values are also reported.
- The prevalence baseline's PR-AUC is the share of positives, 47/3,624 ≈ 0.013 (CP Table 6).

### 8.5 Intervals

The intervals come from 1,000 bootstrap resamples of lakes, stratified by label, as 95% percentile intervals. Every model is scored on the same resamples (proposed).

### 8.6 Gate C rule (D-12)

- The best model is whichever of the Random Forest and XGBoost has the higher out-of-fold PR-AUC.
- Gate C is passed if the lower end of the best model's interval lies above both:
  - the upper end of logistic regression's interval;
  - the prevalence baseline's PR-AUC.

  CP's wording is "with non-overlapping 95% intervals" (CP Table 6). Otherwise Gate C is failed.
- Either way, the results stay in the Research Lab (D-14). A failure is published there as a negative finding (RR §9, L370; PP §3.5.3, L586).
- RR and PP also require beating a rule baseline, which Track 1 does not build (D-12). A pass in Track 1 is therefore reported as "Gate C (course version)".

### 8.7 H3a

**Hypothesis.** "Gradient boosting exceeds logistic regression in PR-AUC for expert emulation under spatially blocked validation." (PP §1.3, L205). RR words the validation as leave-basin-out (RR §11, L441); D-13 settles it.

- **Effect.** The difference in PR-AUC, XGBoost minus logistic regression, with a 95% interval from the §8.5 resamples.
- **Test (proposed).** A paired permutation test, as VP lists for H3a: "Bootstrap intervals on PR-AUC differences; permutation tests" (RR §11, L441; PP §1.3, L205).
  - Express each model's scores as percentile ranks within that model.
  - In each of 1,000 permutations, swap each lake's two ranks with probability ½, and recompute the difference.
  - The two-sided p-value is (1 + the number of permuted differences at least as large in absolute value as the observed one) / 1,001.
  - It is Holm-adjusted (§2.1).
- **Supported** if the Holm-adjusted p-value is below 0.05 and the difference is positive.

### 8.8 Reported with them (no pass mark)

- Precision and recall in the top 47 lakes, and the Brier score (CP Table 6).
- F1 at a threshold fixed in Iteration 2, before any model is fitted, and calibration curves (RR §9, L367).
- SHAP values for the tree models, and the area of applicability (RR §9, L369). They describe the models' behaviour, not physical causes.

## 9. Descriptive analyses

These have no pass mark. They are fixed here so that they are not chosen after the results are seen.

| Analysis | Definition | Source |
| --- | --- | --- |
| Inter-annotator agreement | IoU between the two independent outlines of each lake-date, by condition and by sensor; agreement on each condition flag as Cohen's kappa (proposed) | PP Table 3.6, L638; VP §7.1 |
| Interval coverage | Share of reference areas that fall inside the stated uncertainty, overall and by condition | PP §3.5.1, L560 |
| Confidence check | Absolute area error by confidence tercile, and Spearman's correlation between confidence and error (proposed) | PP §3.5.1, L560 |
| Pixel scores | Precision, recall and F1 for the water class, by condition and by sensor | PP Table 3.6, L635; CP Table 6 |
| GLO comparison | As set out in D-17 | VP §3.5 |
| Published area series | For each year from 1988 with a published value: our reference observation minus the published area, in km² (CP Table 6). Where the source states an uncertainty, also the difference relative to the combined uncertainty (PP Table 3.6, L639) | VP §4.1 |
| Trends | Theil–Sen slope with a 95% interval, and the Mann–Kendall test, on the reference observations (one per year: post-monsoon, high confidence). The full series serves as a sensitivity analysis | PP §3.5.2, L566-568; CP Table 6 |
| Change points | PELT, with settings chosen in Iteration 4 on lakes without known events | PP §3.5.2, L568 |
| Lowering sensitivity | §7.6 | D-09 |

No trend in GLOF frequency is tested or claimed (SM §1.4).

## 10. Timeline

| Step | When |
| --- | --- |
| `prereg-v1` tagged | Wednesday 30 December 2026, at the sign-off; in any case before Monday 4 January 2027 |
| Amendment v1.1 (adjudication IoU) | Friday 8 January 2027, with guideline v1.0 and before the annotation sprint |
| `model-freeze-a` | Wednesday 3 February 2027 |
| Test lakes scored, once | Thursday 4 February 2027 |
| Gate A, H1a and H1b decided | Friday 5 February 2027 |
| Amendment v1.2 (QA, clear and high-confidence thresholds) | Before any history is computed, from Monday 8 February 2027 |
| Gate C and H3a decided | Friday 19 February 2027 |
| H2 decided | By the end of Iteration 4, Sunday 21 February 2027 |

## 11. Amendment log

| Version | Date | What changed | Data seen before the change |
| --- | --- | --- | --- |
| prereg-v1 | | First registration | None |

## 12. Sign-off

By signing, each member confirms that they have read this plan and have not seen any test data.

| Role | Name | Date signed |
| --- | --- | --- |
| DE: data engineering lead | | |
| AN: annotation and analysis lead | | |
| ML: machine learning lead | | |
| SI: susceptibility and integration lead | | |

To register, commit the signed file, then run `git tag -a prereg-v1 -m "Preregistration v1"` and `git push origin prereg-v1`. Optionally, deposit the tagged file on OSF for a public timestamp.
