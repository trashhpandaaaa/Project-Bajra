# Project Bajra Validation Plan

This plan sets out how Project Bajra's methods and research hypotheses are to be tested: the validation principles, the five research questions with their falsifiable hypotheses and statistical tests, the validation design for each module, quality control for the original data, the dates of the gates and phase exits, the software acceptance criteria for each development milestone, and a register in which results will be recorded once they exist. Every threshold below is a target or gate fixed in advance by the project documents and cited to them; none has been evaluated. The methods being validated are described in SCIENTIFIC_METHODS.md, the rules on information classes and provenance are in DATA_POLICY.md, and points on which the documents disagree are marked for resolution in DECISIONS.md.

**Status:** Plan; no validation has been carried out and no gate or hypothesis has been evaluated (Milestone 0, December 2026). Nothing in this document has been implemented or validated yet.

**Sources:** RR = `docs/reports/phase1-research-report.md` (Phase 1 research and technical feasibility report, as of 2 December 2026); PP = `docs/proposals/academic-proposal.md` (formal academic project proposal, draft for supervisor review, December 2026); MB = `docs/MASTER_BRIEF.md` (Project Bajra master development instruction; it calls the proposal `GLOFGuard_Formal_Academic_Proposal.md`, which is PP).

## Conventions

The conventions of SCIENTIFIC_METHODS.md apply: "(RR §9, L344-351)" cites section and line numbers; RR evidence tags [E], [R], [A] and [P] are kept where they matter (RR, L5); "Not specified in the project documents" marks a gap; "⚠ Discrepancy (to be resolved in DECISIONS.md)" marks a point where RR, PP and MB differ, with each version cited and none preferred. RR calls the two gates "Module A go/no-go" and "Module C go/no-go" (RR §16, L763 and L765); PP calls them Gate A and Gate C (PP §3.5.1, L562; PP §3.5.3, L586). This plan uses Gate A and Gate C.

## 1. Principles

| Principle | What the documents say | Source |
| --- | --- | --- |
| Targets are not results | "Treat these as targets, never achieved results until testing confirms them." Do not invent "validation metrics". Every claimed capability "must be implemented and tested". | MB §5, L199; MB §2, L64; MB §12, L616 |
| Gates and thresholds are fixed in advance | Hypotheses are tested against "success thresholds ... fixed in this proposal before any imagery has been processed. Fixing the thresholds in advance guards against the familiar temptation to adjust success criteria after seeing the results." For Module C: "Analysis plan and gate documented before test results are seen"; "Gate defined in advance". | PP §3.1, L406; PP §1.5 SO6, L226; RR §20.2, L889 |
| Negative results are published | A Module C model that fails its gate is "published as a negative finding in the Research Lab"; RR's gap analysis calls for "published negative results"; the Research Lab presents "negative results"; a gate decision is "reported whether positive or negative". | RR §9, L370; RR §4, L172; PP §4.2 FR-13, L698; PP §1.5 SO6, L226; PP §3.5.3, L586 |
| Test data are spatially independent | "Validation is spatially independent wherever possible: leave-one-lake-out for the detector and spatially blocked folds for the susceptibility models." Spatial cross-validation is required because random splits inflate skill. MB requires leave-one-lake-out validation "to reduce spatial leakage". | PP §3.8, L628; RR §9, L366; MB §5, L190 and L225 |
| Test data are never used for tuning | "Test lakes and test regions are fixed before model development and never used for tuning." Hyperparameters are tuned "so that no lake informs the tuning of a model later tested on it". | PP §3.8, L628; PP §3.3.2, L508; PP §3.5.1, L556 |
| Results are reported by condition and sensor | "results are reported by condition (clear, shadowed, partly frozen, turbid, cloud edge) and by sensor, not only as overall averages"; MB requires "Results by observation condition". | PP §3.8, L628; MB §5, L197 |
| Reference data are created blind | "Annotators will work independently without seeing model output". | PP §3.3.2, L508 |
| Results are reproducible | "Any published result can be regenerated from its recorded code commit and dataset versions", verified by a "Re-run of a sample lake before each release". | PP §4.3 NFR-02, L712; RR §12, L504 |
| External review | Phase 7 exit criterion: "External review by a glaciologist"; a structured walkthrough with the consulted glaciologist or hydrologist checks "whether the wording and labelling of results could mislead users". | RR §16, L780; PP §7.2, L1056; PP §3.8, L650 |

Not specified in the project documents: the significance level for hypothesis tests, any correction for multiple comparisons, and the number of bootstrap or permutation replicates.

## 2. Research questions and hypotheses

RR §11 (L433-449) and PP §1.3 Table 1.2 (L195-207) state the questions and hypotheses; PP §3.8 (L648) gives the tests in more detail. RR: "RQ1 is the most defensible and should anchor the thesis; RQ3 is the most ambitious and may end in a useful negative result." (RR §11, L435). PP has "one primary research question and four secondary questions"; RQ3 "is exploratory and may well end in a negative result, and RQ5 will be pursued only if ethics approval is granted in time" (PP §1.3, L197). The tables quote each document exactly; quoted hypotheses are statements to be tested, not results.

### RQ1: per-scene lake-area histories

| Element | RR §11 (L439) | PP §1.3 Table 1.2 (L203) and §3.8 (L648) |
| --- | --- | --- |
| Status | Anchors the thesis (RR L435) | "Primary" |
| Question | "How accurately can an open, automated Sentinel-2 and Landsat pipeline reconstruct per-scene area histories (1988–2026) of Tsho Rolpa, Imja Tsho and Lower Barun, and which Himalayan confounders drive its errors?" | "How accurately can an open, automated Sentinel-2 and Landsat pipeline reconstruct per-scene area histories of Tsho Rolpa and Imja Tsho from 1988 to 2026, and which Himalayan confounders (terrain shadow, lake ice and snow, turbid water, mixed pixels and cloud) drive its errors?" |
| H1a | "A Random Forest with DEM-modelled illumination beats per-scene Otsu thresholding on IoU for held-out lakes, with the largest gain on shadowed scenes." | "A Random Forest with DEM-modelled illumination achieves higher IoU than per-scene Otsu thresholding on held-out lakes, with the largest gain on shadowed scenes." |
| H1b | "Area error is larger for partly frozen and shadowed observations than for clear ones." | "Area error is larger for partly frozen and shadowed observations than for clear ones." |
| Test | "Paired Wilcoxon test with bootstrap effect sizes; mixed-effects model with lake as a random effect" | Table 1.2: "Paired Wilcoxon signed-rank test on per-lake IoU; mixed-effects model of area error with lake as a random effect". §3.8: H1a by "a paired Wilcoxon signed-rank test on per-lake median IoU for the Random Forest and the Otsu baseline, with a bootstrap confidence interval for the difference. Aggregating to lakes first prevents lakes with many scenes from dominating the test." H1b by "a mixed-effects model of absolute area error, with image condition as a fixed effect and lake as a random effect." |
| Data | "Expert-annotated outlines; published areas; GLO outlines" | Not listed in Table 1.2; SO3 quantifies "agreement with published areas and GLO outlines" (PP L223) |

MB's primary research question names all three lakes and "Himalayan observation conditions" (MB §1, L30).

Differences:

- ⚠ Discrepancy (to be resolved in DECISIONS.md): **RQ1 lake set.** RR and MB include Lower Barun; PP covers Tsho Rolpa and Imja Tsho only (details in SCIENTIFIC_METHODS.md §2.1).
- PP lists the confounders; RR does not. PP specifies aggregation to per-lake median IoU, absolute area error and image condition as a fixed effect; RR does not. These are refinements, not contradictions.

### RQ2: abrupt lake-area losses

| Element | RR §11 (L440) | PP §1.3 Table 1.2 (L204) and §3.8 (L640-641) |
| --- | --- | --- |
| Status | Not stated | "Secondary" |
| Question | "Can sudden lake-area losses from known outbursts be detected automatically without frequent false flags?" | "Can abrupt lake-area losses from documented drainage events be detected automatically without frequent false flags?" |
| H2 | "The pipeline flags each known drainage (Langmale 2017, Ngole 2024, Purepu 2023 and 2025) in the first clear post-event scene, with fewer than one false flag per 10 lake-years on lakes with no reported event." | "The pipeline flags each documented drainage in the test set (Langmale 2017, Ngole 2024, Purepu 2023 and 2025) in the first clear post-event scene, with fewer than one false flag per ten lake-years at lakes with no reported event." |
| Test | "Event recall and false-flag rate" | "Event recall; false-flag rate"; targets "H2: all test events" and "H2: fewer than one" flag per ten lake-years (PP Table 3.6, L640-641) |
| Data | "Module A and B outputs; event databases" | GLOF event databases "for RQ2 and RQ3" (PP Table 3.2, L485) |

Differences: wording only ("sudden ... known outbursts" against "abrupt ... documented drainage events"). Whether the Tsho Rolpa and Imja lowerings count as positive controls differs between the documents; see §4.3.

### RQ3: susceptibility (exploratory)

| Element | RR §11 (L441) | PP §1.3 Table 1.2 (L205) and §3.8 (L648) |
| --- | --- | --- |
| Status | "the most ambitious and may end in a useful negative result" (RR L435) | "Secondary, exploratory" |
| Question | "Can remotely sensed lake and catchment attributes reproduce ICIMOD's 2020 dangerous-lake ranking, and separate lakes that burst from matched lakes that did not, under spatially independent validation?" | "Can remotely sensed lake and catchment attributes reproduce ICIMOD's 2020 ranking of potentially dangerous lakes under spatially independent validation, and can the same attributes separate lakes that burst from matched lakes that did not?" |
| H3a | "Gradient boosting exceeds logistic regression on PR-AUC for expert emulation under leave-basin-out validation." | "Gradient boosting exceeds logistic regression in PR-AUC for expert emulation under spatially blocked validation." |
| H3b | "Event discrimination scores lower PR-AUC than expert emulation, meaning models reproduce expert judgement more easily than they anticipate outbursts." | "Event-based discrimination shows less skill than expert emulation, measured as the gain in PR-AUC over each design's prevalence baseline." |
| Test | "Bootstrap intervals on PR-AUC differences; permutation tests" | "Bootstrap intervals on PR-AUC differences; permutation tests". §3.8: "Because PR-AUC depends on the proportion of positives, H3b will compare each design's gain over its own prevalence baseline, with ROC-AUC as a secondary, prevalence-independent check." |
| Data | "ICIMOD 2020 ranks; HMA GLOF database; Landsat features" | ICIMOD/UNDP ranks as "expert labels for RQ3" and GLOF event databases (PP Table 3.2, L483 and L485); structured expert judgements (PP Table 3.3, L503) |

Differences:

- ⚠ Discrepancy (to be resolved in DECISIONS.md): **H3a validation scheme.** "leave-basin-out" (RR L441; MB §5, L225 "spatially grouped or leave-basin-out") against "spatially blocked" folds from "sub-basins or spatial blocks", because "holding out whole major basins is not practical" with 42 of the 47 ranked lakes in the Koshi basin (PP L205; PP §3.5.3, L582). See SCIENTIFIC_METHODS.md §7.5.
- ⚠ Discrepancy (to be resolved in DECISIONS.md): **H3b metric.** RR compares raw PR-AUC between the two designs (RR L441); PP compares each design's gain in PR-AUC over its own prevalence baseline, with ROC-AUC as a secondary check (PP L205, L648).

### RQ4: exposure change

| Element | RR §11 (L442) | PP §1.3 Table 1.2 (L206) and §3.8 (L648) |
| --- | --- | --- |
| Status | Not stated | "Secondary" |
| Question | "How did buildings and roads inside the published Tsho Rolpa outburst footprints change between 2000 and 2025?" | "Which buildings and infrastructure lie inside published Tsho Rolpa outburst-scenario footprints, and how has built-up surface inside those footprints changed since 2000?" |
| H4 | "Built-up surface inside the footprints grew faster than in the rest of Dolakha district over 2000–2020." | "Built-up surface inside the footprints grew faster than in the rest of Dolakha district between 2000 and 2018." |
| Test | "Growth ratios with bootstrap over settlements" | "Growth ratios with bootstrap resampling over settlements" |
| Data | "GHSL epochs; OpenStreetMap; field inventory; published scenarios" | GHS-BUILT-S R2023A for built-up change inside footprints (PP Table 3.2, L488); OpenStreetMap and the field inventory for the present-day situation (PP §3.6, L616) |

Differences:

- ⚠ Discrepancy (to be resolved in DECISIONS.md): **RQ4 question and H4 period.** RR asks about change 2000–2025 and tests 2000–2020; PP asks which assets lie inside the footprints and how built-up surface changed since 2000, and tests 2000–2018 because GHSL is "interpolated between observed years and extrapolated after 2018" (PP §3.6, L616). See SCIENTIFIC_METHODS.md §9.3.

### RQ5: warning knowledge (conditional on ethics approval)

| Element | RR §11 (L443) | PP §1.3 Table 1.2 (L207) and §3.8 (L648) |
| --- | --- | --- |
| Status | Not stated | "Secondary, conditional on ethics approval" |
| Question | "In the Tama Koshi corridor, how does knowledge of GLOF warning signals and evacuation routes vary with height above the river and with past evacuation experience?" | "In the Tama Koshi corridor, how does knowledge of GLOF warning channels and evacuation routes vary with a household's height above the river and with past evacuation experience?" |
| H5 | "Households lower above the river, and those with past evacuation experience, more often identify the official warning signal correctly." | "Households living lower above the river, and those with past evacuation experience, more often identify an official warning channel correctly." |
| Test | "Logistic regression with settlement random effects" | "Logistic regression with settlement random effects" |
| Data | "Community survey" | Community preparedness survey (PP Table 3.3, L505) |

Differences:

- ⚠ Discrepancy (to be resolved in DECISIONS.md): **RQ5 outcome variable.** RR measures correct identification of "the official warning signal"; PP measures correct identification of "an official warning channel". These are different survey outcomes.

## 3. Module A validation design

### 3.1 Reference set

- **Size.** "About 600 lake-dates across 30+ lakes" (RR §10.1, L394); "About 600 annotated lake-dates (minimum 400) across at least 30 lakes" (PP §1.5 SO1, L221; PP Table 3.3, L502); [R] "accept 400 lake-dates as a floor" (RR §20.2, L884).
- **Stratification.** "by sensor, season and condition (clear, shadow, ice, turbid, cloud edge)" (RR §10.1, L394; PP Table 3.3, L502). Difficult conditions "will be deliberately over-represented across all sensors" (PP §3.3.2, L508).
- **Lake selection.** At least 30 lakes "selected from the GLO and ICIMOD inventories to cover shaded valleys, frequently frozen lakes, turbid proglacial lakes and small lakes" (PP §3.2, L464).
- **Blinding and fixing.** Annotators work "without seeing model output, and test lakes will be fixed before model development begins" (PP §3.3.2, L508).
- **Start.** "Begin with a small manually verified pilot dataset" (MB §9, L479); "Draft annotation guideline v0.1 and pilot it on 20 lake-dates" (RR §21, L930).
- How the test lakes fixed in advance (PP L508, L628) relate to the leave-one-lake-out rotation, for example through nested cross-validation, is Not specified in the project documents.

### 3.2 Methods compared and validation scheme

- Methods: fixed NDWI and MNDWI thresholds, per-scene Otsu thresholding and the Random Forest, "compared on the same held-out lakes" (PP §3.5.1, L552-556; MB §5, L179-184; RR §21, L902).
- Leave-one-lake-out "across at least 30 annotated lakes" (RR §9, L350; PP §3.5.1, L562; MB §5, L190).
- Hyperparameters tuned "by grouped cross-validation so that no lake informs the tuning of a model later tested on it" (PP §3.5.1, L556); "Grouped CV tuning, no lake in two folds" and "Pixel sampling stratified by condition" (PP Figure 4.4, L874-875).

### 3.3 Metrics

| Metric | Definition | Use or target | Source |
| --- | --- | --- | --- |
| Intersection over Union (IoU) | "Area of overlap between predicted and reference outlines divided by the area of their union, per lake-date" | Gate A: median ≥ 0.85 on clear scenes of lakes over 0.1 km²; H1a | PP Table 3.6, L634; RR §9, L338; MB §5, L193 |
| Precision, recall and F1 | "Pixel-level agreement for the water class; separates over-detection from under-detection" | "Reported by condition and sensor" | PP Table 3.6, L635; MB §5, L194-195 |
| Area error | "Signed and absolute percentage difference from the reference area" | Gate A (see §3.6); H1b | PP Table 3.6, L636; RR §9, L338; MB §5, L196 |
| Interval coverage | "Share of reference areas that fall within the stated uncertainty" | "Checks whether stated uncertainties are realistic"; no numeric target | PP Table 3.6, L637; PP §3.5.1, L560 |
| Confidence check | "whether low-confidence observations really have larger errors" | No numeric target | PP §3.5.1, L560 |
| Inter-annotator IoU | "Agreement between the two annotators" | "Practical ceiling on demonstrable accuracy"; no numeric target | PP Table 3.6, L638; RR §10.6, L429 |

### 3.4 Per-condition and per-sensor reporting

- Conditions: clear, shadowed, partly frozen, turbid and cloud edge (PP §3.8, L628), matching the annotation strata (RR §10.1, L394). RR §9 lists four for error reporting: "clear, shadowed, partly frozen and turbid cases" (RR §9, L350). PP adds reporting "by sensor" (PP §3.8, L628). MB: "Results by observation condition" (MB §5, L197).
- Annotations carry condition flags (RR §13, L533). How the condition of a test observation is assigned (annotator flag or automatic QA metric) is Not specified in the project documents.

### 3.5 External comparison with the Glacial Lake Observatory

- [R] "Compare against the Glacial Lake Observatory, which reports F1 of 0.80–0.92 for its deep-learning outlines." (RR §9, L350). GLO is "an external benchmark for Module A" (RR §8.2, L303) and an "External benchmark for detection" (PP Table 3.2, L482). PP SO3: "agreement with published areas and GLO outlines quantified" (PP §1.5, L223).
- GLO provides annual outlines for 2017–2024 from May–November Sentinel-2 composites, for lakes from 0.001 km², under CC BY 4.0 (RR §4, L171; RR §8.2, L303; PP §2.4, L288).
- GLO's F1 range is GLO's own reported figure, not a Project Bajra target.
- Not specified in the project documents: how per-scene Project Bajra observations are matched to GLO's annual composite outlines; which agreement metric is used; whether any agreement threshold applies.

### 3.6 Gate A (Module A go/no-go)

| Element | RR | PP | MB |
| --- | --- | --- | --- |
| Scenes | "clear post-monsoon scenes" (RR §9, L351) | "clear post-monsoon scenes" (PP §3.5.1, L562) | "clear-scene target" (MB §5, L199) |
| Lakes | "lakes over 0.1 km²" | "lakes larger than 0.1 km²" | "lakes larger than 0.1 km²" |
| IoU | "median IoU of at least 0.85" | "a median IoU of at least 0.85" | "median IoU ≥ 0.85" |
| Area error | "median area error within 5%" | "a median absolute area error of no more than 5%" | "median area error ≤ 5%" |
| Validation | Leave-one-lake-out (RR §9, L350) | "under leave-one-lake-out validation" | Leave-one-lake-out (MB §5, L190) |
| Date | 14 May 2027 (RR §16, L763) | "planned for 14 May 2027" (PP L562; PP Table 7.1, L1058) | No date |

⚠ Discrepancy (to be resolved in DECISIONS.md): **Gate A area-error statistic.** PP specifies the median of absolute area errors (PP §3.5.1, L562; PP Table 3.6, L636: "Gate A: median absolute error ≤ 5%"). RR ("median area error within 5%", RR §9, L351) and MB ("median area error ≤ 5%", MB §5, L199) do not say whether the median is taken over signed or absolute errors.

What the gate decides and what happens if it is missed:

- "The detector proceeds to full processing only if" the gate is met; otherwise "the features, labels or scene-selection rules will be revised before the lake histories are produced" (PP §3.5.1, L562; PP Figure 3.1, L420-422).
- "Gate A decides whether detector outputs are used to build the lake histories" (PP §4.7, L867); "Gate A decides which detector is used" (PP Table 6.1, L997).
- Contingency if the detector fails: "Revise features and labels; restrict histories to clear observations; report the shortfall as a finding" (PP Table 7.2, L1075).
- Phase 4 exit criterion: "Module A gate met" (RR §16, L777); "Gate A met" (PP Table 7.1, L1053).

### 3.7 Condition that would justify a U-Net

- [R] "Consider a U-Net only if the Random Forest misses that bar on ice or shadow cases and at least several hundred annotated chips exist." (RR §9, L351)
- "A U-Net will be considered in a later phase only if the Random Forest misses its targets on shadowed or frozen lakes and several hundred annotated image chips are available." (PP §3.5.1, L558)
- U-Net and Sentinel-1 "become phase 2 options, triggered by the Module A gate" (RR §20.1, L874). PyTorch or TensorFlow only "if a later, justified research experiment requires them" (MB §3, L105).
- "Several hundred" is not quantified further and the chip size is Not specified in the project documents.

### 3.8 Tests for H1a and H1b

- H1a: paired Wilcoxon signed-rank test on per-lake median IoU, Random Forest against the Otsu baseline, with a bootstrap confidence interval for the difference (PP §3.8, L648); RR: "Paired Wilcoxon test with bootstrap effect sizes" (RR §11, L439). The shadowed-scene part of H1a ("largest gain on shadowed scenes") uses the per-condition results of §3.4; a separate test for it is Not specified in the project documents.
- H1b: mixed-effects model of absolute area error, image condition as a fixed effect, lake as a random effect (PP §3.8, L648; RR §11, L439).

## 4. Module B validation

[R] RR's headline metric for Module B: "Agreement with published areas; recall of known breaks" (RR §9, L339).

### 4.1 Agreement with published area series

| Lake | Series | Years | Values recorded in RR | Source |
| --- | --- | --- | --- | --- |
| Imja Tsho | Haritashya et al. (2018) | 1956–2017 | 0.03 km² (1956, seven ponds); 0.07 km² (1964); 0.19 km² (1975); 0.40 km² (1984); 0.60 km² (1992); 1.06 km² (May 2009); 1.28 km² plus 0.12 km² for Amphulapche Lake (October 2014); 1.30–1.33 km² (2017) | RR §9, L358; RR Appendix A6, L1098; PP §2.4, L288 |
| Lower Barun | Haritashya et al. (2018) | 1975–2017 | 0.04 km² (1975) to 1.8 km² (2017); up 34% over 2000–2017 and by 0.19 km² in the last three years | RR §9, L358; RR Appendix A6, L1118; PP §2.4, L288 |
| Tsho Rolpa | Kayastha and Maskey (2024) | 1959–2021 | 0.23 km² (1959) to 1.65 km² (2021) | RR §9, L358; RR Appendix A6, L1107; PP §2.4, L288 |
| Tsho Rolpa | ICIMOD (2019) | Growth over 2010–2015; the date of the area figure is Not specified in the project documents | About 1.6 km², with 3.3% growth over 2010–2015 | RR Appendix A6, L1108 |

Further benchmarks named in the documents:

| Dataset | Coverage | Role given | Source |
| --- | --- | --- | --- |
| Glacial Lake Observatory (Rawlins et al., 2026) | Annual, 2017–2024 | External benchmark | RR §8.2, L303; PP Table 3.2, L482 |
| Hi-MAG (Chen et al., 2021) | Annual, 2008–2017, 30 m | "Annual benchmark" | RR §8.2, L307; PP Table 2.1, L314 |
| HMA inventory (Wang et al., 2020) | 1990 and 2018 | "Long-baseline change check" | RR §8.2, L306; PP Table 2.1, L314 |
| ICIMOD inventories | 2001 and 2011 | "Historical baselines" (counts differ mainly by method) | RR §8.2, L305; PP §1.2, L187 |

- Metric: "Difference from published values relative to the combined uncertainty", "Reported per lake and epoch" (PP Table 3.6, L639). No numeric agreement target is specified.
- Caveat: published series "combine measurements made with different sensors, methods and lake definitions"; at Imja, Haritashya et al. (2018) report Amphulapche Lake separately, and "Uncertainty is often stated for individual measurements but is rarely carried through into estimates of trend" (PP §2.4, L290).
- How the combined uncertainty is formed when a published value has no stated uncertainty is Not specified in the project documents.
- Whether the Lower Barun series is used for RQ1 depends on the Lower Barun discrepancy (SCIENTIFIC_METHODS.md §2.1).

### 4.2 Trend robustness checks

- Trends from the reference observations (one per year, post-monsoon, high confidence), with the full series "used in a sensitivity analysis" (PP §3.5.2, L566).
- Autocorrelation checked; where present, variance correction or block bootstrap (PP §3.5.2, L568).
- PELT penalty "chosen on lakes that have no known events" (PP §3.5.2, L568).
- No numeric targets are specified for these checks.

### 4.3 Positive controls, event recall and false flags (H2)

| Event | Date | Evidence tag and source | Role |
| --- | --- | --- | --- |
| Langmale lake, upper Barun valley | 20 April 2017 | [E] Byers et al. (2019) (RR §2, L124) | H2 positive control (RR L440; PP L570) |
| Upper and lower Ngole lakes, Thame valley | 16 August 2024 | [E] Khadka et al. (2026) (RR §2, L122) | H2 positive control (RR L440; PP L570) |
| Purepu supraglacial lake, Tibet | 12–15 July 2023 | [P] EGUsphere preprint (RR Appendix A2, L1062); PP cites the preprint Q. Xu et al. (2026) (PP §3.5.2, L570; PP §8.2, L1209) | H2 positive control (RR L440; PP L570) |
| Purepu supraglacial lake, Tibet | 8 July 2025 | [P] (RR §2, L121) | H2 positive control (RR L440; PP L570) |
| Tsho Rolpa lowering | 2000 (3 m) | RR §3, L150; PP §2.7, L327 | Disputed; see below |
| Imja Tsho lowering | 2016 (about 3.4 m) | RR §3, L151; RR Appendix B, L1202 | Disputed; see below |

⚠ Discrepancy (to be resolved in DECISIONS.md): **positive controls for change detection.** RR uses the 2000 Tsho Rolpa and 2016 Imja lowerings as positive controls together with Langmale 2017 and Ngole 2024 (RR §9, L357). PP treats the lowerings as "a harder test, since lowering a lake by about 3 m may reduce its area only slightly", reported "as a measure of sensitivity, not as part of H2" (PP §3.5.2, L570; PP Table 2.1, L317). See SCIENTIFIC_METHODS.md §6.6.

- **Event recall.** "Share of documented drainages flagged in the first clear post-event scene"; target "H2: all test events" (PP Table 3.6, L640).
- **False-flag rate.** "Flags per ten lake-years at lakes without reported events"; target "H2: fewer than one" (PP Table 3.6, L641; RR §11, L440). "Lakes with no reported events supply the false-flag rate." (PP §3.5.2, L570)
- **Flag rule.** A flag is raised when the area falls between two consecutive high-confidence observations by more than their combined uncertainty (PP §3.5.2, L570). Every flag goes to manual review, never to an alert (RR §9, L357; PP §3.5.2, L570; MB §5, L211).
- The two Purepu events rest on sources tagged [P] or preprints; RR asks that [P] items be checked against the primary source before reuse (RR Appendix A, L1036).
- Not specified in the project documents: which lakes and how many lake-years form the false-flag sample; what makes a scene "clear" for the first post-event scene; how recall is reported for the sensitivity test on lowerings.

## 5. Module C validation and Gate C

- **Pre-specification.** "Analysis plan and gate documented before test results are seen" (PP §1.5 SO6, L226); "simple models first, spatially blocked validation, precision–recall metrics and a success threshold fixed in advance" (PP §2.5, L302). Where the analysis plan is recorded before results are seen is Not specified in the project documents.
- **Designs.** Expert emulation and event-based case–control, analysed separately and never mixed (RR §9, L363; PP §3.5.3, L576; MB §5, L223). The event design is attempted only "if enough events have a confirmed source lake and usable pre-event imagery" (PP §3.5.3, L576). The expert-emulation label definition differs between RR and PP (SCIENTIFIC_METHODS.md §7.2).
- **Folds.** Spatial cross-validation; the scheme (leave-basin-out against sub-basins or spatial blocks) is a discrepancy, see §2 (H3a) and SCIENTIFIC_METHODS.md §7.5.
- **Imbalance.** Class weights, and in RR grouped stratified folds; no synthetic oversampling (RR §9, L368; PP §3.5.3, L582).
- **Models.** Prevalence baseline, rule baseline, L2 logistic regression, shallow decision tree, Random Forest, XGBoost (RR §9, L365; PP §3.5.3, L580). MB's list omits the two baselines (SCIENTIFIC_METHODS.md §7.4).

| Metric | Definition or purpose | Use | Source |
| --- | --- | --- | --- |
| PR-AUC | "Area under the precision–recall curve" | Primary metric; Gate C; H3a and H3b | RR §9, L367; PP Table 3.6, L642 |
| Precision and recall at k | "Performance among the top-ranked lakes" | "Practical usefulness of a ranking" | RR §9, L367; PP Table 3.6, L643 |
| F1 at a stated threshold; Brier score; calibration | "Classification quality and reliability of scores" | "Reported with bootstrap intervals" | RR §9, L367; PP Table 3.6, L644 |
| ROC-AUC | "secondary, prevalence-independent check" | H3b (PP only) | PP §3.8, L648 |

The value of k and the F1 threshold are Not specified in the project documents.

**Gate C** (planned for 30 July 2027; RR §16, L765; PP §3.5.3, L586):

⚠ Discrepancy (to be resolved in DECISIONS.md): **Gate C definition.** RR: the model reaches the risk page "only if it beats both logistic regression and the rule baseline on PR-AUC under spatial cross-validation, with non-overlapping bootstrap intervals" (RR §9, L370). PP: scores leave the Research Lab "only if the model outperforms the prevalence and rule-based baselines in PR-AUC under spatial cross-validation, with non-overlapping bootstrap intervals; a decision tree, Random Forest or XGBoost model must, in addition, outperform logistic regression in the same way" (PP §3.5.3, L586). MB requires "the validation gate defined in the research report" (MB §5, L229; MB §9, L505). The name of the page the scores reach is a further discrepancy (SCIENTIFIC_METHODS.md §7.9).

Outcome reporting:

- If passed: a relative ranking among inventoried lakes, labelled "predicted", shown with intervals, and never described as outburst probabilities (PP §3.5.3, L586).
- If not passed: "published as a negative finding in the Research Lab" (RR §9, L370); "reported as a negative finding" (PP §3.5.3, L586).
- Phase 4 exit: "Module C gate decided either way" (RR §16, L777); "Gate C decided either way" (PP Table 7.1, L1053).
- Independent comparison: the IDEA expert judgements, collected without experts seeing ICIMOD's ranks or model output (RR §10.1, L395; PP §3.3.2, L510). How the comparison is quantified is Not specified in the project documents.
- Context only: [P] a 2026 preprint reports terrain-based scores near 0.9 falling to 0.54–0.76 against matched controls (RR §9, L366). This is not a Project Bajra target.

## 6. Module D and Module E validation

### 6.1 Module D: environmental conditions (unscheduled, deferred)

- Module D has no MB milestone and is unscheduled (deferred); its scheduling is a discrepancy between RR and PP (SCIENTIFIC_METHODS.md §8).
- Ground truth: "None for triggers". Headline metric: "Case-study plausibility only" (RR §9, L341).
- [R] Every Isolation Forest flag is reviewed by hand (RR §9, L375).
- No skill score, alert precision or forecast metric is defined, and none may be claimed: "any alert rule would have very low precision" (RR §9, L376).
- Not specified in the project documents: which case studies are used and who judges plausibility.

### 6.2 Module E: exposure

- Ground truth: "Published model outputs; field-checked assets". Headline metric: "Positional and attribute accuracy of assets" (RR §9, L342).
- Positional accuracy: "GNSS accuracy and agreement on the 10% of re-measured assets", "Reported per asset type" (PP Table 3.6, L645).
- Field quality control: [R] "GNSS accuracy recorded per point, photos for every asset, and a 10% re-measurement by a second team member" (RR §10.6, L431; PP Table 3.3, L504). Fieldwork exit criterion: "Quality-control checks passed" (PP Table 7.1, L1052).
- Digitised scenario extents record their positional error (RR §20.2, L885; PP §3.4, L546; PP §3.6, L618).
- Errors found in the field are corrected in OpenStreetMap where appropriate (PP §3.6, L614; RR §10.1, L396).
- RQ4 test: growth ratios with bootstrap resampling over settlements (RR §11, L442; PP §3.8, L648); the period is a discrepancy (§2, RQ4).
- Not specified in the project documents: how attribute accuracy is measured; any numeric positional or attribute accuracy target.

## 7. Annotation and survey quality control

### 7.1 Annotation

- [R] "two independent annotators per lake-date; inter-annotator IoU reported; disagreements above a set threshold go to the adjudicator; the guideline is versioned and every outline records its guideline version" (RR §10.6, L429).
- "Two independent annotators; a glaciologist adjudicates disagreements above a set IoU threshold; agreement reported" (PP Table 3.3, L502); "each outline will record the guideline version used" (PP §3.3.2, L508).
- Annotation records hold the annotator code, guideline version, condition flags and whether the outline was adjudicated (RR §13, L533).
- Inter-annotator IoU is the "Practical ceiling on demonstrable accuracy" (PP Table 3.6, L638).
- Phase 3 exit criterion: "Inter-annotator agreement reported; data dictionary complete" (RR §16, L776; PP Table 7.1, L1051).
- The IoU threshold that triggers adjudication is Not specified in the project documents.

### 7.2 Structured expert judgement

"Individual estimates recorded before group discussion" (PP Table 3.3, L503); experts rate attributes and rank lakes "without seeing ICIMOD's ranks or any model output" (PP §3.3.2, L510).

### 7.3 Community survey (conditional on ethics approval)

Quality control:

- [R] "enumerator training, a pilot of 15–20 households outside the sample, back-translation of the questionnaire, built-in range and skip checks, daily data review, and re-interviews of 10% of households" (RR §10.6, L430).
- PP: "Pilot with 15–20 households outside the sample; back-translation; range and skip checks; 10% re-interviews" (PP Table 3.3, L505). Enumerators are trained not to offer hazard predictions (PP §3.9, L660).

Sample size:

- [A] "ICIMOD (2019) puts about 6,000 households at risk below Tsho Rolpa." (RR §10.2, L402)
- n₀ = 1.96² × 0.5 × 0.5 / 0.05² ≈ 384; after the finite-population correction n = n₀ / (1 + (n₀ − 1) / N) ≈ 361 with N = 6,000, for a proportion at ±5% and 95% confidence (RR §10.2, L402-406; PP §3.3.2, L514).
- Design effect 1.5 for cluster sampling: RR says it "raises this to about 540" (RR §10.2, L402); PP says it "would widen the margin for a sample of 360 to about ±6%" (PP §3.3.2, L514).
- Target: [R] "Start with 360 and report the achieved margin honestly" (RR §10.2, L402); "We will therefore target 360 households and report the margin actually achieved rather than claim ±5%" (PP §3.3.2, L514).
- Stratified by settlement and height above the river (RR §10.1, L397; PP Table 3.3, L505); sampling frame "compiled from ward records in consultation with local officials" (PP §3.3.2, L514).
- Publication: no cell with fewer than five respondents is published, checked by an "Automated suppression check" (RR §10.4, L418; PP §3.9, L658; PP §4.3 NFR-06, L716).
- ⚠ Discrepancy (to be resolved in DECISIONS.md): **aggregation level of published survey results.** RR: "Publish only settlement- or ward-level aggregates" (RR §10.4, L418). PP: "only settlement-level aggregates with at least five respondents per cell will be published" (PP §3.9, L658). See SCIENTIFIC_METHODS.md §10.6.

### 7.4 Key-informant interviews (conditional)

"A second researcher reviews the coding" (PP Table 3.3, L506); transcripts are anonymised (RR §10.1, L398).

## 8. Gate calendar and exit criteria

RR §16 (L751-780) and PP §7 (L1016-1061) give the same dates. MB gives no calendar dates: milestones M0–M7 are worked through "sequentially" (MB §9, L408), and after Milestone 0 is verified, work stops until approval is given to move to the next milestone (MB §12, L605-614). How the RR and PP phases map to MB milestones is Not specified in the project documents.

| Phase or milestone | Dates (RR §16; PP §7.2) | Exit criterion, RR §16 (L772-780) | Exit criterion, PP Table 7.1 (L1047-1056) |
| --- | --- | --- | --- |
| 1 Research and feasibility | 2 Dec 2026 to 8 Jan 2027 | "Pilot lake and scope confirmed by reviewers" | "Pilot lake and scope confirmed by the supervisor" |
| 2 Technical architecture | 11 Jan to 5 Feb 2027 | "Architecture review passed" | "Architecture review passed" |
| 3 Dataset development | 25 Jan to 28 May 2027 | "Inter-annotator agreement reported; data dictionary complete" | "Inter-annotator agreement reported; data dictionary complete" |
| Fieldwork (pre-monsoon) | 15 Mar to 15 May 2027 | None listed | "Quality-control checks passed" |
| 4 ML development | 1 Mar to 30 Jul 2027 | "Module A gate met; Module C gate decided either way" | "Gate A met; Gate C decided either way" |
| 5 Geospatial platform | 15 Feb to 25 Jun 2027 | "All ten interactions work on an ordinary laptop" | "Explorer interactions work on an ordinary laptop" |
| 6 Application integration | 1 Jun to 27 Aug 2027 | "A pipeline run appears in the UI with provenance visible" | "A pipeline run appears in the interface with its provenance visible" |
| 7 Validation and documentation | 2 Aug to 15 Oct 2027 | "External review by a glaciologist; limitations shown in the product" | "External review by a glaciologist" |
| Milestone | 8 Jan 2027 | "Gate: report approved" (RR L761) | "Scope confirmed" (PP Figure 7.1, L1035) |
| Ethics approval (target) | 1 Mar 2027 | RR L762 | PP L1057 |
| Gate A | 14 May 2027 | RR L763 | PP L1058 |
| MVP demonstration | 2 Jul 2027 | RR L764 | PP L1059 |
| Gate C | 30 Jul 2027 | RR L765 | PP L1060 |
| Final demonstration and paper draft | 15 Oct 2027 | RR L766 ("validated release and paper draft", RR L28) | PP L1061 ("validated release", PP Table 6.1, L996) |

⚠ Discrepancy (to be resolved in DECISIONS.md): **phase exit criteria and milestone naming.** The dates agree, but: the 8 January 2027 milestone is "Gate: report approved" in RR and "Scope confirmed" in PP; phase 1 is confirmed "by reviewers" (RR) or "by the supervisor" (PP); RR's phase 4 deliverables include "Module D baselines" (RR L777) and PP's do not (PP L1053); the phase 5 exit is "All ten interactions" (RR) against "Explorer interactions" (PP); RR's phase 7 exit adds "limitations shown in the product"; only PP gives a fieldwork exit criterion; and the phase 6 page list says "Risk (expert assessments first)" in RR (L779) and "Assessments" in PP (L1055).

Planning assumptions: [A] "Dates assume three to four students at 15–20 hours a week and ethics approval by March 2027." (RR §16, L726); PP adds that the schedule "has not been checked against the college's submission deadlines" (PP §7.3, L1065). The MVP demonstration needs only Modules A, B and E; Modules C and D (RR) or the susceptibility experiment and survey (PP) can slip without delaying it (RR §16, L770; PP §6.1, L990).

## 9. Software acceptance criteria per milestone (MB §9)

Copied from MB §9 (L406-516). MB gives explicit acceptance criteria only for M0, M1 and M2; for M3 to M7 it gives an implementation list and no explicit acceptance criteria.

| Milestone | MB implementation list | MB acceptance criteria |
| --- | --- | --- |
| M0 Project foundation (L410-432) | Repository structure; frontend application; backend application; PostgreSQL/PostGIS Docker setup; database migrations; health-check endpoints; environment configuration; logging; testing framework; README; architecture documentation; scientific data policy | Docker Compose starts the required services. Frontend loads. Backend responds to health checks. Backend connects to PostGIS. Database migrations work. Automated smoke tests pass. |
| M1 Geospatial foundation (L434-449) | Lake schema; study-area geometry; lake API endpoints; Mapbox integration; functional map; 2D and 3D terrain; initial lake selection | Actual lake geometries can be loaded and displayed. Selecting a lake opens its profile. Map layers can be toggled. No fabricated scientific values appear. |
| M2 Satellite data pipeline (L451-467) | Scene discovery; Landsat and Sentinel-2 metadata ingestion; cloud and shadow masking; NDWI/MNDWI; Otsu thresholding; initial water classification; raster and polygon output; processing metadata | A real scene can be processed. Resulting water boundaries can be visualised. Processing metadata is stored. Failures and missing data are reported clearly. |
| M3 Reference dataset and ML (L469-479) | Annotation format; annotation ingestion; Random Forest training; model versioning; leave-one-lake-out validation; metrics and evaluation reports. "Do not fabricate annotations. Build the annotation workflow and begin with a small manually verified pilot dataset." | No explicit acceptance criteria in MB beyond the implementation list. |
| M4 Historical lake intelligence (L481-490) | Historical observation records; area calculation; uncertainty; Theil–Sen trend; Mann–Kendall test; change-point analysis; historical charts | No explicit acceptance criteria in MB beyond the implementation list. |
| M5 Exposure platform (L492-499) | Published scenario ingestion; infrastructure datasets; spatial overlays; exposure calculations; scenario provenance | No explicit acceptance criteria in MB beyond the implementation list. |
| M6 Experimental susceptibility (L501-505) | "Implement only after the core data pipeline is working. Use the methodology and validation gates from the research report." | No explicit acceptance criteria in MB beyond this instruction; the scientific gate is Gate C (§5). |
| M7 Integration and final validation (L507-516) | Full frontend/backend integration; scientific validation; security review; performance review; documentation; deployment configuration; final demonstration | No explicit acceptance criteria in MB beyond the implementation list. |

Process rules from MB: "Test each feature before proceeding" and "Fix failing tests before starting dependent work" (MB §11, L563-564); after Milestone 0 is verified, stop, report and "Wait for approval before moving to the next milestone" (MB §12, L605-614).

Related platform-level criteria in PP, not assigned to MB milestones in the documents: all "Must" functional requirements pass acceptance tests (PP §1.5 SO7, L227; PP Table 3.6, L646); and the verification methods for the scientific-integrity requirements: an "API test rejecting mixed responses" and a "wording checklist before each release" (NFR-01, L711), a "Re-run of a sample lake before each release" (NFR-02, L712), a "Code-review rule; dependency check on analysis modules" for terrain separation (NFR-03, L713), and an "Automated suppression check" for community data (NFR-06, L716).

## 10. Results register

One row per gate and hypothesis, followed by the other pre-specified checks. Every status is "Not evaluated": no imagery has been processed, no reference data exist and no model has been trained. A status may change only when evidence exists, and the evidence column must then cite the evaluation report, dataset version, model version and code commit (targets stay targets "until testing confirms them", MB §5, L199; results regenerable "from its recorded code commit and dataset versions", PP §4.3 NFR-02, L712; model versioning and "Metrics and evaluation reports", MB §9, L475-477; model cards, PP §4.7, L867).

| Item | Target (as pre-specified) | Status | Evidence |
| --- | --- | --- | --- |
| Gate A: Module A go/no-go (planned 14 May 2027) | Median IoU ≥ 0.85 and median area error ≤ 5% (PP: median absolute area error; ⚠ see §3.6) on clear post-monsoon scenes of lakes larger than 0.1 km², under leave-one-lake-out validation (RR §9, L351; PP §3.5.1, L562; MB §5, L199) | Not evaluated | None yet |
| H1a | Random Forest with DEM-modelled illumination has higher IoU than per-scene Otsu thresholding on held-out lakes, with the largest gain on shadowed scenes; paired Wilcoxon signed-rank test on per-lake median IoU with a bootstrap interval (RR §11, L439; PP L203, L648) | Not evaluated | None yet |
| H1b | Area error larger for partly frozen and shadowed observations than for clear ones; mixed-effects model with lake as a random effect (RR §11, L439; PP L203, L648) | Not evaluated | None yet |
| H2 | Each documented drainage (Langmale 2017, Ngole 2024, Purepu 2023 and 2025) flagged in the first clear post-event scene; fewer than one false flag per ten lake-years at lakes with no reported event (RR §11, L440; PP L204, L640-641) | Not evaluated | None yet |
| Gate C: Module C go/no-go (planned 30 July 2027) | ⚠ RR: beats logistic regression and the rule baseline on PR-AUC under spatial cross-validation with non-overlapping bootstrap intervals (RR §9, L370). PP: beats the prevalence and rule-based baselines, and tree models also beat logistic regression, in the same way (PP §3.5.3, L586) | Not evaluated | None yet |
| H3a | Gradient boosting exceeds logistic regression on PR-AUC for expert emulation, under leave-basin-out (RR) or spatially blocked (PP) validation ⚠ (RR §11, L441; PP L205) | Not evaluated | None yet |
| H3b | ⚠ RR: event discrimination scores lower PR-AUC than expert emulation. PP: event-based discrimination shows less gain in PR-AUC over its prevalence baseline than expert emulation, with ROC-AUC as a secondary check (RR §11, L441; PP L205, L648) | Not evaluated | None yet |
| H4 | Built-up surface inside the published Tsho Rolpa footprints grew faster than in the rest of Dolakha district over 2000–2020 (RR) or 2000–2018 (PP) ⚠; growth ratios with bootstrap over settlements (RR §11, L442; PP L206) | Not evaluated | None yet |
| H5 (conditional on ethics approval) | Households lower above the river, and those with past evacuation experience, more often identify the official warning signal (RR) or an official warning channel (PP) correctly ⚠; logistic regression with settlement random effects (RR §11, L443; PP L207) | Not evaluated | None yet |
| Reference set volume and agreement | About 600 lake-dates (floor 400) across at least 30 lakes; inter-annotator IoU reported (RR §10.1, L394; RR §20.2, L884; PP L221, L502) | Not evaluated | None yet |
| Area-uncertainty interval coverage and confidence check | Coverage of reference areas by stated intervals; whether low-confidence observations have larger errors; no numeric target specified (PP §3.5.1, L560; PP Table 3.6, L637) | Not evaluated | None yet |
| External comparison with GLO | Agreement with GLO outlines quantified; no numeric target specified (RR §9, L350; PP L223) | Not evaluated | None yet |
| Agreement with published area series | Difference from published values relative to combined uncertainty, per lake and epoch; no numeric target specified (PP Table 3.6, L639) | Not evaluated | None yet |
| Lowering sensitivity test or positive control | Tsho Rolpa 2000 and Imja 2016 lowerings; role disputed ⚠ (RR §9, L357; PP §3.5.2, L570); no numeric target specified | Not evaluated | None yet |
| U-Net condition | Random Forest misses the Module A bar on ice or shadow cases and several hundred annotated chips exist (RR §9, L351; PP §3.5.1, L558) | Not evaluated | None yet |
| Module D case-study plausibility (unscheduled, deferred) | Case-study plausibility only (RR §9, L341) | Not evaluated | None yet |
| Module E positional and attribute accuracy | GNSS accuracy and agreement on the 10% re-measured assets, per asset type; no numeric target specified (RR §9, L342; PP Table 3.6, L645) | Not evaluated | None yet |
| Survey achieved margin (conditional) | ±5% at 95% confidence needs about 361 households under simple random sampling (about 540 with a design effect of 1.5, RR); target 360 and report the achieved margin (RR §10.2, L402; PP §3.3.2, L514) | Not evaluated | None yet |

## Appendix: discrepancies raised in this document

Each is marked in the text with "⚠ Discrepancy (to be resolved in DECISIONS.md)".

1. RQ1 lake set (§2, RQ1; also SCIENTIFIC_METHODS.md §2.1).
2. H3a validation scheme (§2, RQ3; also SCIENTIFIC_METHODS.md §7.5).
3. H3b metric (§2, RQ3).
4. RQ4 question and H4 period (§2, RQ4; also SCIENTIFIC_METHODS.md §9.3).
5. RQ5 outcome variable (§2, RQ5).
6. Gate A area-error statistic (§3.6).
7. Positive controls for change detection (§4.3; also SCIENTIFIC_METHODS.md §6.6).
8. Gate C definition (§5; also SCIENTIFIC_METHODS.md §7.9).
9. Phase exit criteria and milestone naming (§8).
10. Aggregation level of published survey results (§7.3; also SCIENTIFIC_METHODS.md §10.6).
