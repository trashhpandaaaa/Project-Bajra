# Project Bajra Data Policy

This policy sets the rules for everything Project Bajra stores, shows or publishes. It covers information classes, provenance, quality status, licences, the risk vocabulary and wording. SCIENTIFIC_METHODS.md (§3) and VALIDATION_PLAN.md refer to it for these rules.

**Status:** Draft by SI for the Iteration 0 sign-off on Wednesday 30 December 2026. It becomes binding for Track 1 once the four members have signed §13. Drafted Monday 14 December 2026.

**Sources:**

- RR = [Phase 1 research report](reports/phase1-research-report.md).
- PP = [academic proposal](proposals/academic-proposal.md).
- CP = [DSML course proposal](proposals/dsml-course-proposal.docx).
- SM = [SCIENTIFIC_METHODS.md](SCIENTIFIC_METHODS.md).
- MB = [master brief](MASTER_BRIEF.md), the master development instruction.
- D-nn = an entry in [DECISIONS.md](DECISIONS.md).

## 1. Scope

This policy applies to:

- every record in the results store;
- every map layer, chart and table in the dashboard;
- every generated report and figure;
- the README, model cards and dataset cards;
- every data release.

Track 2 adds the API, exposure layers and community data. The rules here carry over to it unchanged.

## 2. Information classes

Every record, map layer and chart carries exactly one information class. The class is stored with the data and shown in the interface (RR "Information classes", L62; PP §3.3.3, L518; MB §5, L154-164).

| Stored value (RR §13, L546-548) | Label shown | Meaning (PP Table 3.4, L524-530) | Track 1 examples |
| --- | --- | --- | --- |
| `observed` | Observed | Measured directly in the field | None (no fieldwork, CP §5) |
| `remote_sensing_derived` | Remote-sensing derived | Derived from satellite or airborne imagery by a documented method | Detector outlines and areas; reference outlines; GLO outlines; DEM-derived slope and hillshade |
| `simulated` | Simulated | Output of a physical flood model under stated assumptions | None (CP excludes flood simulation) |
| `predicted` | Predicted | Output of a machine-learning model | Susceptibility scores and their SHAP values |
| `expert_assessment` | Expert assessment | Judgement by qualified specialists | ICIMOD's 2020 ranks of potentially dangerous lakes |
| `community_reported` | Community-reported | Information provided by residents | None (no surveys, CP §13) |
| `demo` | Demo | Synthetic data for demonstrations and tests | Golden test rasters; any demonstration seed data |

Rules:

1. A record, map layer or chart has exactly one class. A page may show charts of different classes side by side, each with its own badge. A single chart never mixes classes.
2. A statistic takes the class of the data it is computed from. For example, a trend in remote-sensing derived areas is itself remote-sensing derived.
3. A validation metric (IoU, PR-AUC and the like) takes the class of the output it validates. IoU of detector outlines is remote-sensing derived; the PR-AUC of a susceptibility model is predicted.
4. Expert assessments are never mixed with model scores (RR §13, L532). Label types are never merged into one target column (RR §8.4, L330).
5. Demo data never appear on the same page as any other class (§11).
6. Track 1 check: a unit test asserts that the data behind each dashboard chart carry exactly one class. It stands in for the API test that PP NFR-01 requires in Track 2 (PP §4.3, L711).

## 3. Classes of Track 1 data

| Data | Class | Notes |
| --- | --- | --- |
| Detector outlines and areas, from every method including the baselines | `remote_sensing_derived` | The default class in RR §13 (L564) |
| Reference (annotated) outlines | `remote_sensing_derived` | The annotation record notes that they are expert-drawn (SM §10.1). That is not a separate class |
| GLO outlines | `remote_sensing_derived` | Source: Rawlins et al. (2026) |
| Published lake areas | Depends on the source's method: image-based values are `remote_sensing_derived`, field surveys are `observed` | Each value is stored with its own source |
| Trends, change points and sudden-loss flags | `remote_sensing_derived` | Rule 2 in §2 |
| ICIMOD 2020 ranks | `expert_assessment` | Shown only as ICIMOD's category, with the citation |
| Susceptibility scores and SHAP values | `predicted` | Research Lab only (D-14) |
| Drainage events | The class that matches how the source established the event: a field report gives `observed`, image analysis gives `remote_sensing_derived` | Stored with event type, source lake, source and confidence, "so that 'GLOF' is never applied loosely" (RR §2, L141) |
| Synthetic test rasters and demo seeds | `demo` | Never enter the results store (§11) |

SM §3 leaves three points open for this policy. None of them arises in Track 1, so each is recorded with a proposal for Track 2:

- **Key-informant interviews.** RR and PP class them "Community-reported and expert" (RR L398; PP L506), but each record may carry only one class. Proposal: a statement by a resident is `community_reported`; a statement by an official or specialist speaking in a professional capacity is `expert_assessment`.
- **The Module D anomaly layer.** RR labels it only "Derived" (RR §14.2, L626). Anomalies computed from satellite products would be `remote_sensing_derived`. Reanalysis data such as ERA5-Land fit none of the seven classes cleanly. Decide when Module D is scheduled.
- **The HAND screening envelope.** Its class is decided together with its scope (SM 14, deferred). It must not be called `simulated` unless it comes from a flood model.

## 4. Provenance

Every scientific output keeps its source, acquisition or observation date, processing method, processing version, spatial resolution, quality flags, and uncertainty where applicable (MB §5, L168-175). In the results store, these fields live in the tables RR §13 defines (L522-541). Track 1 keeps those table names in GeoParquet (roadmap Iteration 1, ADR-0001).

| Field | What it holds | Where it lives |
| --- | --- | --- |
| Source | Citation and dataset origin: title, authors, year, DOI, URL, licence, access date | `source` |
| Dataset version | Name, version and checksum of every input dataset | `dataset_version` |
| Observation date | The satellite acquisition date, or the date a published value refers to | `scene.acquired_at`; `lake_observation.observed_on` |
| Method and processing version | Method name (for example `otsu_v1` or `rf_v1`), model version, code commit and package version | `lake_observation.method`, `model_version_id`, `provenance` |
| Spatial resolution | Pixel size of the inputs used | `provenance` |
| Quality flags | Clear, shadow and ice fractions; QA status | `lake_observation` |
| Uncertainty | Area uncertainty; confidence score; interval bounds for scores | `lake_observation`; `susceptibility_score` |
| Inputs and parameters | Input files with checksums, and the parameters of the run | `provenance` |

Rules:

1. A number without provenance is not shown, reported or released.
2. Report tables and figures are generated from the results store by code. Numbers are never typed into a report by hand.
3. Every input file is registered with its name, version and checksum (PP §3.4, L546). Downloads also record their licence, URL or DOI, and access date.
4. Cached image chips are checked against their recorded checksums before use.
5. Any published result can be regenerated from its recorded code commit and dataset versions (PP §4.3 NFR-02, L712).
6. Values marked [P] in RR are checked against the primary source before reuse (RR Appendix A, L1037).

## 5. Quality status and what is shown

Every lake observation has one QA status: `auto`, `needs_review`, `reviewed`, `rejected` or `published` (RR §13, L549).

- QA rules give each new observation an initial status. Low-confidence observations go to the review queue (`needs_review`) for a team member to inspect (PP §3.4, L544; RR §12, L511-516). The thresholds are set in Iteration 4 (SM §5.9) and registered before any history is computed (PREREGISTRATION amendment v1.2).
- The public pages of the dashboard (overview, lake profile, map) show only `published` observations. RR §12 sets the same rule for the API.
- An observation from the review queue is published only after a member has reviewed it. The reviewer's code is recorded.
- `rejected` observations appear only on the review page.
- A sudden-loss flag is a prompt for manual review, never an alert (RR §9, L357; PP §3.5.2, L570; MB §5, L211).

## 6. Uncertainty and how results are shown

1. Every area is shown with its uncertainty and its class badge. Every chart legend names the class and the source (PP §4.9, L910).
2. Flagged observations (shadow, ice, turbid, cloud edge) look different from reference observations. Trends use the reference observations, with the full series shown beside them (PP §3.5.2, L566).
3. A target is always labelled as a target. It is never shown as a result before testing confirms it (MB §5, L199).
4. A gate or hypothesis is shown with its first registered result. Anything computed after a change is labelled post hoc (PREREGISTRATION §2.4).
5. Simplified geometries are for display only, never for measurement (PP §3.6, L608).
6. No calculation reads display terrain. The Track 1 3D view, if built, is for display only (RR §7, L279; PP §4.3 NFR-03, L713).
7. Colour carries meaning only, palettes are colour-blind-safe, and every control can be used from the keyboard (PP §4.9, L910).

## 7. Sources and licences

The licence of each source is recorded in the source register before anything derived from it is released. Where the project documents do not record a licence, it is checked at download.

| Source | Licence, as the documents record it | What it requires of us | Recorded in |
| --- | --- | --- | --- |
| Sentinel-2 Level-2A (ESA Copernicus) | Free, including commercial use, with attribution | Attribution, worded as the Copernicus terms require. Copy the wording from the terms at download | RR §19.2, L848; CP §13 |
| Copernicus DEM GLO-30 | Free worldwide licence with attribution | As above | RR §7, L268; RR §19.2, L848 |
| Landsat 5, 7, 8 and 9, Collection 2 Level-2 (USGS) | US public domain | Cite the USGS dataset DOIs (CP references [33]–[35]) | RR §19.2, L849; CP §13 |
| Google Earth Engine | Noncommercial tiers; commercial use needs a paid licence | Use only for noncommercial research. Each member confirms the project qualifies (PP Appendix A item 13, L1305) | RR §19.2, L846; CP §8, §13 |
| Glacial Lake Observatory outlines (Zenodo, doi:10.5281/zenodo.17802333) | CC BY 4.0, confirmed at download of v1.02 | Cite the dataset and Rawlins et al. (2026) | RR §8.2, L303; CP Table 4, §13; [data/README.md](../data/README.md) |
| Cloud Score+ (Google) | Not recorded | Check at first use | CP Table 4 |
| ICIMOD 2020 inventory (doi:10.53055/ICIMOD.773) | Report: not recorded. Its two datasets, the lake outlines (doi:10.26066/RDS.1971946) and the potentially dangerous lakes (doi:10.26066/RDS.1971950): CC BY 4.0 on their record pages, checked 14 December 2026; not yet downloaded | Cite the report (CP §13) and each dataset as its record asks | CP Table 4, §8; [data/README.md](../data/README.md) |
| HMA GLOF database (Zenodo, doi:10.5281/zenodo.7271187) | Conflicting at download of v1.3.0: CC0 1.0 on the Zenodo record and in its LICENSE file, CC BY 4.0 in its README | Treat as CC BY 4.0 until the authors clarify: cite Shrestha et al. (2023) | CP Table 4; [data/README.md](../data/README.md) |
| Randolph Glacier Inventory 7.0 (NSIDC, doi:10.5067/f6jmovy5navz) | Not recorded | Cite the RGI Consortium (2023). Check at download | CP Table 4 |
| Published lake areas (ICIMOD, 2011; Kayastha and Maskey, 2024; Haritashya et al., 2018) | Kayastha and Maskey: CC BY 4.0. Haritashya et al.: CC BY 4.0. ICIMOD (2011): reproduction for educational or non-profit purposes with acknowledgement; no commercial use without written permission | Each value cites its source. Check before any commercial use of the ICIMOD (2011) values | CP Table 4; [data/README.md](../data/README.md) |

Sources for Track 2, recorded now because they constrain later choices (RR §19.2, L846-854):

| Source | Licence | Consequence |
| --- | --- | --- |
| OpenStreetMap | ODbL, share-alike for derived databases | Derived asset databases stay open |
| GHSL | CC BY 4.0 | Usable with attribution |
| FABDEM | Listed as non-commercial in mirrors | Not used for anything that may become commercial |
| ICIMOD 2026 Rasuwa synthesis | CC BY-NC-ND 4.0 | Cite it; never repackage it |
| Mapbox GL JS and tiles | Proprietary; 50,000 free web map loads a month, then billed | Budget per deployment |
| Tsho Rolpa 2019 UAV DEM and bathymetry (NERC) | Not confirmed (RR Appendix B, L1196) | Confirm before use |

Rules:

1. A source with no recorded licence may be explored, but nothing derived from it is released until its licence is recorded.
2. Attribution text is copied from the licence or the provider's terms, never paraphrased from memory.
3. Earth Engine is used only for noncommercial research. Commercial work in Track 2 runs on open STAC data or under a paid licence (RR §19.2, L846).

## 8. Risk vocabulary

This section settles SM discrepancy 1. RR and PP agree on susceptibility, exposure and vulnerability. They differ on hazard and risk, and PP has no entry for anomaly (SM §1.5).

| Term | Definition adopted | Source | What Project Bajra may say | Used in Track 1 |
| --- | --- | --- | --- | --- |
| Susceptibility | "A relative measure of the likelihood (or probability) that a hazard will occur or initiate from a given site, based on intrinsic properties and dynamic characteristics of that site." The site is a lake. No time window or magnitude is implied | GAPHAZ (2017), as quoted in RR L51 | "Lake X ranks in the top 10% of the 3,624 lakes in ICIMOD's 2020 inventory under model M", shown only in the Research Lab with the model's Gate C outcome beside it (PP L175; D-14) | Research Lab only |
| Hazard | A function of the probability that an event occurs and its intensity (GAPHAZ: Hazard = f(probability, intensity)). GAPHAZ places forecasting and early warning outside hazard assessment | GAPHAZ (2017), as in RR L52 | "In published scenario S, the modelled flood reaches settlement V". Add "at depth d" only where the published source gives the depth there | No |
| Exposure | "The situation of people, infrastructure, housing, production capacities and other tangible human assets located in hazard-prone areas" | UNDRR (2017); RR L53; PP L177 | Counts of assets inside a named, published scenario footprint | No |
| Vulnerability | "The conditions determined by physical, social, economic and environmental factors or processes which increase the susceptibility of an individual, a community, assets or systems to the impacts of hazards" | UNDRR (2017); RR L54; PP L178 | Not modelled | No |
| Risk | "The potential loss of life, injury or damaged assets in a given period, determined probabilistically from hazard, exposure, vulnerability and capacity" | UNDRR (2017) "Disaster risk", as in PP L179 | Not computed | No |
| Anomaly | An observation outside a stated statistical baseline | RR L56 | "Unusual against the 1991–2020 baseline", never "trigger detected" | No (Module D is deferred) |

Why these choices:

- GAPHAZ is the field's own guidance, and CP cites it for susceptibility (CP §13, reference [3]). Its definition of hazard keeps forecasting and early warning outside the term.
- For risk, UNDRR's definition is adopted because exposure and vulnerability already come from UNDRR, so the three fit together. Risk is not computed either way.
- The depth clause reconciles RR, which allows "at depth d" (RR L52), with PP, which drops it (PP L176).

Rules:

1. UNDRR also uses "susceptibility" inside its definition of vulnerability. Project Bajra uses the word only for lakes (RR L58; PP L181).
2. No page, layer, chart or score is called "risk", "danger" or "hazard level". Susceptibility results appear only on the Research Lab page (D-14).

## 9. Wording

### 9.1 Required statements

- Every dashboard page shows this banner: "Project Bajra is not an early-warning system and does not forecast when a lake will burst. Warnings in Nepal are issued by the Department of Hydrology and Meteorology (DHM)." The first sentence is PP's (PP Abstract, L43). The second reflects RR: DHM "holds that mandate" (RR §3, L161).
- Every result states its information class and source.
- In Track 2, every scenario layer is labelled "Simulated scenario, not a forecast" (PP §3.6, L618; PP FR-10, L695).

### 9.2 What not to write, and what to write instead

SM §1.4 lists the claims Project Bajra must never make, with their sources. This table turns them into wording.

| Do not write | Write instead | Source |
| --- | --- | --- |
| "predicts GLOFs", "forecasts outbursts", "will burst" | "maps lake area and its change, with stated uncertainty" | RR §4, L183; MB §1, L34 |
| "early warning", "alert", "warning issued", "notification" | The banner in §9.1 | RR §3, L161; PP §1.6, L236 |
| "outburst probability", "chance of a GLOF" | "relative susceptibility ranking among inventoried lakes under model M (Research Lab)" | RR §19.3, L858; PP §3.5.3, L586 |
| "dangerous lake", "danger level", "high-risk lake" | "ranked potentially dangerous by ICIMOD (Bajracharya et al., 2020)", as an expert assessment | PP §4.9, L912 |
| "trigger detected", "elevated GLOF risk this week" | "unusual against the 1991–2020 baseline" | RR L56; PP §4.9, L912 |
| "GLOF detected" or "outburst detected", for a sudden-loss flag | "candidate sudden area loss, awaiting manual review" | MB §5, L211; PP §3.5.2, L570 |
| "safe lake", "stable lake", "no risk" | "no outburst is recorded at this lake in [source]" | MB §5, L227; RR §9, L362 |
| "the lake is growing, so it is more likely to burst" | "Lake area changed by X ± Y km² between [year] and [year] (remote-sensing derived)" | PP §4.9, L912; RR §1.6, L109 |
| "X causes the score", for a SHAP result | "the model's scores depend most on X (SHAP). This describes the model, not physical causes" | RR §9, L369; PP §3.5.3, L584 |
| "the first AI system for Himalayan glacial lakes", "Nepal's first lake inventory" | Describe what is new: per-scene areas with stated uncertainty, validated on held-out lakes | RR §4, L182-184 |
| "GLOFs are becoming more frequent" (or less frequent) | "Studies disagree: Veh et al. (2019) find no trend, while Zhang et al. (2023) find rising frequency since 1980" | RR §8.1, L297 |
| A target stated as a result ("achieves IoU 0.85") | "target: median IoU ≥ 0.85", until the gate has been evaluated | MB §5, L199 |
| "will be damaged", "at risk", for an asset in a footprint (Track 2) | "inside the footprint of published scenario S" | MB §5, L237 |

### 9.3 The wording test

A CI test, added in Iteration 1, scans the dashboard text, report templates, model cards and dataset cards for these phrases, ignoring case:

- "early warning", "early-warning", "alert", "warning issued";
- "forecast", "predicts GLOF", "will burst", "outburst probability", "probability of outburst";
- "danger level", "dangerous lake", "high-risk", "trigger detected", "GLOF risk", "risk this week";
- "safe lake", "first AI", "first lake inventory".

Exceptions:

- The exact banner sentence of §9.1 and the label "Simulated scenario, not a forecast".
- ICIMOD's category "potentially dangerous" when it is cited as an expert assessment.
- This policy and SCIENTIFIC_METHODS §1.4, which quote the phrases as examples.

Before each release, a member also reads every page against §9.2. That is the "wording checklist" of PP NFR-01 (PP §4.3, L711).

## 10. What Project Bajra releases (D-18)

- **Code:** an OSI-approved licence (Apache-2.0 or MIT), chosen after the college's intellectual-property and publication policy has been checked (PP Appendix A item 14, L1306).
- **Derived outlines and the annotation set:** CC BY 4.0 with Copernicus attribution (RR §18, L824), subject to the same check.
- **Each data release:** a version, a dataset card and a DOI. The v1.0 release is deposited on Zenodo (roadmap Iteration 5).
- **Anything derived from OpenStreetMap** (Track 2): ODbL (RR §18, L824).

## 11. Demo and test data

- Demo data carry the `demo` class and come from a separate seed script. They never appear in a view with any other class (RR L62; RR §13, L577; PP NFR-01, L711).
- A view that shows demo data shows a "Demo data" banner.
- Synthetic test rasters ("golden" rasters) live with the tests and never enter the results store.
- No placeholder value may look like a result. A wireframe or mock-up marks its numbers as placeholders (PP Figure 4.5, L914).

## 12. Personal data

- Track 1 uses no personal data: no surveys, no interviews, and imagery of 10–30 m that cannot identify people (CP §13).
- Annotation records carry annotator codes (A1–A4), not names (RR §13, L533). The key from codes to names is kept outside the repository.
- In Track 2, community data follow RR and PP: survey microdata live in a restricted store the API cannot reach, and no cell with fewer than five respondents is published (RR §10.4, L418; PP §3.9, L658; MB §8, L404).

## 13. Changes and sign-off

The policy is changed through a reviewed pull request, together with an entry in DECISIONS.md that gives the reason.

| Role | Name | Date signed |
| --- | --- | --- |
| DE: data engineering lead | | |
| AN: annotation and analysis lead | | |
| ML: machine learning lead | | |
| SI: susceptibility and integration lead | | |
