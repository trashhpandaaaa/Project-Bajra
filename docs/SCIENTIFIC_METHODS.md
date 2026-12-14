# Project Bajra Scientific Methods

This document specifies the scientific methods Project Bajra plans to use for lake detection (Module A), lake-area change analysis (Module B), experimental susceptibility research (Module C), description of environmental conditions (Module D) and downstream exposure (Module E), together with the study areas, the terrain and information-class rules these methods depend on, and the original data the project plans to collect. It compiles what the project's research report, academic proposal and master development instruction say, with a citation for every number, dataset, threshold, date and licence. Where the documents are silent the text says "Not specified in the project documents"; where they disagree, each version is given with its citation and the point is left for DECISIONS.md. Validation designs, gates and hypothesis tests are in VALIDATION_PLAN.md, and the binding rules on information classes and provenance are in DATA_POLICY.md.

**Status:** Specification; nothing in this document has been implemented or validated yet (Milestone 0, December 2026). PP records that, when it was drafted, no imagery had been processed, no field data collected and no software written (PP §3.1, L408). Every performance figure below is a target, gate or plan, never a result.

**Sources:** RR = `docs/reports/phase1-research-report.md` (Phase 1 research and technical feasibility report, as of 2 December 2026); PP = `docs/proposals/academic-proposal.md` (formal academic project proposal, draft for supervisor review, December 2026); MB = `docs/MASTER_BRIEF.md` (Project Bajra master development instruction; it calls the proposal `GLOFGuard_Formal_Academic_Proposal.md`, which is PP). MB treats RR and PP as the authoritative project specifications (MB §2, L38-46) and says "Do not silently change scientific decisions." (MB §2, L60) and defines development milestones M0–M7 (MB §9, L406-516).

## Conventions

- **Citations.** "(RR §9, L344-351)" means section 9 of RR, lines 344–351 of the file. Unnumbered sections are cited by heading, for example (RR "Risk vocabulary", L47-58). PP and MB are cited by their own section numbers.
- **Evidence tags.** RR's tags are kept where they matter: [E] established, [R] recommendation, [A] assumption, [P] preliminary (RR, L5 and L38-45). Items tagged [P] come from news, agency pages, preprints or search summaries and must be checked against the primary source before reuse (RR Appendix A, L1037).
- **Gaps.** "Not specified in the project documents" means RR, PP and MB are all silent. Nothing has been filled in from other sources.
- **Disagreements.** "⚠ Discrepancy (to be resolved in DECISIONS.md)" marks a point on which RR, PP and MB differ. Each version is quoted with its citation; none is preferred here. All of them are listed in the appendix.
- **Standard definitions.** Formulas are labelled "standard definition" and attributed to the original paper that RR or PP cites.
- **Implementation status.** Each method carries a status tied to the MB milestones: M0 foundation; M1 geospatial foundation; M2 satellite data pipeline; M3 reference dataset, Random Forest and leave-one-lake-out validation; M4 historical lake change; M5 exposure; M6 experimental susceptibility; M7 integration and final validation (MB §9, L406-516). A milestone marked † is not named in MB §9; it is the closest MB §9 item and needs confirmation. Nothing beyond Milestone 0 has started.

## 1. Purpose, scope and what Project Bajra must never claim

### 1.1 Purpose

- MB defines Project Bajra as an interactive geospatial platform "that uses satellite imagery, remote sensing, machine learning and spatial analysis to monitor selected glacial lakes in Nepal, reconstruct historical lake-area changes, assess observation uncertainty, and visualise downstream exposure using published flood scenarios" (MB §1, L19). "The scientific contribution is uncertainty-aware lake-area reconstruction and honest spatial validation. The software platform supports this research." (MB §1, L32)
- PP's general objective: "To design, build and evaluate an open and reproducible geospatial platform that reconstructs uncertainty-aware histories of glacial lake area from satellite imagery, relates them to downstream exposure under published flood scenarios, and presents both through an interactive 3D web interface, using Tsho Rolpa as the pilot lake and Imja Tsho as the benchmark." (PP §1.4, L211)
- [R] RR judges the project "feasible and credible if it is built on observed lake change and published flood scenarios, and treats outburst prediction as a research question, not a product feature" (RR Executive summary, L9). [E] It names the project's real contributions as "per-scene lake histories with stated uncertainty, honest model validation, exposure that changes over time, and community preparedness" (RR Executive summary, L15).

### 1.2 Where Project Bajra fits

RR §3 "Where Project Bajra fits" (L159-163), all [R]:

- "Not as a warning system. DHM holds that mandate, and warning hardware at lakes has decayed without long-term maintenance." (L161)
- "As an independent, reproducible, satellite-based record of lake condition and downstream exposure that refreshes when new imagery arrives. It complements the ageing inventories and the GLOF Sanjeevani assessments." (L162)
- "As a transboundary observer: imagery shows the Tibetan lakes that drain into Nepal whether or not data sharing works." (L163)

PP agrees that mapping, event cataloguing and warning are done elsewhere, that warning is DHM's responsibility, and that Project Bajra "is meant to complement the systems above, not replace them" (PP §2.6, L321). PP's conceptual framework is "deliberately incomplete": Project Bajra "does not model hazard intensity itself, does not assess vulnerability and does not compute risk" (PP §2.9, L350).

### 1.3 Scope

- "Project Bajra is NOT an operational early-warning system. Never claim that it can predict the exact timing of a GLOF." (MB §1, L34)
- [R] "State the scope in the product itself: Project Bajra monitors lakes and downstream exposure, not every cryosphere hazard." (RR §1.6, L112). The 26 August 2026 Gyirong–Rasuwa disaster, which ICIMOD's preliminary synthesis calls "a cascading cryospheric geohazard rather than a conventional glacial lake outburst flood" ([P], RR §1.4, L97), began without a lake; cascades are a later research track (RR §20.1, L878).
- PP in scope: satellite analysis of Tsho Rolpa (pilot) and Imja Tsho (benchmark) for 1988–2026 from Landsat and Sentinel-2; at least 30 further lakes used only to train and validate the lake detector; the lakes whose documented drainage events test RQ2; downstream exposure along the Tsho Rolpa outburst path; and the susceptibility experiment over the lakes in ICIMOD's 2020 inventory (PP §1.6, L232).
- PP conditional items: the survey and key-informant interviews (ethics approval); susceptibility scores outside the Research Lab (Gate C); the event-based RQ3 design (enough matched cases); Imja Tsho exposure (published scenario files) (PP §1.6, L234).
- PP out of scope: "Early warning, alerts or notifications of any kind; forecasting the timing or probability of an outburst at a specific lake; dam-breach and hydraulic flood modelling ...; lake volume estimates beyond published bathymetric surveys; vulnerability and risk indices; cascading hazards that begin without a lake ...; radar (Sentinel-1) water mapping, deep-learning segmentation models such as U-Net, and slope-deformation analysis; user accounts; and analysis of lakes beyond those listed above." (PP §1.6, L236)
- The role of Lower Barun differs between the documents; see §2.1.

### 1.4 Claims Project Bajra must never make

| Claim or wording to avoid | Reason given in the documents | Source |
| --- | --- | --- |
| "The first AI system for Himalayan glacial lakes" | GLO and others already map lakes with deep learning | RR §4, L182; PP §2.8, L346 |
| "Predicts GLOFs", or any statement of when a specific lake will burst | No validated method forecasts the timing of a specific lake's outburst | RR §4, L183; PP §2.8, L346; MB §1, L34 |
| "Nepal's first lake inventory" | ICIMOD inventories date back to 2001 | RR §4, L184; PP §2.8, L346 |
| Early-warning system, alerts or notifications | Warning is DHM's mandate; alerts of any kind are out of scope | RR §3, L161; RR §19.3, L858; RR §21, L922; PP Abstract, L43; PP §1.6, L236; MB §7 "F. Experimental Risk Research", L365 |
| Site-specific "outburst probabilities" | Susceptibility scores, if ever shown, are a relative ranking | RR §19.3, L858; PP §3.5.3, L586 |
| Lake-area growth as an outburst predictor on its own | [E] Himalayan GLOFs have held at about 1.3 a year since the late 1980s while lakes expanded (Veh et al., 2019) | RR §1, L66; RR §1.6, L109; PP §1.1, L165 |
| A lake without recorded outbursts is safe | A lake that has not burst is not proven stable | MB §5, L227; RR §9, L362; PP §1.2, L189 |
| An asset inside a scenario footprint will be damaged | MB forbids this claim | MB §5, L237 |
| A susceptibility score as a flood forecast | The risk vocabulary separates relative susceptibility from forecasting | RR "How to read this report", L34; PP §1.1, L169 |
| "Trigger detected", "elevated GLOF risk this week", "danger level" | Anomalies are described against a stated baseline, never as triggers | RR "Risk vocabulary", L56; RR §9, L377; PP §4.9, L912 |
| A published or experimental flood scenario as a forecast | Scenario layers carry "Simulated scenario, not a forecast" | RR §14.3, L639; PP §3.6, L618; PP §4.2 FR-10, L695 |
| SHAP attributions as physical causes | SHAP explains a model's output, not physical causation | RR §9, L369; PP §2.5, L300; PP §3.5.3, L584 |
| Success at expert emulation as ability to anticipate outbursts | Expert-emulation labels are partly circular | PP §1.7, L244; PP §3.5.3, L578 |
| A trend in Himalayan GLOF frequency | Inventories disagree (Veh et al., 2019: no trend; Zhang et al., 2023: rising frequency since 1980); cite both and do not pick a side without own analysis | RR §8.1, L297; PP §1.1, L165 |

### 1.5 Risk vocabulary

RR's vocabulary follows UNDRR (2017) and GAPHAZ (2017) "so a susceptibility score can never be read as a flood forecast" (RR "How to read this report", L34). The table gives RR's definitions and permitted claims (RR "Risk vocabulary", L49-56) and notes where PP Table 1.1 (PP §1.1, L171-181) differs.

| Term | Definition used in Project Bajra (RR) | What Project Bajra may claim (RR) | Where PP Table 1.1 differs |
| --- | --- | --- | --- |
| Susceptibility | "A relative measure of the likelihood (or probability) that a hazard will occur or initiate from a given site, based on intrinsic properties and dynamic characteristics of that site." The site is a lake; no time window or magnitude is implied (GAPHAZ, 2017) | "Lake X scores in the top 10% of Nepal's inventoried lakes under model M" | Same source, paraphrased. Permitted claim: "Lake X ranks in the top 10% of inventoried lakes under model M", "and only if the model passes its validation gate" (PP L175) |
| Hazard | A function of the probability that an event occurs and its intensity (GAPHAZ: Hazard = f(probability, intensity)), mapped along the flow path as extent, depth and velocity; GAPHAZ places forecasting and early warning outside hazard assessment | "In published scenario S, the modelled flood reaches village V at depth d" | Uses the UNDRR (2017) definition ("A process, phenomenon or human activity that may cause loss of life, injury or other health impacts, property damage, social and economic disruption or environmental degradation"). Permitted claim: "In published scenario S, the modelled flood reaches settlement V", "taken from published studies rather than modelled by Project Bajra" (PP L176) |
| Exposure | "The situation of people, infrastructure, housing, production capacities and other tangible human assets located in hazard-prone areas" (UNDRR) | Counts of assets inside a named scenario footprint | Same definition; claim reads "inside a named, published flood-scenario footprint" (PP L177) |
| Vulnerability | "The conditions determined by physical, social, economic and environmental factors or processes which increase the susceptibility of an individual, a community, assets or systems to the impacts of hazards" (UNDRR) | Not modelled in the MVP; survey data describe preparedness, not a vulnerability index | Same definition; "Not modelled; survey data, if collected, describe preparedness only" (PP L178) |
| Risk | Potential adverse consequences from the interaction of hazard, exposure and vulnerability (IPCC, 2022, AR6 WGII glossary) | Not computed in the MVP | Uses UNDRR (2017) "Disaster risk": "The potential loss of life, injury or damaged assets in a given period, determined probabilistically from hazard, exposure, vulnerability and capacity"; "Not computed" (PP L179) |
| Anomaly | An observation outside a stated statistical baseline ([R]) | "Unusual against the 1991–2020 baseline", never "trigger detected" | No entry in PP Table 1.1; PP bars the phrase "trigger detected" (PP §4.9, L912) |

Both documents note that UNDRR uses "susceptibility" inside its vulnerability definition, and that Project Bajra uses the word only for lakes (RR L58; PP L181).

⚠ Discrepancy (to be resolved in DECISIONS.md): **risk-vocabulary definitions.** RR defines hazard through GAPHAZ's "Hazard = f(probability, intensity)" and risk through the IPCC (2022) glossary (RR L52, L55); PP uses UNDRR's "Hazard" and "Disaster risk" definitions (PP L176, L179). RR qualifies vulnerability and risk as not modelled or computed "in the MVP" (RR L54-55); PP states this without the qualifier (PP L178-179). RR includes "Anomaly"; PP does not. PP attaches a gate condition to the susceptibility claim (PP L175) and drops "at depth d" from the hazard claim (PP L176).

### 1.6 Main limitations in brief

PP §1.7 (L240-246) summarises them: the satellite record is uneven (monsoon cloud removes most observations between June and September; clear Landsat scenes are scarce before 2000; Landsat 7 images after May 2003 have scan-line gaps; 30 m pixels cannot reliably resolve lakes smaller than about 0.01 km²); reference outlines are interpretations, and annotator agreement caps the accuracy any classifier can demonstrate; the Copernicus DEM (2011–2015) predates some lake growth; published flood scenarios are few, assumption-dependent and may exist only as figures; susceptibility labels are scarce and partly circular; and findings from two Koshi-basin lakes "will not automatically transfer" elsewhere. The full list is in §11.

## 2. Study areas and observation period

### 2.1 Lakes and their roles

| Lake | ICIMOD lake ID (PP Table 3.1, L455) | Role in RR | Role in PP | Role in MB |
| --- | --- | --- | --- | --- |
| Tsho Rolpa | GL086476E27861N (27.861° N, 86.476° E) | Pilot (RR §5.3, L230) | Pilot: "Full analysis, fieldwork and exposure" (PP Table 3.1, L460) | "primary pilot" (MB §1, L22) |
| Imja Tsho | GL086925E27898N (27.898° N, 86.925° E) | Validation benchmark: "Run the same detection and change pipeline here to test it against the densest independent record in Nepal" (RR §5.3, L231) | "Satellite analysis and validation benchmark" (PP Table 3.1, L460) | "benchmark" (MB §1, L23) |
| Lower Barun | GL087092E27798N (27.798° N, 87.092° E) | Third lake; its planned lowering "creates a before-and-after natural experiment for phase 2" (RR §5.3, L232; RR Executive summary, L23) | "Future work" (PP Table 3.1, L460); planned expansion lake (PP §1.6, L236) | "comparison and potential phase-two expansion" (MB §1, L24) |

The same ICIMOD IDs appear in RR Appendix A5 (L1089-1091).

⚠ Discrepancy (to be resolved in DECISIONS.md): **Lower Barun's place in RQ1 and the MVP.** RR's RQ1 covers "Tsho Rolpa, Imja Tsho and Lower Barun" (RR §11, L439; RR §21, L902) and RR's MVP data include per-scene outlines for "Tsho Rolpa, Imja and Lower Barun, 1988–2026" (RR §21, L909), while RR also calls Lower Barun the phase 2 lake (RR L23; RR §21, L901). MB's primary research question covers all three lakes (MB §1, L30). PP restricts RQ1 and the lake histories to Tsho Rolpa and Imja Tsho (PP §1.3, L203; PP §1.5 SO3, L223), postpones "the Lower Barun analysis" (PP §6.2, L1008) and asks the supervisor to confirm that Lower Barun is outside the assessed scope (PP Appendix A item 16, L1308).

### 2.2 Lake attributes (RR §5.1)

Reproduced from RR §5.1 (L192-205), in RR's column order.

| Attribute | Imja Tsho | Tsho Rolpa | Lower Barun |
| --- | --- | --- | --- |
| District and river | Solukhumbu; Imja Khola, Dudh Koshi | Dolakha; Rolwaling Khola, Tama Koshi | Sankhuwasabha; Barun, Arun |
| Elevation | About 5,000 m | About 4,560 m | About 4,550 m |
| Area growth | 0.03 km² of ponds (1956) to 1.28 km² (2014) | 0.23 km² (1959) to 1.65 km² (2021) | 0.04 km² (1975) to 1.8 km² (2017) |
| Latest published bathymetry | 2014: 78.4 million m³, maximum depth 150 m | May 2019 UAV and bathymetry survey; DEM and bathymetry catalogued at the UK's NERC data service (licence and volume not yet confirmed) | 2015: 112.3 million m³, maximum depth 205 m |
| ICIMOD 2020 rank | Rank I | Rank I | Rank I |
| Mitigation | Lowered about 3.4 m (2016); sirens in six settlements | Lowered 3 m (2000); warning system lapsed | Lowering planned under GLOF Sanjeevani |
| Published flood modelling | 2D debris-flow model; process-chain model (RAMMS and BASEMENT) | Empirical peak-discharge range; NWS-BREACH with 2D HEC-RAS | HEC-RAS for six settlements; combined Upper and Lower Barun outburst |
| Key modelled finding | An avalanche-triggered catastrophic GLOF is "unlikely" in the near future; no flooding outside the channel at villages in either modelled case | Peaks of about 8,200 m³/s (20 m breach) and 26,700 m³/s (40 m breach) | Overtopping without dam erosion has minimal impact; a combined outburst could reach beyond 85 km, including Arun hydropower works |
| People likely affected (ICIMOD, 2011) | About 96,800 | About 141,900 | Not estimated |
| Notable downstream assets | Everest trail villages, lodges and bridges (Dingboche, Phakding) | The 456 MW Upper Tamakoshi powerhouse, just below the Rolwaling confluence; about 6,000 households at risk | Arun hydropower infrastructure |
| Outbursts in the same basin | Nare 1977 (into the Imja Khola), Dig Tsho 1985, Tam Pokhari 1998, Thame 2024 | Chubung 1991 | Langmale 2017; two undated Barun Khola events |
| [A] Field access | Lukla flight, then a multi-day trek to villages near 4,400 m | Road access along the Tama Koshi corridor below the lake; the lake itself is a multi-day trek | Flight and road to the Arun valley, then a multi-day trek |

Sources as given by RR (RR §5.1, L207): Imja and Lower Barun areas, bathymetry and elevations from Haritashya et al. (2018); Imja modelling from Somos-Valenzuela et al. (2015) and Lala et al. (2018); Tsho Rolpa from ICIMOD (2019), Kayastha and Maskey (2024), Shrestha et al. (2012) and Nepali Times; Lower Barun modelling from Sattar et al. (2021) and the combined-outburst study (2023); ranks from Bajracharya et al. (2020); people affected as cited there from ICIMOD (2011). PP Table 3.1 (L452-462) repeats the district, elevation, area-change, mitigation and modelling rows and compiles them from Bajracharya et al. (2020), Haritashya et al. (2018), ICIMOD (2019) and Kayastha and Maskey (2024).

Notes from the documents:

- The Imja lowering is given as 3.4 m in the ICIMOD 2020 report's text and 4 m in its table; RR resolves this as "Use 3.4 m, as in the text and UNDP sources" (RR Appendix B, L1203).
- The Tsho Rolpa 2019 dataset licence and the Tsho Rolpa volume from the 2009 and 2019 surveys are not confirmed at source (RR Appendix B, L1195-1196).
- Road access along the Tama Koshi corridor and the Gaurishankar Conservation Area permit position are assumptions to confirm (RR Appendix B, L1204-1205).

### 2.3 Weighted scoring and its sensitivity

Scores run from 1 (weak) to 5 (strong); the weights are "a [R] judgement that favours the brief's original-dataset requirement" (RR §5.2, L211). Table reproduced from RR §5.2 (L213-224).

| Criterion | Weight | Imja Tsho | Tsho Rolpa | Lower Barun | Basis (RR) |
| --- | --- | --- | --- | --- | --- |
| Historical GLOF research in the basin | 10% | 5 | 3 | 4 | Outburst record in RR section 2 |
| Satellite imagery availability | 10% | 4 | 4 | 4 | Same Landsat and Sentinel coverage; each has ice or shadow issues |
| Historical lake measurements | 15% | 5 | 4 | 3 | Imja: five bathymetries since 1992; Lower Barun: one |
| Available terrain data | 5% | 4 | 5 | 4 | Tsho Rolpa has a 2019 UAV DEM |
| Existing flood simulations | 15% | 5 | 4 | 4 | Imja has process-chain modelling |
| Scientific literature | 5% | 5 | 4 | 3 | Depth of peer-reviewed work |
| Downstream exposure | 15% | 3 | 5 | 4 | People affected and national assets |
| Dataset availability | 10% | 4 | 4 | 3 | All in GLO and ICIMOD inventories |
| Suitability for undergraduate research | 15% | 3 | 5 | 2 | Access, cost and safety for fieldwork |
| **Weighted total** | 100% | **4.15** | **4.25** | **3.40** | |

PP reports the same totals from "nine weighted criteria" (PP §3.2, L444).

**Sensitivity.** "Move 10 points of weight from exposure and undergraduate suitability to lake measurements and simulations, and Imja leads 4.35 to 4.15" (RR §5.2, L226); PP gives the same result for "ten percentage points" (PP §3.2, L448). Neither document states how the 10 points are divided among the four criteria.

### 2.4 What changes the pilot choice

- "The choice therefore turns on whether original field data is truly required. The brief says it is." (RR §5.2, L226). "If fieldwork proves impossible, Imja should become the pilot." (RR §5, L188); "Imja leads only if fieldwork is dropped" (RR §21, L901). PP assumes fieldwork is required and states that otherwise "Imja Tsho would become the better pilot" (PP §3.2, L448), and lists this for supervisor confirmation (PP Appendix A item 5, L1297).
- Reviewers must confirm three things: the pilot lake, whether original fieldwork is required, and the MVP scope (RR Executive summary, L30).
- [R] Pilot risks and mitigations: winter terrain shadow in the narrow Rolwaling valley (use post-monsoon scenes and DEM-derived shadow masks); no recent bathymetry in hand (request the 2019 survey data first) (RR §5.3, L233). If access to the 2019 data is refused, PP falls back to "the Copernicus DEM and HMA DEMs only" (PP §7.4 Table 7.2, L1080).

### 2.5 Other lakes and areas

- **Detector lakes.** At least 30 lakes in Nepal and its transboundary catchments, used only to train and test the lake detector, "selected from the GLO and ICIMOD inventories to cover shaded valleys, frequently frozen lakes, turbid proglacial lakes and small lakes" (PP §3.2, L464; PP §1.6, L232; RR §9, L350; RR §21, L909).
- **Drainage-event lakes (RQ2).** Langmale, the Ngole lakes and the Purepu lake in Tibet (PP §1.6, L232; RR §11, L440).
- **Susceptibility lakes (RQ3).** The lakes of ICIMOD's 2020 inventory (PP §1.6, L232): 3,624 lakes of at least 0.003 km² in the Koshi, Gandaki and Karnali basins, mapped from 2015 Landsat imagery (RR §8.2, L304).
- **Field corridor.** The road-accessible part of the Tama Koshi corridor below Tsho Rolpa, around Gongar and Singati; the higher Rolwaling villages of Beding and Na only with the safety precautions; "The exact corridor will be fixed once access and the published footprints have been checked." (PP §3.2, L464)
- **Study-area geometry (M1).** Each lake's area of interest (AOI) "is a buffer around its largest known extent" (PP §3.4, L534). The buffer width is Not specified in the project documents.
- **Transboundary lakes.** The same pipeline can be run on Tibetan lakes that drain into Nepal (RR §4, L175; PP §2.8, L344).

*Implementation status:* lake schema, study-area geometry and lake selection: Planned (M1); not implemented.

### 2.6 Observation period

- 1988–2026, "subject to available and usable satellite scenes" (MB §1, L26); also RR §9 (L355), RR §11 (L439) and PP §1.3 (L203). PP lists "All Landsat scenes from 1988 and all Sentinel-2 scenes covering the AOI" (PP §3.4, L534).
- Archive start dates: Landsat 1984 onward; Sentinel-2 2015 onward (RR §6, L241-242).
- RR describes the 1988 start as a "back-extension to 1988" beyond GLO and Hi-MAG (RR §11, L449); the reason for choosing 1988 rather than another year is Not specified in the project documents.
- The early record will be sparse: few clear Landsat scenes before 2000, and monsoon cloud removes most observations between June and September (RR §6, L242; PP §1.7, L240).

## 3. Information classes and evidence handling

Every record, map layer and chart carries exactly one information class, stored in the database, returned by the API and shown in the interface (RR "Information classes", L62; PP §3.3.3, L518; MB §5, L154-164). **The binding rules are in DATA_POLICY.md**; this section only lists the classes and how the methods below use them.

| Database enum value (RR §13, L546-548; PP §4.6, L794-795) | Meaning (PP Table 3.4, L524-530) | Use in the methods below |
| --- | --- | --- |
| `observed` | Measured directly in the field | Field-inventory asset positions and heights; depths from published bathymetric surveys (PP L524) |
| `remote_sensing_derived` | Derived from satellite or airborne imagery by a documented method | Module A lake outlines and areas; expert-annotated outlines (PP L525; RR §10.1, L394) |
| `simulated` | Output of a physical flood model under stated assumptions | Published flood scenarios in Module E (PP L526; RR §13, L538) |
| `predicted` | Output of a machine-learning model | Module C susceptibility scores, if Gate C is passed (PP L527; RR §13, L536) |
| `expert_assessment` | Judgement by qualified specialists | ICIMOD 2020 ranks; results of the IDEA elicitation (PP L528) |
| `community_reported` | Information provided by residents | Survey aggregates; interview themes (PP L529) |
| `demo` | Synthetic data for demonstrations and tests | Never mixed with other classes (PP L530; RR L62; RR §13, L577; MB §5, L166) |

Evidence-handling rules the methods depend on:

- Every scientific output preserves its source, acquisition or observation date, processing method, processing version, spatial resolution, quality flags and uncertainty where applicable (MB §5, L168-175).
- Every row that carries a claim also carries a non-null class and a source (RR §13, L520; PP §4.6, L791).
- [R] Labels are stored with source, date and type (event, expert rank or risk class), and types are never merged into one target column (RR §8.4, L330). Expert assessments are never mixed with model scores (RR §13, L532).
- [R] Event records store the event type (GLOF, cascade, non-GLOF), the source lake when known and a confidence level, "so that 'GLOF' is never applied loosely" (RR §2, L141; PP §4.2 FR-08, L693).
- Survey microdata are kept apart from public application data, in a restricted store the API cannot reach (MB §8, L404; RR §13, L520; PP §3.9, L658).

Open points for DATA_POLICY.md (not resolved here): key-informant interviews are classed "Community-reported and expert" in both RR (L398) and PP (L506), although each record must carry exactly one class; RR labels the Module D anomaly layer only as "Derived" (RR §14.2, L626); the class of a HAND screening envelope (§9.4) is Not specified in the project documents.

## 4. Terrain, DEMs and lake volume

### 4.1 The rule separating visual and scientific terrain

- [R] "No calculation in Project Bajra may read Mapbox terrain. Slopes, flow paths, HAND (height above nearest drainage), flood depths and volumes come only from versioned DEM files in the pipeline, recorded by name, version and checksum." (RR §7, L279; also PP §3.6, L610 and PP §4.8, L900)
- [R] "The UI labels the basemap 'visual terrain' and names the scientific DEM behind every derived layer." (RR §7, L280; PP §4.8, L900)
- "Mapbox terrain exaggeration is for visualisation only. Scientific calculations must use actual scientific DEM datasets." (MB §6, L270)
- Reason: Mapbox Terrain-DEM is built from mixed sources, undocumented per tile, and "Not citable or versioned for science" (RR §7, L275; PP §4.8, L900).
- PP's verification method: "Code-review rule; dependency check on analysis modules" (PP §4.3 NFR-03, L713).

### 4.2 DEM choices

[R] "Use the Copernicus DEM GLO-30 as the default scientific terrain model, the HMA 8 m DEMs or UAV surveys where lake-scale detail matters, and Mapbox terrain for display only." (RR §7, L264; PP §3.6, L610)

| Dataset | Acquisition and resolution | Role in Project Bajra | Limits | Licence and access | Source |
| --- | --- | --- | --- | --- | --- |
| Copernicus DEM GLO-30 | TanDEM-X radar 2011–2015, gaps filled from older DEMs; 30 m; absolute vertical accuracy under 6 m (90%) | Default scientific terrain: slope, illumination, flow paths | Surface model (includes vegetation and buildings); water surfaces edited flat; ice surfaces as of 2011–2015 | Free worldwide licence with attribution; GEE `COPERNICUS/DEM/GLO30` | RR §7, L268; PP Table 3.2, L479 |
| HMA 8 m DEMs | Along-track stereo, January 2002 to November 2016; 8 m | Moraine dams, outlet channels and lake-side slopes where coverage exists | Patchy coverage and dates; needs co-registration | Free with NASA Earthdata login | RR §7, L271; PP Table 3.2, L480 |
| Tsho Rolpa UAV DEM and bathymetry | May 2019; "Sub-metre to metre (to confirm)" | Dam geometry and lake depth at the pilot lake | One date; licence to confirm | UK NERC data service | RR §7, L273; PP Table 3.2, L481 |
| NASADEM | February 2000; 30 m | A consistent year-2000 surface for change studies | Voids and artefacts on steep slopes | Public domain | RR §7, L269 |
| ALOS World 3D (AW3D30) | 2006–2011; 30 m | Independent check on the other DEMs | Cloud and snow artefacts in high terrain | Free with JAXA terms | RR §7, L270 |
| FABDEM | Copernicus DEM with forests and buildings removed; 30 m | Better bare-earth terrain for downstream valleys | Licence listed as non-commercial in mirrors | Fathom / University of Bristol | RR §7, L272; RR Appendix B, L1197 |
| ICESat-2 (ATL06, ATL08) | 2018 onward; along-track points | Validates DEM heights and detects surface change | Sparse tracks | NSIDC | RR §7, L274 |
| Mapbox Terrain-DEM | Mixed sources | Display only | Not citable or versioned for science | Mapbox access token | RR §7, L275 |

PP's dataset table lists only the first three (PP Table 3.2, L479-481); PP does not mention NASADEM, AW3D30, FABDEM or ICESat-2 DEM checks.

Terrain products for Module A (PP §3.4, L542): "The Copernicus DEM is reprojected to UTM zone 45N (EPSG:32645), which contains all three lakes, to compute slope, aspect, a hillshade for each scene's sun elevation and azimuth, and a cast-shadow mask." Reflectance is not topographically normalised, "because such corrections cannot recover a signal in cast shadow"; illumination is given to the classifier as a feature instead. Flow paths from each lake outlet are derived from the scientific DEM (PP §3.6, L612).

*Implementation status:* DEM registration and terrain products: Not implemented; not named in MB §9 (needed by the Random Forest, M3†).

### 4.3 The "surface may have changed" flag

- [E] "Every global DEM here is a snapshot of a changing surface: glaciers have thinned and lakes have grown since acquisition." (RR §7, L264)
- [R] "Where a DEM pre-dates a lake's growth (Copernicus DEM, 2011–2015), mask the current lake outline and flag derived values near the lake as 'surface may have changed'." (RR §7, L281)
- PP: "Terrain values over the present lake and its margin are masked, because the DEM predates recent growth." (PP §3.4, L542); slopes at a lake's margin "may be out of date" (PP §1.7, L242).
- The distance that defines "near the lake" or "margin" is Not specified in the project documents.

*Implementation status:* Not implemented; not named in MB §9.

### 4.4 Lake volume

- [E] "Lake volume cannot be measured from optical imagery or a DEM; it needs bathymetry or empirical area–volume scaling with large uncertainty (Cook and Quincey, 2015). Project Bajra will report volume only from published surveys." (RR §7, L282; PP §2.2, L272). Volume estimates beyond published bathymetric surveys are out of scope (PP §1.6, L236).
- Published volumes recorded in RR: Imja Tsho 78.4 million m³ with 150 m maximum depth (2014); Lower Barun 112.3 million m³ with 205 m maximum depth (October 2015) (RR §5.1, L197; RR Appendix A6, L1120). Imja's surveys used different methods, "so these are not a single consistent series" (RR Appendix A6, L1100; PP §2.2, L270).
- Tsho Rolpa: no volume is confirmed at source (RR Appendix B, L1195). A figure that RR marks "[P] Not verified at source" (RR Appendix A6, L1112) must not be used as a published survey value.
- Depths from published bathymetric surveys carry the class `observed` (PP Table 3.4, L524).

## 5. Module A: lake detection

[R] Modules A and B "are feasible now and should come first" (RR §9, L334). Lake detection "is the foundation of the project, since every later analysis uses its output" (PP §3.5.1, L552). MB requires implementing and comparing an NDWI baseline, an MNDWI baseline, per-scene Otsu thresholding and Random Forest water classification, evaluated against expert-annotated outlines with leave-one-lake-out validation (MB §5, L177-190).

### 5.1 Inputs

| Input | Specification | Source |
| --- | --- | --- |
| Sentinel-2 MSI Level-2A | 2015 onward (2A, 2B, 2C); 10 m visible and NIR, 20 m SWIR; about 5-day revisit; GEE `COPERNICUS/S2_SR_HARMONIZED` with Cloud Score+ (`GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED`), or the Copernicus Data Space Ecosystem | RR §6, L241; PP Table 3.2, L476 |
| Sentinel-2 Level-1C (fallback) | "where Level-2A products are unavailable for early years, Level-1C reflectance will be used and the processing level recorded" | PP §3.4, L538 |
| Landsat 5, 7, 8, 9, Collection 2 Level-2 | 1984 onward; 30 m; 16 days per satellite; GEE `LANDSAT/LT05/C02/T1_L2`, `LE07`, `LC08`, `LC09`, or USGS EarthExplorer | RR §6, L242; PP Table 3.2, L477 |
| Landsat MSS | 1972–1992; about 60 m; "Earliest baselines for large lakes"; "Too coarse for small lakes" | RR §6, L243 (not in PP Table 3.2; its use in the 1988–2026 series is Not specified in the project documents) |
| Scientific DEM | Copernicus DEM GLO-30 and derived terrain products (§4.2) | RR §7, L264; PP §3.4, L542 |
| Reference outlines | Expert-annotated lake outlines (§10.3) | RR §10.1, L394; PP Table 3.3, L502 |
| Lake lists and identifiers | ICIMOD/UNDP 2020 inventory (lake IDs); Glacial Lake Observatory (regional lake list and external benchmark) | RR §8.2, L303-304; PP Table 3.2, L482-483 |

[R] Earth Engine is an extraction layer only; detection and change algorithms are to be written in NumPy and xarray "so they also run on Sentinel-2 cloud-optimised GeoTIFFs from open STAC catalogues" (RR §6, L258; PP §3.3.1, L470; PP §4.8, L896).

*Implementation status:* scene discovery and Landsat and Sentinel-2 metadata ingestion: Planned (M2); not implemented.

### 5.2 Scene selection, reference observation and "flag rather than discard"

- Each lake's AOI is a buffer around its largest known extent; all Landsat scenes from 1988 and all Sentinel-2 scenes covering the AOI are listed with their clear fraction (PP §3.4, L534).
- **Reference observation window.** [R] "Take each year's reference observation between mid-September and mid-November: after the monsoon clouds and, at most lakes, before winter freeze-up." (RR §6, L259). PP: "The clearest scene between mid-September and mid-November ... becomes that year's reference observation." (PP §3.4, L534)
- **Flag rather than discard.** [R] "an ice-covered or shadowed observation is still evidence, and it trains the confidence model" (RR §6, L260). "Every other usable scene is kept as a flagged observation, because shadowed or frozen scenes are still evidence and are needed to measure how conditions affect error." (PP §3.4, L534; also RR §6, L259)
- The criterion for a "usable" scene is Not specified in the project documents.

*Implementation status:* scene listing: Planned (M2); not implemented. Reference-observation selection: Not implemented; not named in MB §9 (closest: M4† "Historical observation records").

### 5.3 Cloud, shadow and radiometry

- Sentinel-2 cloud: Cloud Score+, "with the threshold tuned on the training lakes; GLO used a threshold of 0.6" (PP §3.4, L536; RR Appendix A10, L1165). Cloud Score+ is imperfect over bright snow and ice (PP Table 3.2, L478) and removes cloud "only partly" (PP §2.3, L282).
- Landsat clouds, cloud shadows and snow: from the Collection 2 quality band (PP §3.4, L536).
- "Cloud shadow and terrain shadow will be recorded separately because they have different causes and need different handling." (PP §3.4, L536). Terrain shadow comes from the DEM cast-shadow mask (PP §3.4, L542; RR §5.3, L233).
- Both archives are used as surface reflectance, "so no separate atmospheric correction is planned" (PP §3.4, L538). No topographic normalisation (PP §3.4, L542).
- MB §9 lists "Cloud and shadow masking" under M2 (MB L456) without saying whether "shadow" means cloud shadow, terrain shadow or both.

*Implementation status:* cloud and shadow masking: Planned (M2); not implemented.

### 5.4 Sensor issues

| Issue | What the documents say | Planned handling |
| --- | --- | --- |
| Landsat 7 SLC-off | "Landsat 7 scan-line gaps after May 2003" (RR §6, L242); images after May 2003 "contain stripes of missing data caused by a failed scan-line corrector" (PP §1.7, L240) | QA metric: "the fraction affected by Landsat 7 scan-line gaps" (PP §3.4, L544). How gap pixels enter the area estimate is Not specified in the project documents |
| Sentinel-2 2022 processing-baseline offset | "a 2022 processing-baseline offset" (RR §6, L241) | "Earth Engine's harmonised Sentinel-2 collection removes the radiometric offset introduced with a new processing baseline in January 2022" (PP §3.4, L538) |
| Mixed pixels | "Mixed pixels on small lakes" (RR §6, L242); "shoreline pixels at 30 m mix water and land" (PP §2.3, L282) | Half-pixel boundary term in the area uncertainty (§5.8); minimum mappable sizes (§5.10); Gate A restricted to lakes over 0.1 km² (RR §9, L351) |
| MNDWI resolution on Sentinel-2 | MNDWI "depends on a 20 m SWIR band, so its effective resolution stays coarser after resampling" (PP §3.4, L540) | Not specified beyond this statement |
| Differences between TM, ETM+ and OLI bands | "Landsat TM, ETM+ and OLI bands differ slightly" (PP §3.4, L538) | Indices computed per sensor; sensor kept as a validation stratum; "sensor-specific classifiers will be trained if errors differ substantially" (PP §3.4, L538) |
| Few clear scenes before 2000 | RR §6, L242; PP §1.7, L240 | Early histories will be sparse and less precise; the per-observation uncertainty "is meant to make this visible, not to remove it" (PP §1.7, L240) |
| Monsoon cloud, winter lake ice, terrain shadow, turbid water | RR §6, L241; RR §9, L338; PP §2.3, L282 | Reference window (§5.2), condition flags (§5.8), hillshade feature (§5.7), reporting by condition (VALIDATION_PLAN.md §3) |
| Seasonal mix of scenes changing between decades | "seasonal error can masquerade as a long-term trend" (PP §2.3, L284) | Trends from reference observations, with the full series as a sensitivity analysis (§6.1) |

### 5.5 Water and snow indices

- **NDWI**, standard definition (McFeeters, 1996), as given in PP: NDWI = (Green − NIR) / (Green + NIR) (PP §2.3, L280).
- **MNDWI**, standard definition (Xu, 2006), as given in PP: MNDWI = (Green − SWIR) / (Green + SWIR), "which suppresses built-up land and soil" (PP §2.3, L280).
- **NDSI**, standard definition (Hall et al., 1995): PP states that MNDWI "is the same band ratio as the Normalised Difference Snow Index", so MNDWI "cannot separate water from snow or ice on its own" (PP §2.3, L282).
- [E] NDWI and MNDWI "separate open water from land well in clear conditions"; their Himalayan failure modes are "terrain shadow, ice and snow on lakes, and sediment-laden water" (RR §9, L346).
- NDWI and MNDWI are computed for every scene (PP §3.4, L540), per sensor (PP §3.4, L538).
- Which band of each sensor implements "Green", "NIR" and "SWIR" (including which SWIR band) is Not specified in the project documents.

*Implementation status:* NDWI and MNDWI: Planned (M2); not implemented. NDSI: see the discrepancy in §5.7.

### 5.6 Threshold baselines

- **Fixed threshold.** [R] "a fixed index threshold" (RR §9, L347); "fixed thresholds to NDWI and MNDWI, tuned once on the training lakes" (PP §3.5.1, L554); MB lists an "NDWI baseline" and an "MNDWI baseline" (MB §5, L181-182). The threshold values are Not specified in the project documents.
- **Per-scene Otsu.** [R] "a per-scene Otsu threshold inside a buffer around each known lake" (RR §9, L347); PP "chooses an Otsu threshold separately for each scene within the lake's AOI" (PP §3.5.1, L554). Standard definition (Otsu, 1979), as given in PP: the method "picks the value that best splits a two-mode histogram" (PP §2.3, L280). PP's stated limitation: it "Assumes a two-mode histogram; unstable when the lake fills very little or most of the AOI" (PP Table 3.5, L597). The index to which Otsu is applied is Not specified in the project documents.
- Both baselines "are expected to fail in shadow and on partly frozen lakes; how badly they fail is itself a result" (PP §3.5.1, L554).

*Implementation status:* fixed-threshold baselines and per-scene Otsu: Planned (M2: "NDWI/MNDWI", "Otsu thresholding", "Initial water classification"; MB L457-459); not implemented.

### 5.7 Random Forest classifier

- RR features: "Sentinel-2 or Landsat bands, NDWI, MNDWI and NDSI, slope from the scientific DEM, and modelled hillshade at the scene's sun position" (RR §9, L348; Breiman, 2001).
- PP features: "the band reflectances, NDWI, MNDWI, slope and the modelled hillshade for the scene's sun position" (PP §3.5.1, L556).
- MB: "appropriate spectral features and terrain-derived illumination information" (MB §5, L186).

⚠ Discrepancy (to be resolved in DECISIONS.md): **NDSI as a Random Forest feature.** RR includes NDSI (RR §9, L348). PP excludes it: "Because MNDWI is the same ratio as the NDSI, a separate snow index would add nothing; the classifier instead receives the band reflectances, whose brightness separates snow from water" (PP §3.4, L540; feature list in PP §3.5.1, L556). MB does not name individual features (MB §5, L186).

- **Role of hillshade.** RR: "The hillshade feature is what stops dark shadow being read as water" (RR §9, L348, an [R] design statement). PP: it "tells the model how much direct light a pixel should receive, so that a dark pixel on a shaded slope is not automatically read as water" (PP §3.5.1, L556). Whether it does so is what H1a tests (VALIDATION_PLAN.md §2).
- **Training.** "Training pixels come from inside and outside the annotated outlines, with difficult conditions oversampled, and hyperparameters are tuned by grouped cross-validation so that no lake informs the tuning of a model later tested on it." (PP §3.5.1, L556). PP's pipeline diagram adds "Pixel sampling stratified by condition" and "Grouped CV tuning, no lake in two folds" (PP Figure 4.4, L874-875).
- **Why a Random Forest rather than deep learning.** Four reasons (PP §3.5.1, L558): about 600 lake-dates is small for a segmentation network; Random Forests run on ordinary laptops without a GPU; probability outputs and feature importances are easier to inspect; and GLO already provides a deep-learning product. MB asks to prefer classical machine learning and avoid requiring a dedicated GPU for the core pipeline (MB §4, L141-142).
- **Stated limitations.** "Pixel-based, so ignores shape; may not transfer between sensors" (PP Table 3.5, L598).
- **Registration and inference.** Models are trained offline, registered with training dataset version, features, hyperparameters, metrics and code commit, documented with a model card, and applied in batch; each output is stored with the model version that produced it (PP §4.7, L867; RR §12, L502).
- Not specified in the project documents: the class scheme (RR's data flow says Module A will "Classify water, ice, shadow and cloud", RR §12, L512, while PP reports precision and recall "for the water class", PP Table 3.6, L635); the number of trees and other hyperparameter ranges; the pixel sample size.

*Implementation status:* Random Forest training and model versioning: Planned (M3); not implemented. Slope and hillshade features: Planned (M3†); not implemented.

### 5.8 Outputs per observation

| Output | Definition in the documents | Source |
| --- | --- | --- |
| Polygon | Lake outline stored as a MultiPolygon in EPSG:4326 with its scene, method and model version | RR §9, L349; RR §13, L556; PP §3.6, L608 |
| Area | Geodesic area | RR §13, L574; PP §3.4, L546; PP §3.6, L608 |
| Area uncertainty | RR: "a half-pixel buffer along the outline plus classifier disagreement". PP: a boundary term ("the perimeter multiplied by half the pixel width") added to a classifier term ("the change in area when the probability threshold moves from 0.4 to 0.6") | RR §9, L349; PP §3.5.1, L560 |
| Confidence score (0 to 1) | RR: "from class probabilities and the clear-sky fraction of the lake buffer". PP: "combines class probabilities near the shoreline with the clear fraction of the AOI" | RR §9, L349; PP §3.5.1, L560; RR §13, L561 |
| Condition flags | "flags for cloud, shadow, ice and partial coverage" (RR); clear, shadow and ice fractions stored with each observation (RR §13); QA metrics: "the clear, shadowed and ice- or snow-covered fractions of the AOI, the fraction affected by Landsat 7 scan-line gaps, and the sun elevation" (PP) | RR §9, L349; RR §13, L529 and L562; PP §3.4, L544 |
| Method, model version, QA status, information class, provenance | Method (for example a threshold, Random Forest or manual outline), model version, QA status, class `remote_sensing_derived` by default, and provenance (inputs, checksums, parameters, code commit) | RR §13, L529 and L559-565; PP §4.6, L806-811 |

⚠ Discrepancy (to be resolved in DECISIONS.md): **classifier term of the area uncertainty.** RR specifies "classifier disagreement" without defining it (RR §9, L349); PP defines the classifier term as the area change between probability thresholds 0.4 and 0.6 (PP §3.5.1, L560). The boundary terms agree.

Both the uncertainty and the confidence score are to be checked on the test observations: "how often the reference area falls inside the stated interval, and whether low-confidence observations really have larger errors" (PP §3.5.1, L560; see VALIDATION_PLAN.md §3). Not specified in the project documents: how class probabilities and clear fraction are combined into the confidence score; which pixel width applies to Sentinel-2 outlines that use both 10 m and 20 m bands; how "partial coverage" is defined; how ice and snow are identified in Sentinel-2 scenes.

*Implementation status:* raster and polygon output: Planned (M2); not implemented. Area calculation and uncertainty: Planned (M4: "Area calculation", "Uncertainty"; MB L485-486); not implemented. Confidence score and condition flags: Planned (M3†); not implemented.

### 5.9 Quality assurance and the human review queue

- RR data flow (RR §12, L511-516): extract the scene stack; classify and compute outline, area, uncertainty and confidence; "Apply QA rules; low-confidence observations go to a human review queue"; write the observation with full provenance; update the series and change statistics; "The API serves only observations whose status is published."
- "Rules based on these metrics will assign an initial quality status, and low-confidence observations will go to a review queue for a team member to inspect." (PP §3.4, L544). "A human review step sits between automatic processing and publication" (PP §4.5, L762). Operators run jobs from the command line "with low-confidence observations routed to a review queue" (PP §4.2 FR-16, L701).
- QA status values: `auto`, `needs_review`, `reviewed`, `rejected`, `published` (RR §13, L549; PP §4.6, L796).
- The QA rule thresholds and the confidence level that sends an observation to review are Not specified in the project documents.

*Implementation status:* Not implemented; not named in MB §9.

### 5.10 Minimum mappable lake size

| Sensor or scope | Size | Source |
| --- | --- | --- |
| Sentinel-2 (10 m) | ICIMOD's 0.003 km² inventory minimum "equals 30 Sentinel-2 pixels"; [R] keep small and new lakes in scope | RR §1.6, L111 |
| Landsat TM, ETM+, OLI (30 m) | "Landsat-era mapping needs about 0.01 km² (11 pixels) to be reliable"; 30 m pixels "cannot reliably resolve lakes smaller than about 0.01 km² (roughly eleven pixels)" | RR §1.6, L111; PP §1.7, L240 |
| Landsat MSS (about 60 m) | "Too coarse for small lakes" | RR §6, L243 |
| Gate A evaluation population | Lakes larger than 0.1 km² | RR §9, L351; PP §3.5.1, L562; MB §5, L199 |
| Annotation guideline | Will define "the minimum mapping unit"; value Not specified in the project documents | PP §3.3.2, L508 |

Context: [E] the Thame lakes that failed in 2024 were 0.11 km² or smaller and had been missed by previous assessments (RR §1.5, L105). GLO maps lakes from 0.001 km² (RR §8.2, L303).

### 5.11 Coordinate reference systems and area

- [R] "Store geometry in EPSG:4326 and compute area geodesically. All three pilot lakes also fall in UTM zone 45N (EPSG:32645), which the pipeline uses for raster work." (RR §13, L574; PP §3.4, L542 and L546)
- "Areas are calculated geodesically, and simplified geometries are generated for display only, never for measurement." (PP §3.6, L608)
- "Every input file is registered with its name, version and checksum, OpenStreetMap extracts record their snapshot date, and digitised scenario extents record their positional error." (PP §3.4, L546)
- The projected CRS for raster work on detector or transboundary lakes outside UTM zone 45N is Not specified in the project documents.

*Implementation status:* Planned (M1† for geometry storage; M4 for area calculation); not implemented.

### 5.12 Validation and the go/no-go gate

The reference set, leave-one-lake-out design, metrics, per-condition reporting, comparison with the Glacial Lake Observatory, Gate A (median IoU ≥ 0.85 and median area error ≤ 5% for lakes over 0.1 km² on clear post-monsoon scenes; RR §9, L351; PP §3.5.1, L562; MB §5, L199) and the U-Net condition are specified in VALIDATION_PLAN.md §3. The Gate A area-error statistic is itself a discrepancy (VALIDATION_PLAN.md §3).

## 6. Module B: change analysis

[R] Feasibility "High"; ground truth "Published areas; known lowering and outburst dates"; first method "Robust trend (Theil–Sen with Mann–Kendall) plus change-point detection"; main risk "Seasonal ice and imagery gaps creating false 'changes'" (RR §9, L339). MB requires per-scene area estimates, historical area series, Theil–Sen trend estimation, Mann–Kendall testing, candidate change-point analysis and uncertainty-aware comparisons (MB §5, L201-209).

### 6.1 Per-scene area series, 1988–2026

- [R] "Build the per-scene area series for 1988–2026" (RR §9, L355). "For each lake, the per-scene observations form an irregular time series from 1988 to 2026." (PP §3.5.2, L566)
- "Trends will be estimated from the reference observations (one per year, post-monsoon, high confidence), with the full series shown alongside and used in a sensitivity analysis." (PP §3.5.2, L566). RR does not say which subset trends use.

*Implementation status:* historical observation records and area series: Planned (M4); not implemented.

### 6.2 Epoch change with propagated uncertainty

- [R] "compute absolute and percentage change between epochs with propagated uncertainty" (RR §9, L355); "Absolute and percentage change between epochs will be reported with uncertainty propagated from the individual observations." (PP §3.5.2, L566). MB: "Uncertainty-aware comparisons" (MB §5, L209).
- Not specified in the project documents: how epochs are defined; the propagation formula.

*Implementation status:* Planned (M4: "Uncertainty"); not implemented.

### 6.3 Trend: Theil–Sen slope and Mann–Kendall test

- Theil–Sen, standard definition (Sen, 1968), as given in PP: "the median of all pairwise slopes, is robust to outliers" (PP §2.4, L292; RR §9, L356).
- Mann–Kendall, standard definition (Mann, 1945; Kendall, 1975), as given in PP: it "detects a monotonic trend without assuming normal errors" (PP §2.4, L292).
- Serial correlation: "autocorrelation will be checked and, where present, the test variance will be corrected or a block bootstrap used" (PP §3.5.2, L568). The specific variance correction is Not specified in the project documents.
- Stated limitations: "Assumes a monotonic trend; affected by serial correlation" (PP Table 3.5, L600). None of these methods "accounts by default for per-observation uncertainty or the seasonal bias" (PP §2.4, L292).

*Implementation status:* Theil–Sen and Mann–Kendall: Planned (M4); not implemented.

### 6.4 Change-point detection

What each document specifies:

- **RR**: "[R] Fit trends with the Theil–Sen slope ... and Mann–Kendall test, and detect breaks with a change-point method." (RR §9, L356). The headline metric includes "recall of known breaks" (RR §9, L339). RR does not name a change-point algorithm.
- **PP**: "Structural breaks will be located with PELT, with the penalty chosen on lakes that have no known events." (PP §3.5.2, L568). PELT is cited to Killick et al. (2012) (PP §2.4, L292). PP Table 3.5: role "Break detection"; reason "Finds abrupt shifts efficiently"; limitation "Results depend on the penalty; irregular sampling" (PP L601).
- **MB**: "Candidate change-point analysis" (MB §5, L208); "Change-point analysis" (MB §9, L489).
- Abrupt drainage for RQ2 uses a separate rule, not the change-point method (PP §3.5.2, L570; §6.5).

Not specified in the project documents: the segment model or cost function; the penalty value and the criterion used to choose it on lakes without known events; the minimum segment length; whether breaks are sought in the reference series, the full series or both; how per-observation uncertainty or seasonal bias enters; how a "candidate" break (MB L208) is reviewed.

*Implementation status:* Planned (M4); not implemented.

### 6.5 Sudden area loss: always manual review, never an alert

- Rule: "A sudden loss will be flagged when the area falls between two consecutive high-confidence observations by more than their combined uncertainty." Outbursts can happen at any time of year, and "the first clear scene afterwards may come months later" (PP §3.5.2, L570).
- [R] "A sudden area loss at any monitored lake triggers manual review, never an automatic alert." (RR §9, L357). "A flag is always a prompt for manual review, never an alert." (PP §3.5.2, L570). "A sudden apparent area loss must be treated as a candidate requiring human review, not an automatic GLOF warning." (MB §5, L211)
- Not specified in the project documents: how "combined uncertainty" is computed; the confidence threshold for "high-confidence".

*Implementation status:* Not implemented; rule stated in MB §5 (L211), milestone M4†.

### 6.6 Positive controls and published series

⚠ Discrepancy (to be resolved in DECISIONS.md): **positive controls for change detection.** RR: "[R] Use known events as positive controls: the 2000 Tsho Rolpa and 2016 Imja lowerings, and the drained lakes of 2017 (Langmale) and 2024 (Ngole)" (RR §9, L357); RR's H2 adds Purepu 2023 and 2025 (RR §11, L440). PP: "Documented drainages provide positive controls: Langmale in 2017, the Ngole lakes in 2024 and the Purepu lake in 2023 and 2025"; the two lowerings provide "a harder test ... reported as a measure of sensitivity, not as part of H2" (PP §3.5.2, L570; also PP Table 2.1, L317).

[E] Published series for validation: Imja Tsho 1956–2017 and Lower Barun 1975–2017 (Haritashya et al., 2018); Tsho Rolpa 1959–2021 (Kayastha and Maskey, 2024) (RR §9, L358; PP §2.4, L288). The comparison design, event recall and the false-flag target are in VALIDATION_PLAN.md §4.

## 7. Module C: susceptibility (experimental, gated)

### 7.1 Status

- "This is experimental." (MB §5, L215). [R] "Module C is a research experiment that may end in a negative result" (RR §9, L334); feasibility "Medium to low" (RR §9, L340). PP: "It is designed on the assumption that it may fail." (PP §3.5.3, L574)
- MB Milestone 6: "Implement only after the core data pipeline is working. Use the methodology and validation gates from the research report." (MB §9, L503-505)
- RR changed the brief's "AI-based susceptibility as a core product feature" into "a gated research experiment"; in RR's plan the risk page is to show cited expert assessments first (RR §20.1, L871).
- Research question RQ3 and hypotheses H3a and H3b: VALIDATION_PLAN.md §2.

### 7.2 Labels: two designs that must never be mixed

- [R] "Run two label designs and never mix them: (1) expert emulation, learning ICIMOD's ranks from remote-sensing features; (2) event-based case–control, comparing lakes before their outburst with matched lakes that did not burst, using pre-event Landsat features." (RR §9, L363). "Two label designs will be analysed separately and never mixed." (PP §3.5.3, L576). "Keep expert-rank emulation separate from event-based case-control analysis." (MB §5, L223)
- **Expert emulation.** [E] Bajracharya et al. (2020) ranked 47 of 3,624 lakes as potentially dangerous, "about 1.3%" (RR §9, L362): Rank I (31), II (12), III (4), built on 2015 imagery, and Rank I "includes lakes already lowered" (RR §8.3, L314). Of the 47, 42 are in the Koshi basin (RR Appendix A5, L1087). PP's design: positives are the 47 ranked lakes; because 1,358 erosional and valley lakes were excluded from ICIMOD's analysis, negatives are "restricted to lakes that entered the screening but were not ranked, which leaves positives at about 2% of the sample" (PP §3.5.3, L576).
- **Event-based case–control.** "Lakes that produced an outburst, described by their features before the event, will be compared with matched lakes in similar settings that did not. This second design will be attempted only if enough events have a confirmed source lake and usable pre-event imagery." (PP §3.5.3, L576). Event sources: the HMA GLOF database (697 GLOFs, 1833–2022) and the global GLOF database (3,151 reported GLOFs, 850–2022) (RR §8.1, L292-293; PP Table 2.1, L315).
- Rounce et al. (2017) labels combine hazard with downstream impact, "so it is a risk label" (RR §8.3, L315); label types are never merged (RR §8.4, L330).
- Not specified in the project documents: the matching criteria; the minimum number of events that makes the event design viable.

⚠ Discrepancy (to be resolved in DECISIONS.md): **expert-emulation label and prevalence.** RR describes "learning ICIMOD's ranks" and a prevalence of 47 of 3,624 lakes, about 1.3% (RR §9, L362-363). PP defines a binary target (ranked or not) with negatives restricted to screened but unranked lakes, giving about 2% positives (PP §3.5.3, L576). PP notes that PR-AUC "depends on the proportion of positives" (PP §3.8, L648), so the choice changes the prevalence baseline.

[E] "a lake that has not burst is not proven stable" (RR §9, L362; PP §1.2, L189). "Do not treat lakes without recorded outbursts as confirmed safe lakes." (MB §5, L227). Unfailed lakes in the event design are matched controls, not "safe" lakes.

### 7.3 Features

- [R] "lake area and growth rate, contact with the parent glacier, steep slopes that could shed ice or rock into the lake, dam geometry proxies from the DEM, upstream lakes, elevation and lake type" (RR §9, L364).
- PP: the same list, with glacier contact "from RGI 7.0" and "the extent of steep slopes above the lake that could shed ice or rock into it" (PP §3.5.3, L578). "Several of these attributes resemble the criteria that experts used to rank lakes, so the expert-emulation design is partly circular." (PP §3.5.3, L578)
- Seismic information is not a model feature; [R] "Show earthquake catalogue context only" (RR §20.1, L874).
- Not specified in the project documents: slope thresholds, the dam-geometry proxies, how "upstream lakes" and "lake type" are coded.

### 7.4 Models, in order

| Order | Model | Source |
| --- | --- | --- |
| 1 | Prevalence baseline | RR §9, L365; PP §3.5.3, L580 |
| 2 | Rule baseline reproducing ICIMOD's criteria ("as far as they are documented", PP) | RR §9, L365; PP §3.5.3, L580 |
| 3 | L2-regularised logistic regression: "the reference that the more complex models must beat, because it is transparent and hard to overfit with few positives" | RR §9, L365; RR §21, L904; PP §3.5.3, L580 |
| 4 | Shallow decision tree | RR §9, L365; PP §3.5.3, L580 |
| 5 | Random Forest | RR §9, L365; PP §3.5.3, L580 |
| 6 | XGBoost (Chen and Guestrin, 2016) | RR §9, L365; PP §3.5.3, L580 |

PP's stated limitation for Random Forest and XGBoost: "Overfitting with only 47 positives" (PP Table 3.5, L603).

⚠ Discrepancy (to be resolved in DECISIONS.md): **MB's model list.** MB says "Start with: Logistic regression. Shallow decision tree. Random Forest. XGBoost." (MB §5, L217-221) and does not list the prevalence and rule baselines that RR and PP put first (RR §9, L365; PP §3.5.3, L580) and on which both Gate C definitions depend (§7.9). MB also directs that RR's methodology and gates be used (MB §9, L505).

### 7.5 Spatial cross-validation

- [E] "Spatial cross-validation is required: random splits inflate skill when nearby samples are similar (Roberts et al., 2017; Ploton et al., 2020)." (RR §9, L366; PP §2.5, L298)
- [P] A 2026 preprint (Kahn et al., 2026) reports terrain-based GLOF scores near 0.9 falling to 0.54–0.76 against matched controls (RR §9, L366; RR §4, L172; PP §1.2, L189).

⚠ Discrepancy (to be resolved in DECISIONS.md): **spatial validation scheme for Module C.** RR requires spatial cross-validation (RR §9, L366), states H3a "under leave-basin-out validation" (RR §11, L441) and describes "leave-region-out validation" in its gap table (RR §4, L172). MB: "Use spatially grouped or leave-basin-out validation." (MB §5, L225). PP: "Folds will be formed from sub-basins or spatial blocks rather than at random. Holding out whole major basins is not practical, because 42 of the 47 ranked lakes lie in the Koshi basin" (PP §3.5.3, L582); PP's H3a reads "under spatially blocked validation" (PP §1.3, L205).

### 7.6 Metrics

- [E] On rare classes, precision–recall curves are more informative than ROC curves (Saito and Rehmsmeier, 2015) (RR §9, L367; PP §2.5, L298).
- [R] "Report PR-AUC, precision and recall at the top k lakes, F1 at a stated threshold, Brier score and calibration, with bootstrap intervals." (RR §9, L367). PP: PR-AUC is the primary metric, "supported by precision and recall among the top-ranked lakes, F1 at a stated threshold, the Brier score and calibration curves, all with bootstrap confidence intervals" (PP §3.5.3, L582).
- The value of k and the F1 threshold are Not specified in the project documents.

### 7.7 Class imbalance

[R] "Handle imbalance with class weights and grouped stratified folds, not synthetic oversampling, which leaks spatial information." (RR §9, L368). PP: class weights "rather than synthetic oversampling, which can leak information between neighbouring samples" (PP §3.5.3, L582).

### 7.8 SHAP and area of applicability

- [E] "SHAP explains a model's output, not physical causation (Lundberg and Lee, 2017)." [R] "Pair it with the model's area of applicability (Meyer and Pebesma, 2021) so lakes unlike the training data are flagged." (RR §9, L369)
- PP: SHAP values "show which attributes drive each model's scores", and an area-of-applicability analysis "will flag lakes that are unlike the training data"; "Both describe the behaviour of the model; neither is a causal finding." (PP §3.5.3, L584). TreeSHAP for tree models (PP Table 3.5, L604).
- RR's planned score record stores score, interval, percentile and whether the lake is inside the area of applicability, with SHAP values stored with each score (RR §13, L536-537).

### 7.9 Go/no-go gate (Gate C)

⚠ Discrepancy (to be resolved in DECISIONS.md): **Gate C definition.** RR: "[R] Go/no-go: the model reaches the Risk Intelligence page only if it beats both logistic regression and the rule baseline on PR-AUC under spatial cross-validation, with non-overlapping bootstrap intervals. Otherwise the result is published as a negative finding in the Research Lab." (RR §9, L370). PP: "A model's scores will appear outside the Research Lab only if the model outperforms the prevalence and rule-based baselines in PR-AUC under spatial cross-validation, with non-overlapping bootstrap intervals; a decision tree, Random Forest or XGBoost model must, in addition, outperform logistic regression in the same way." (PP §3.5.3, L586). The wordings differ on which baselines every model must beat and on whether logistic regression itself can pass. MB: "Do not publish a susceptibility score unless the validation gate defined in the research report is satisfied." (MB §5, L229)

⚠ Discrepancy (to be resolved in DECISIONS.md): **where gated scores appear.** RR names "the Risk Intelligence page" (RR §9, L370) or "the Risk page" (RR Executive summary, L27; RR §21, L918) and plans a "Risk (expert assessments first)" page (RR §16, L780). PP names the "Assessments" view, "called Assessments rather than Risk because Project Bajra does not compute risk" (PP §4.1, L676; PP FR-09, L694). MB names a module "F. Experimental Risk Research", kept "separate from operational warnings" (MB §7, L359-365).

Points on which the documents agree:

- Planned gate date: 30 July 2027 (RR §16, L766; PP §3.5.3, L586).
- Until the gate is passed, scores stay in the Research Lab (RR §14.2, L625; RR §21, L918; PP §4.7, L867).
- If passed, scores are "presented as a relative ranking among inventoried lakes, labelled 'predicted' and shown with their intervals; they will not be described as outburst probabilities" (PP §3.5.3, L586); RR's planned layer would show a lake symbol by percentile with an uncertainty ring (RR §14.2, L625).
- If no model passes, the result is reported as a negative finding (RR §9, L370; PP §3.5.3, L586).
- The structured expert judgements give the experiment an independent comparison (RR §10.1, L395; PP §3.3.2, L510).

*Implementation status:* all Module C methods: Planned (M6, after the core data pipeline works); not implemented. Gate C: not evaluated.

## 8. Module D: environmental conditions (unscheduled, deferred)

**Name.** RR changed the brief's "Environmental trigger monitoring" to "Environmental conditions" and limited it to baseline anomalies: "No ground truth for triggers; coarse reanalysis; easy to read as a forecast" (RR §20.1, L872). RR §9 heads the module "Module D: environmental anomalies" (RR L372).

**Schedule.** MB defines no milestone for Module D (MB §9, L406-516), so it is unscheduled (deferred). MB's database list includes an environmental-observations table (MB §8, L389).

⚠ Discrepancy (to be resolved in DECISIONS.md): **Module D scheduling.** RR specifies the module (RR §9, L372-377) and lists "Module D baselines" among the phase 4 deliverables (RR §16, L778); RR postpones only "Environmental anomaly badges beyond simple baseline percentiles" (RR §21, L919) and says Modules C and D "can slip without delaying" the MVP (RR §16, L771). PP deliberately defers meteorological data to "a later phase, in which they would be presented only as descriptive anomalies" (PP §3.3.1, L492) and lists "descriptive weather and climate anomalies" as postponed (PP §6.2, L1008). MB has no Module D milestone.

**Method as specified in RR (not scheduled):**

- [R] "Compute standardised anomalies and percentiles against a 1991–2020 baseline for temperature, precipitation and snow cover (ERA5-Land, GPM IMERG, MODIS), plus lake-area and lake-ice anomalies from Modules A and B." (RR §9, L374)
- [R] "Use Isolation Forest (Liu et al., 2008) only to explore multivariate oddities, and review every flag by hand." (RR §9, L375)
- [E] "There is no ground truth for trigger conditions, and outbursts are so rare that any alert rule would have very low precision." [P] A 2026 preprint reports some timing signal in antecedent weather (ROC 0.73–0.83), "which is far from an operational forecast" (RR §9, L376).
- Display: a badge on the lake "with the baseline stated", off by default (RR §14.2, L626).
- Validation: "Case-study plausibility only" (RR §9, L341; VALIDATION_PLAN.md §6).

| Dataset | Years, resolution | Limitation | Source |
| --- | --- | --- | --- |
| ERA5-Land | 1950 onward; about 9 km; hourly | "Too coarse for steep terrain; biased at high elevation" | RR §6, L249 |
| GPM IMERG | 2000 onward; about 10 km; 30 minutes | "Underestimates orographic rain" | RR §6, L250 |
| MODIS snow cover (MOD10A1) | 2000 onward; 500 m; daily | "Cloud gaps; coarse" | RR §6, L251 |
| DHM station records | Varies by station; point gauges | "Sparse above 4,000 m; access by request" | RR §6, L252 |

RR gives a 1991–2020 baseline (RR §9, L374) but lists GPM IMERG and MODIS MOD10A1 from 2000 (RR §6, L250-251); how the baseline is formed for those variables is Not specified in the project documents. How lake-ice anomalies are defined is also Not specified.

**Wording (binding whenever Module D is built):**

| Allowed | Disallowed |
| --- | --- |
| "temperature over the past 10 days was in the 98th percentile for this lake since 1991" (RR §9, L377) | "elevated GLOF risk this week" (RR §9, L377) |
| "Unusual against the 1991–2020 baseline" (RR "Risk vocabulary", L56) | "trigger detected" (RR L56; PP §4.9, L912); "danger level" (PP §4.9, L912) |

*Implementation status:* Unscheduled (deferred); not implemented.

## 9. Module E: exposure

[R] Feasibility "High for overlays; low for own hydraulics"; ground truth "Published model outputs; field-checked assets"; main risk "Treating a screening envelope as a flood forecast" (RR §9, L342). MB: "Use published flood-scenario extents in the first phase. Do not independently invent flood extents. Do not claim that an asset inside a scenario footprint will necessarily be damaged. Independent hydraulic modelling using HEC-RAS 2D or r.avaflow is deferred to a later phase with appropriate hydrological supervision." (MB §5, L233-239). "Every result must identify the source scenario." (MB §7, L337)

### 9.1 Published scenario extents first

- [R] "Phase 1: digitise or request the published scenario extents for the three lakes (Kayastha and Maskey, 2024; Sattar et al., 2021; Somos-Valenzuela et al., 2015) and overlay field-checked assets. Every layer names its source model and scenario." (RR §9, L381)
- PP: scenario files "will be requested from the authors of the published studies. Where they cannot be obtained, extents will be digitised from published figures and their positional error stated. All scenario layers will carry the label 'Simulated scenario, not a forecast'." (PP §3.6, L618). Depths or arrival times at an asset are reported "only where the published study provides them" (PP §3.6, L616).
- Scenarios carry the class `simulated` and a source type of published or experimental (RR §13, L538; PP Table 3.4, L526).

⚠ Discrepancy (to be resolved in DECISIONS.md): **published scenario sources for phase 1.** RR lists Kayastha and Maskey (2024), Sattar et al. (2021) and Somos-Valenzuela et al. (2015), one per lake (RR §9, L381). PP lists Kayastha and Maskey (2024), Lala et al. (2018) and Somos-Valenzuela et al. (2015), with no Lower Barun study (PP Table 3.2, L486). This follows from the Lower Barun scope discrepancy (§2.1).

Published scenarios named in the documents (these are published results, not Project Bajra results):

| Lake | Study | What it modelled, as recorded in RR | Source |
| --- | --- | --- | --- |
| Tsho Rolpa | Kayastha and Maskey (2024) | Froehlich (1995) peak estimate, NWS-BREACH hydrograph and 2D HEC-RAS on the 2015 ALOS PALSAR RTC DEM; 20 m breach peaks at 8,198 m³/s, 40 m breach at 26,662 m³/s, 20 m breach 40 years on at 10,662 m³/s | RR Appendix A6, L1110 |
| Imja Tsho | Somos-Valenzuela et al. (2015) | Two-dimensional debris-flow model; impact at Dingboche for lowering of about 3 m, 10 m and 20 m | RR Appendix A6, L1103 |
| Imja Tsho | Lala et al. (2018) | RAMMS and BASEMENT process chain; neither modelled case flooded outside the river channel at downstream villages | RR Appendix A6, L1104 |
| Lower Barun | Sattar et al. (2021) | HEC-RAS for six settlements (peak discharge and arrival times); RR records "Full text not accessed" | RR §5.1, L200 and L207; RR Appendix B, L1194 |
| Lower Barun | Combined Upper and Lower Barun outburst study (2023) | Combined flow could exceed 85 km, inundating 60 buildings, motorable bridges and Arun hydropower infrastructure | RR Appendix A6, L1122 |

GIS files for the Tsho Rolpa, Imja and Lower Barun scenarios are to be requested (RR §21, L929; PP §7.2, L1049). [R] If they cannot be obtained as GIS files: "Digitise from figures with stated positional error; label any own screening 'experimental'" (RR §20.2, L886).

*Implementation status:* published scenario ingestion and scenario provenance: Planned (M5); not implemented.

### 9.2 Asset overlays

- Assets from OpenStreetMap, the Department of Electricity Development's hydropower project lists and the field inventory are combined into one layer "that records each asset's source and whether it was field-verified" (PP §3.6, L614; RR §9, L381).
- "Assets will be overlaid on the published scenario extents for each lake, and counts will be reported for each scenario, labelled with the model, the breach assumptions and the source publication." (PP §3.6, L616)
- Permitted claim: counts of assets inside a named, published footprint (RR L53; PP L177). Not permitted: that an asset inside a footprint "will necessarily be damaged" (MB §5, L237).
- Imja Tsho exposure "depends on obtaining the published scenario files and will use OpenStreetMap assets without fieldwork" (PP §1.6, L234).

| Exposure dataset | What it gives | Licence | Source |
| --- | --- | --- | --- |
| OpenStreetMap | Roads, bridges, buildings, settlements | ODbL (share-alike for derived databases) | RR §8.4, L323 |
| GHSL built-up surface (R2023A) | 100 m built-up area in five-year epochs, 1975–2030 | CC BY 4.0 | RR §8.4, L324 |
| WorldPop or GHSL population grids | Gridded population estimates | CC BY 4.0 | RR §8.4, L325 |
| Building-footprint layers (Microsoft, Google) | Machine-detected footprints | "Check Nepal coverage and licence" | RR §8.4, L326 |
| HydroSHEDS / HydroRIVERS | River network | "Check licence terms" | RR §8.4, L327 |
| Department of Electricity Development licences | Hydropower projects by stage | Public lists; coordinates may need digitising | RR §8.4, L328 |

*Implementation status:* infrastructure datasets, spatial overlays and exposure calculations: Planned (M5); not implemented.

### 9.3 Exposure change by epoch

- [R] RR: "count buildings and built-up area inside each published footprint for 2000, 2010, 2020 and 2025 using GHSL epochs and OpenStreetMap" (RR §9, L382).
- PP: for RQ4, "built-up surface from GHSL will be compared inside the footprints and across the rest of Dolakha district between 2000 and 2018. Because the GHSL layers are interpolated between observed years and extrapolated after 2018 (Pesaresi, 2023), later epochs will not be treated as observations, and the present-day situation will come from OpenStreetMap and the field inventory instead." At 100 m, GHSL "will be used for change ratios rather than for counting buildings" (PP §3.6, L616). PP gives the observed years as 1975, 1990, 2000, 2014 and 2018 (PP Table 3.2, L488).

⚠ Discrepancy (to be resolved in DECISIONS.md): **exposure epochs and the use of GHSL.** RR uses GHSL epochs 2000, 2010, 2020 and 2025 to count buildings and built-up area (RR §9, L382; RQ4 2000–2025 and H4 2000–2020, RR §11, L442). PP limits GHSL to change ratios for 2000–2018 and does not treat later epochs as observations (PP §3.6, L616; H4, PP §1.3, L206; SO5, PP L225).

*Implementation status:* Planned (M5†: "Exposure calculations"); not implemented.

### 9.4 HAND screening

- [R] "Experimental screening: a HAND-based envelope (Nobre et al., 2011) marks land within set heights above the channel, labelled 'screening, not a flood model'." (RR §9, L383)
- The height thresholds, the DEM used and the information class of the envelope are Not specified in the project documents.

⚠ Discrepancy (to be resolved in DECISIONS.md): **HAND screening scope.** RR proposes an experimental HAND envelope (RR §9, L383; RR §20.2, L886). MB: "Use published flood-scenario extents in the first phase. Do not independently invent flood extents." (MB §5, L233-235). PP limits exposure to published scenarios and does not mention HAND screening (PP §1.6, L236; PP §3.6, L616).

*Implementation status:* not in MB §9; scope unresolved; not implemented.

### 9.5 Empirical peak-discharge ranges

- [R] "Empirical peak-discharge formulas show only order-of-magnitude ranges (Walder and O'Connor, 1997); one Tsho Rolpa study spans 7,759 to 90,296 m³/s." (RR §9, L383; Shrestha et al., 2012, in RR Appendix A6, L1111)
- PP cites the same range and concludes: "A range that wide is why modelled outbursts must be presented as scenarios, not forecasts." (PP §2.7, L327)
- Whether Project Bajra computes empirical estimates itself or only reports published ranges is Not specified in the project documents.

*Implementation status:* not in MB §9; not implemented.

### 9.6 Own hydraulic modelling (deferred)

- [R] "Own hydraulic modelling (HEC-RAS 2D or r.avaflow, Mergili et al., 2017) waits for phase 2 and a supervising hydrologist." (RR §9, L384). RR's reason for not showing own depth and velocity layers: they need "validated hydraulic outputs; common 2D models also ignore dam erosion and sediment" (RR §20.1, L873).
- MB: deferred "with appropriate hydrological supervision" (MB §5, L239). PP: "dam-breach and hydraulic flood modelling" out of scope, "so that depth and velocity are shown only where published studies provide them" (PP §1.6, L236; PP §6.2, L1008).

*Implementation status:* Deferred (phase 2); not implemented.

## 10. Original data collection

[R] Five parts, in priority order: expert-annotated lake outlines, structured expert judgements, a downstream infrastructure inventory, a community preparedness survey and key-informant interviews (RR §10, L388; PP §3.3.2, L496). No data have been collected.

### 10.1 Components

| # | Component | Information class | Sample | Instrument | Quality control | Feeds |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Expert-annotated lake outlines | Remote-sensing derived, expert-reviewed (RR L394; PP L502) | About 600 lake-dates across 30+ lakes, stratified by sensor, season and condition (clear, shadow, ice, turbid, cloud edge) (RR L394); PP: minimum 400 (PP L502) | QGIS with a versioned annotation guideline; two annotators plus a glaciologist adjudicator | Two independent annotators; adjudication of disagreements above a set IoU threshold; agreement reported (RR §10.6, L429; PP L502) | Module A training and test sets (RR); RQ1 and RQ2 (PP) |
| 2 | Structured expert judgements | Expert assessment | 8–15 glaciologists and hydrologists (DHM, ICIMOD, universities) | IDEA protocol: investigate, discuss, estimate, aggregate (Hemming et al., 2018) | "Individual estimates recorded before group discussion" (PP L503) | Feature priorities and an independent comparison for Module C (RR L395); RQ3 (PP L503) |
| 3 | Downstream infrastructure inventory | "Measured physical observation" (RR L396); "Observed" (PP L504) | Every bridge, hydropower component, school, health post and riverside building within the published flood footprint of the pilot corridor | Mobile form with GNSS, photos and laser-rangefinder heights above the channel | GNSS accuracy per point; photos for every asset; 10% re-measured by a second team member (RR §10.6, L431; PP L504) | Module E and corrections to OpenStreetMap (RR L396); RQ4 (PP L504) |
| 4 | Community preparedness survey (conditional on ethics approval) | Community-reported | Households stratified by settlement and height above the river; about 360 (PP L505) | Offline form (KoboToolbox or ODK Collect) in Nepali, with local-language support | See VALIDATION_PLAN.md §7 | RQ5 (RR §11, L443; PP L505); "the Exposure page in aggregate only" (RR L397) |
| 5 | Key-informant interviews (conditional) | "Community-reported and expert" (RR L398; PP L506) | Ward officials, teachers, health workers, hydropower safety staff, DHM gauge readers | Semi-structured guide; anonymised transcripts | "A second researcher reviews the coding" (PP L506) | Context for the survey and for design (RR L398; PP L506) |

⚠ Discrepancy (to be resolved in DECISIONS.md): **which research question the survey serves.** RR §10.1 says the community survey feeds "Research question 4; the Exposure page in aggregate only" (RR L397), while RR §11 assigns the community survey to RQ5 (RR L443) and PP assigns it to RQ5 (PP Table 3.3, L505). RQ4 in both documents concerns built-up change inside flood footprints (RR L442; PP L206).

### 10.2 What feeds physical analysis, and what never does

- "Only the first three feed physical analysis; survey and interview data describe people's knowledge and never count as evidence about a lake." (RR §10, L388; PP §3.3.2, L496)
- The survey never asks for "names, exact household coordinates, ethnicity or caste unless a research question requires it, or opinions about whether the lake is about to burst used as evidence" (RR §10.3, L411; PP §3.9, L658).
- The survey asks about awareness of GLOF hazard, warning signals and their sources, trust in each source, evacuation routes and safe places, past floods, evacuations and false alarms, phone and radio access, and preferred warning channels (RR §10.3, L410).

### 10.3 Annotation protocol

- Difficult conditions (shadowed, partly frozen, turbid and cloud-edge scenes) are deliberately over-represented across all sensors (PP §3.3.2, L508).
- "A versioned guideline will define what counts as the lake, including surface ice, connected ponds and the minimum mapping unit, and each outline will record the guideline version used. Annotators will work independently without seeing model output, and test lakes will be fixed before model development begins." (PP §3.3.2, L508; RR §10.6, L429)
- Next steps named in RR: "Draft annotation guideline v0.1 and pilot it on 20 lake-dates" (RR §21, L931). MB: "Do not fabricate annotations. Build the annotation workflow and begin with a small manually verified pilot dataset." (MB §9, L479)
- [R] Annotation risk: "Start in January; prioritise hard cases; accept 400 lake-dates as a floor" (RR §20.2, L885).

*Implementation status:* annotation format and ingestion: Planned (M3); not implemented. No annotations exist.

### 10.4 Structured expert judgement (IDEA)

"In the IDEA protocol, experts estimate individually, discuss, then revise privately, which limits the influence of dominant voices (Hemming et al., 2018). They will rate candidate lake attributes and rank a sample of lakes without seeing ICIMOD's ranks or any model output, giving the susceptibility experiment an independent comparison." (PP §3.3.2, L510). PP lists expert judgements as "subject to ethics approval" (PP Table 6.1, L1000).

### 10.5 Infrastructure inventory

"Every listed asset inside a published footprint in the field corridor will be recorded, not sampled, together with its height above the channel, because exposure depends on height as much as on distance from the river." (PP §3.3.2, L512). Photographs are shown "without identifiable people" (PP FR-11, L696). The inventory is to be shared with the rural municipality and DHM (RR §10.4, L420; PP §3.9, L662).

### 10.6 Ethics, consent and privacy (brief)

- No participant contact before institutional ethics approval (RR §10.4, L415; PP §3.9, L654). Application in December 2026, approval targeted for 1 March 2027 (PP §3.9, L654; RR §16, L763).
- Consent read aloud in Nepali or the local language with a written copy offered; oral consent recorded without a signature; adults only; withdrawal at any time (RR §10.4, L417; PP §3.9, L656).
- [E] Nepal's Individual Privacy Act, 2075 (2018) generally requires consent and has a research exception; [A] confirm current requirements with the ethics committee (RR §10.4, L416; PP §3.9, L658).
- Responses under random IDs; any contact list in a separate encrypted file deleted when the study ends (RR §10.4, L418; PP §3.9, L658). Cells with fewer than five respondents are not published (RR §10.4, L418; PP §3.9, L658; PP NFR-06, L716). Survey microdata live in a restricted store the API cannot reach (RR §12, L473 and L520; PP §3.9, L658; MB §8, L404).
- ⚠ Discrepancy (to be resolved in DECISIONS.md): **aggregation level of published survey results.** RR: "Publish only settlement- or ward-level aggregates" (RR §10.4, L418). PP: "only settlement-level aggregates with at least five respondents per cell will be published" (PP §3.9, L658); PP NFR-06 names no level ("aggregates with at least five respondents per cell", PP §4.3, L716). MB says that community survey microdata must be kept separate from public application data (MB §8, L404) and does not specify an aggregation level.
- FAIR principles for physical data and CARE principles for community data (RR §10.4, L419; PP §3.9, L658).
- Enumerators do not offer hazard predictions and refer questions to DHM and the local authorities (PP §3.9, L660).
- Field safety: no lake-shore visits without acclimatisation, a trained guide and a satellite communicator (PP adds insurance covering evacuation); downstream fieldwork first (RR §10.5, L425; PP §3.9, L664). Protected-area permission is needed ([A], RR §10.5, L424); PP plans no drone flights (PP §3.9, L664).

*Implementation status:* fieldwork is not a software milestone; no fieldwork has started.

## 11. Known limitations and deferred methods

### 11.1 Known limitations

| Area | Limitation | Source |
| --- | --- | --- |
| Satellite record | Monsoon cloud removes most observations between June and September; few clear Landsat scenes before 2000; Landsat 7 scan-line gaps after May 2003; the early part of each history will be sparse and less precise | PP §1.7, L240; RR §6, L241-242 |
| Small lakes | 30 m pixels cannot reliably resolve lakes under about 0.01 km²; Landsat MSS too coarse for small lakes | RR §1.6, L111; RR §6, L243; PP §1.7, L240 |
| Confounders | Terrain shadow, lake ice and snow, turbid water and mixed pixels can be misread as water or land | RR §9, L338 and L346; PP §2.3, L282 |
| Seasonal bias | A changing seasonal mix of scenes between decades can masquerade as a long-term trend | PP §2.3, L284 |
| Cloud masks | Cloud Score+ removes cloud only partly and is imperfect over bright snow and ice | PP §2.3, L282; PP Table 3.2, L478 |
| Reference outlines | Interpretations, not ground truth; annotator agreement caps demonstrable accuracy | PP §1.7, L242; PP Table 3.6, L638 |
| Published area series | Combine different sensors, methods and lake definitions (for example Amphulapche Lake reported separately at Imja) | PP §2.4, L290 |
| Terrain | Copernicus DEM (2011–2015) predates some lake growth and is a surface model | RR §7, L264 and L268; PP §1.7, L242 |
| Lake volume | Cannot be measured from optical imagery or a DEM | RR §7, L282 |
| Flood scenarios | Few, dependent on breach assumptions, possibly available only as figures (digitising adds positional error); they describe what could happen, not predictions | PP §1.7, L244; RR §20.2, L886 |
| Empirical discharge | Order-of-magnitude ranges only (7,759 to 90,296 m³/s at Tsho Rolpa) | RR §9, L383; PP §2.7, L327 |
| Exposure layers | GHSL interpolated between observed years and extrapolated after 2018; 100 m resolves narrow valley floors poorly; OpenStreetMap completeness varies | PP §3.6, L616; PP Table 3.2, L487-488 |
| Susceptibility labels | Scarce and partly circular; a positive result would show agreement with expert judgement, not ability to anticipate outbursts | PP §1.7, L244; RR §9, L362 |
| Spatial leakage | Random splits inflate skill; [P] a 2026 preprint finds scores near 0.9 falling to 0.54–0.76 against matched controls | RR §9, L366; PP §1.2, L189 |
| Environmental data | No ground truth for triggers; reanalysis too coarse for steep terrain and biased at high elevation; IMERG underestimates orographic rain; MODIS has cloud gaps | RR §6, L249-251; RR §9, L376 |
| Hazard scope | Lake-only framing; the deadliest recent event (Rasuwa, 2026) began without a lake | RR §20.1, L878; PP §1.6, L236 |
| Dependencies | Ethics approval, permission for the Gaurishankar Conservation Area, access to the 2019 Tsho Rolpa data and published model outputs, a glaciologist to review annotations | PP §1.7, L246 |
| Team | [A] Three to four part-time students for about ten months | PP §1.7, L246; RR §16, L727 |
| Transferability | "Findings from two lakes in the Koshi basin will not automatically transfer to lakes in different climatic or geological settings." | PP §1.7, L246 |
| Hardware | Development may run on a modest laptop (8 GB RAM, RTX 2050 with 4 GB VRAM); prefer classical machine learning and avoid requiring a GPU for the core pipeline | MB §4, L130-142 |

### 11.2 Deferred methods

| Method | Position in the documents | Condition for revisiting | Sources |
| --- | --- | --- | --- |
| U-Net segmentation | Not in the MVP; a phase 2 option | Only if the Random Forest misses the Module A bar on ice or shadow cases and at least several hundred annotated chips exist | RR §9, L351; RR §20.1, L875; RR §21, L921; PP §1.6, L236; PP §3.5.1, L558; PP §6.2, L1008 |
| PyTorch or TensorFlow | Not used unless a later, justified experiment requires them | A justified research experiment | MB §3, L105 |
| Sentinel-1 radar water mapping | Phase 2 option, "triggered by the Module A gate"; needs slope correction in steep terrain | Module A gate outcome | RR §6, L237 and L244; RR §20.1, L875; RR §21, L921; PP §1.6, L236; PP §6.2, L1008 |
| NISAR L-band | Phase 2: deformation of moraines and slopes; products still being validated | Phase 2 | RR §6, L245; RR §21, L921 |
| Corona and Hexagon film | Postponed; manual orthorectification, no spectral bands | Not specified in the project documents | RR §6, L246; RR §21, L921 |
| Own hydraulic modelling (HEC-RAS 2D, r.avaflow); own depth and velocity layers | Phase 2 | A supervising hydrologist | RR §9, L384; RR §20.1, L873; RR §21, L920; MB §5, L239; PP §1.6, L236; PP §6.2, L1008 |
| Alerts, notifications and user accounts | Excluded from the MVP; never a warning product | None stated | RR §21, L922; PP §1.6, L236; PP §4.1, L674; MB §1, L34 |
| Regional scaling | Postponed beyond the three basins (RR) or beyond the lakes in PP §1.6 (PP) | Not specified in the project documents | RR §21, L922; PP §6.2, L1008 |
| Slope deformation (InSAR) and cascade research | A later research track with specialists | Specialist support | RR §4, L176; RR §20.1, L878; PP §1.6, L236; PP §2.8, L344 |
| Environmental anomalies (Module D) | Unscheduled (deferred); see the discrepancy in §8 | Not specified in MB | RR §21, L919; PP §6.2, L1008 |
| Seismic information as a trigger input | Not a model feature; earthquake catalogue context only | None stated | RR §20.1, L874 |
| Vulnerability and risk indices | Not modelled or computed | None stated | RR "Risk vocabulary", L54-55; PP §1.6, L236 |
| Lake volume beyond published bathymetry | Out of scope | None stated | RR §7, L282; PP §1.6, L236 |
| Lower Barun analysis | See the discrepancy in §2.1 | After its planned lowering (RR) | RR §5.3, L232; PP §6.2, L1008 |

## 12. Implementation status

Nothing in this table has been implemented, run or validated. † marks a milestone inferred from the closest MB §9 item; it needs confirmation.

| Method | Module | MB milestone | Status |
| --- | --- | --- | --- |
| Lake schema, lake records with ICIMOD and GLO identifiers | Foundation | M1 | Planned (M1); not implemented |
| Study-area geometry (AOI buffer) | Foundation | M1 | Planned (M1); not implemented |
| Geometry storage in EPSG:4326 | Foundation | M1† | Planned (M1†); not implemented |
| Scientific DEM registration (name, version, checksum) | A, C, E | Not named in MB §9 | Not implemented |
| Slope, aspect, hillshade per scene, cast-shadow mask | A | M3† | Planned (M3†); not implemented |
| "Surface may have changed" masking and flag | A, C, E | Not named in MB §9 | Not implemented |
| Scene discovery; Landsat and Sentinel-2 metadata ingestion | A | M2 | Planned (M2); not implemented |
| Cloud and shadow masking (Cloud Score+; Landsat QA band) | A | M2 | Planned (M2); not implemented |
| NDWI and MNDWI | A | M2 | Planned (M2); not implemented |
| NDSI (disputed, §5.7) | A | Not named in MB §9 | Not implemented |
| Fixed-threshold NDWI and MNDWI baselines | A | M2 | Planned (M2); not implemented |
| Per-scene Otsu threshold within the lake buffer | A | M2 | Planned (M2); not implemented |
| Raster and polygon output; processing metadata | A | M2 | Planned (M2); not implemented |
| Reference-observation selection and flagged observations | A, B | M4† | Planned (M4†); not implemented |
| Annotation format and ingestion | A | M3 | Planned (M3); not implemented |
| Random Forest water classifier with DEM-modelled illumination | A | M3 | Planned (M3); not implemented |
| Model versioning and model cards | A, C | M3 | Planned (M3); not implemented |
| Leave-one-lake-out validation; metrics and evaluation reports | A | M3 | Planned (M3); not implemented |
| Confidence score and condition flags | A | M3† | Planned (M3†); not implemented |
| QA rules and human review queue | A | Not named in MB §9 | Not implemented |
| Geodesic area and area uncertainty | A, B | M4 | Planned (M4); not implemented |
| Gate A decision | A | M3† | Not evaluated |
| Historical observation records; per-scene series 1988–2026 | B | M4 | Planned (M4); not implemented |
| Epoch change with propagated uncertainty | B | M4 | Planned (M4); not implemented |
| Theil–Sen slope | B | M4 | Planned (M4); not implemented |
| Mann–Kendall test with autocorrelation check | B | M4 | Planned (M4); not implemented |
| Change-point analysis (PELT in PP) | B | M4 | Planned (M4); not implemented |
| Sudden-loss flag sent to manual review | B | M4† | Planned (M4†); not implemented |
| Historical charts | B | M4 | Planned (M4); not implemented |
| Published scenario ingestion with provenance | E | M5 | Planned (M5); not implemented |
| Infrastructure datasets (OpenStreetMap, hydropower lists, field inventory) | E | M5 | Planned (M5); not implemented |
| Spatial overlays and exposure counts per scenario | E | M5 | Planned (M5); not implemented |
| Exposure change by epoch (GHSL, OpenStreetMap) | E | M5† | Planned (M5†); not implemented |
| HAND screening envelope (disputed, §9.4) | E | Not in MB | Not implemented; scope unresolved |
| Empirical peak-discharge ranges | E | Not in MB | Not implemented |
| Own hydraulic modelling (HEC-RAS 2D, r.avaflow) | E | Deferred (phase 2) | Deferred; not implemented |
| Susceptibility feature extraction and the two label designs | C | M6 | Planned (M6); not implemented |
| Prevalence and rule baselines | C | M6 (not in MB §5 list, §7.4) | Planned (M6); not implemented |
| L2 logistic regression, shallow decision tree, Random Forest, XGBoost | C | M6 | Planned (M6); not implemented |
| Spatial cross-validation with PR-AUC and bootstrap intervals | C | M6 | Planned (M6); not implemented |
| SHAP and area of applicability | C | M6 | Planned (M6); not implemented |
| Gate C decision | C | M6 | Not evaluated |
| Baseline anomalies (ERA5-Land, GPM IMERG, MODIS; lake area and ice) | D | Unscheduled (deferred) | Not implemented |
| Isolation Forest exploration | D | Unscheduled (deferred) | Not implemented |
| Expert annotation fieldwork, IDEA elicitation, infrastructure inventory, survey, interviews | Original data | Not software milestones | Not started |
| Full integration and scientific validation | All | M7 | Planned (M7); not implemented |
| U-Net, Sentinel-1, NISAR, Corona and Hexagon, alerts, regional scaling | Deferred | Not in MB milestones | Deferred; not implemented |

## Appendix: discrepancies raised in this document

Each item is marked in the text with "⚠ Discrepancy (to be resolved in DECISIONS.md)".

1. Risk-vocabulary definitions (§1.5).
2. Lower Barun's place in RQ1 and the MVP (§2.1).
3. NDSI as a Random Forest feature (§5.7).
4. Classifier term of the area uncertainty (§5.8).
5. Positive controls for change detection (§6.6).
6. Expert-emulation label and prevalence (§7.2).
7. MB's susceptibility model list (§7.4).
8. Spatial validation scheme for Module C (§7.5).
9. Gate C definition (§7.9).
10. Where gated susceptibility scores appear (§7.9).
11. Module D scheduling (§8).
12. Published scenario sources for phase 1 (§9.1).
13. Exposure epochs and the use of GHSL (§9.3).
14. HAND screening scope (§9.4).
15. Which research question the survey serves (§10.1).
16. Aggregation level of published survey results (§10.6).

Further discrepancies on hypotheses, the Gate A area-error statistic and the gate calendar are recorded in VALIDATION_PLAN.md.
