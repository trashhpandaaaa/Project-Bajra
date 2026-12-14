# Project Bajra: An AI-Powered Geospatial Intelligence System for Glacial Lake Monitoring and GLOF Susceptibility Assessment in Nepal

An undergraduate project proposal submitted in partial fulfilment of the requirements for the degree of [Degree programme]

**Project category:** Artificial Intelligence and Machine Learning / Geospatial Information Systems

**Study area:** Nepal. Pilot lake: Tsho Rolpa (Dolakha). Benchmark lake: Imja Tsho (Solukhumbu). Future expansion: Lower Barun (Sankhuwasabha).

- **Submitted by:** [Student name 1] ([Registration number]); [Student name 2] ([Registration number]); [Student name 3] ([Registration number]); [Student name 4] ([Registration number])
- **Supervisor:** [Supervisor name and title]
- **Department and college:** [Department], [College name]
- **Affiliated university:** [University name]
- **Submission date:** [Day Month Year]
- **Document status:** Draft for supervisor review, December 2026

---

## Declaration

[Placeholder. Replace with the declaration wording required by the college. Suggested wording follows.]

We declare that this proposal is our own work, that all sources used in it have been acknowledged and referenced, and that it has not been submitted for assessment at this or any other institution.

[Statement on the use of generative AI tools in preparing this proposal, as required by the college's academic integrity policy.]

| Name | Registration number | Signature | Date |
| --- | --- | --- | --- |
| [Student name 1] | [Number] | | |
| [Student name 2] | [Number] | | |
| [Student name 3] | [Number] | | |
| [Student name 4] | [Number] | | |

## Acknowledgements

[Placeholder, to be completed by the project team.]

## Abstract

Glacial lakes in the Nepal Himalaya have grown rapidly as glaciers have thinned and retreated, and Nepal has been affected by more than twenty glacial lake outburst floods (GLOFs) since the late 1970s. Lakes are now mapped regularly: ICIMOD has produced inventories since 2001, and the Glacial Lake Observatory publishes annual lake outlines for Nepal for 2017–2024. What these products do not provide is a lake-level record that states how reliable each measurement is. Annual composites hide the scene-to-scene effects of terrain shadow, lake ice, turbid water and mixed pixels, and machine-learning susceptibility models are rarely tested on spatially independent data.

Project Bajra is a proposed research and software project that addresses this narrower gap. Its primary research question asks how accurately an open, automated Sentinel-2 and Landsat pipeline can reconstruct per-scene area histories of Tsho Rolpa (the pilot lake) and Imja Tsho (the benchmark) from 1988 to 2026, and which Himalayan confounders drive its errors. We will create an expert-reviewed reference set of about 600 annotated lake-dates, compare NDWI and MNDWI threshold baselines with a Random Forest classifier that uses DEM-modelled illumination, and analyse the resulting series with Theil–Sen trends, Mann–Kendall tests and change-point detection. Secondary work will overlay field-verified infrastructure on published flood scenarios below Tsho Rolpa, and will run a pre-specified, spatially validated susceptibility experiment (logistic regression, Random Forest and XGBoost, interpreted with SHAP) whose scores reach users only if they pass a stated performance gate. A web platform built with Next.js, FastAPI, PostGIS and Mapbox GL JS will present the results in an interactive 3D terrain view, with every layer labelled by the kind of information it contains.

Project Bajra is not an early-warning system and does not forecast when a lake will burst. Its intended contribution is a reproducible, uncertainty-aware record of lake change and downstream exposure that complements existing inventories and monitoring programmes.

**Keywords:** glacial lake outburst flood; remote sensing; Random Forest; measurement uncertainty; geospatial web platform; Tsho Rolpa; Nepal

## Table of Contents

- [Declaration](#declaration)
- [Acknowledgements](#acknowledgements)
- [Abstract](#abstract)
- [List of Figures](#list-of-figures)
- [List of Tables](#list-of-tables)
- [List of Abbreviations](#list-of-abbreviations)
- [Chapter 1: Introduction](#chapter-1-introduction)
  - [1.1 Background](#11-background) · [1.2 Problem Statement](#12-problem-statement) · [1.3 Research Questions](#13-research-questions) · [1.4 General Objective](#14-general-objective) · [1.5 Specific Objectives](#15-specific-objectives) · [1.6 Scope of the Project](#16-scope-of-the-project) · [1.7 Limitations of the Project](#17-limitations-of-the-project) · [1.8 Significance of the Project](#18-significance-of-the-project)
- [Chapter 2: Literature Review](#chapter-2-literature-review)
  - [2.1 Scientific Background of GLOFs](#21-scientific-background-of-glofs) · [2.2 Glacial Lake Monitoring Techniques](#22-glacial-lake-monitoring-techniques) · [2.3 Satellite-Based Water Detection](#23-satellite-based-water-detection) · [2.4 Historical Lake Area Change Detection](#24-historical-lake-area-change-detection) · [2.5 Machine Learning in Geospatial and Environmental Analysis](#25-machine-learning-in-geospatial-and-environmental-analysis) · [2.6 Existing Glacial Lake Inventories and Monitoring Systems](#26-existing-glacial-lake-inventories-and-monitoring-systems) · [2.7 Nepal's GLOF Research and Monitoring Context](#27-nepals-glof-research-and-monitoring-context) · [2.8 Research Gaps](#28-research-gaps) · [2.9 Conceptual Framework](#29-conceptual-framework)
- [Chapter 3: Research Methodology](#chapter-3-research-methodology)
  - [3.1 Research Design](#31-research-design) · [3.2 Study Area](#32-study-area) · [3.3 Data Collection](#33-data-collection) · [3.4 Data Preprocessing](#34-data-preprocessing) · [3.5 Proposed AI/ML Techniques](#35-proposed-aiml-techniques) · [3.6 Geospatial Analysis](#36-geospatial-analysis) · [3.7 System Development Methodology](#37-system-development-methodology) · [3.8 Model Evaluation](#38-model-evaluation) · [3.9 Ethical Considerations](#39-ethical-considerations)
- [Chapter 4: System Analysis and Design](#chapter-4-system-analysis-and-design)
  - [4.1 Proposed System Overview](#41-proposed-system-overview) · [4.2 Functional Requirements](#42-functional-requirements) · [4.3 Non-functional Requirements](#43-non-functional-requirements) · [4.4 System Architecture](#44-system-architecture) · [4.5 Data Flow](#45-data-flow) · [4.6 Database Design](#46-database-design) · [4.7 Machine Learning Pipeline](#47-machine-learning-pipeline) · [4.8 Geospatial Architecture](#48-geospatial-architecture) · [4.9 User Interface Design](#49-user-interface-design)
- [Chapter 5: Tools and Technologies](#chapter-5-tools-and-technologies)
- [Chapter 6: Expected Outcomes](#chapter-6-expected-outcomes)
- [Chapter 7: Project Schedule](#chapter-7-project-schedule)
- [Chapter 8: References](#chapter-8-references)
- [Appendix A: Assumptions and Decisions Requiring Supervisor Confirmation](#appendix-a-assumptions-and-decisions-requiring-supervisor-confirmation)

## List of Figures

- Figure 2.1 Conceptual framework of Project Bajra
- Figure 3.1 Research methodology flowchart
- Figure 4.1 System architecture
- Figure 4.2 Data flow for lake observations and exposure analysis
- Figure 4.3 Core entity–relationship diagram
- Figure 4.4 Machine learning pipeline and validation gates
- Figure 4.5 Low-fidelity wireframe of the 3D Explorer
- Figure 7.1 Gantt chart, December 2026 to October 2027

## List of Tables

- Table 1.1 Risk terminology used in this proposal
- Table 1.2 Research questions and hypotheses
- Table 1.3 Specific objectives and measures of achievement
- Table 2.1 Comparison of existing inventories and monitoring systems
- Table 2.2 Research gaps addressed by Project Bajra
- Table 3.1 Study lakes
- Table 3.2 Public and secondary datasets
- Table 3.3 Components of the original dataset
- Table 3.4 Information classes
- Table 3.5 Comparison of AI/ML and statistical methods
- Table 3.6 Evaluation metrics
- Table 4.1 Functional requirements
- Table 4.2 Non-functional requirements
- Table 5.1 Technology stack
- Table 6.1 Expected outcomes and their status
- Table 7.1 Phases and milestones
- Table 7.2 Risks and contingencies

## List of Abbreviations

| Abbreviation | Meaning |
| --- | --- |
| AOI | Area of interest |
| API | Application programming interface |
| CARE | Collective benefit, Authority to control, Responsibility and Ethics (principles for community data) |
| CI | Continuous integration |
| COG | Cloud-optimised GeoTIFF |
| CV | Cross-validation |
| DEM | Digital elevation model |
| DHM | Department of Hydrology and Meteorology, Nepal |
| EECU | Earth Engine compute unit |
| ETM+ | Enhanced Thematic Mapper Plus (Landsat 7) |
| FAIR | Findable, Accessible, Interoperable and Reusable (data principles) |
| FR / NFR | Functional requirement / non-functional requirement |
| GAPHAZ | Standing Group on Glacier and Permafrost Hazards in Mountains |
| GDAL | Geospatial Data Abstraction Library |
| GEE | Google Earth Engine |
| GHSL | Global Human Settlement Layer |
| GLO | Glacial Lake Observatory |
| GLOF | Glacial lake outburst flood |
| GNSS | Global navigation satellite system |
| HMA | High Mountain Asia |
| ICIMOD | International Centre for Integrated Mountain Development |
| IDEA | Investigate, Discuss, Estimate, Aggregate (expert elicitation protocol) |
| IoU | Intersection over Union |
| m w.e. a⁻¹ | Metres of water equivalent per year |
| MNDWI | Modified Normalised Difference Water Index |
| MSI | MultiSpectral Instrument (Sentinel-2) |
| MVP | Minimum viable product |
| NDRRMA | National Disaster Risk Reduction and Management Authority, Nepal |
| NDSI | Normalised Difference Snow Index |
| NDWI | Normalised Difference Water Index |
| NIR / SWIR | Near-infrared / shortwave-infrared |
| OLI | Operational Land Imager (Landsat 8 and 9) |
| OSM | OpenStreetMap |
| PELT | Pruned Exact Linear Time (change-point method) |
| PR-AUC | Area under the precision–recall curve |
| QA | Quality assurance |
| RF | Random Forest |
| RGI | Randolph Glacier Inventory |
| RQ / SO | Research question / specific objective |
| SAR | Synthetic aperture radar |
| SHAP | SHapley Additive exPlanations |
| STAC | SpatioTemporal Asset Catalog |
| TM | Thematic Mapper (Landsat 5) |
| UAV | Uncrewed aerial vehicle |
| UNDRR | United Nations Office for Disaster Risk Reduction |
| UTM | Universal Transverse Mercator |
| WCAG | Web Content Accessibility Guidelines |
| XGBoost | Extreme Gradient Boosting |

---

## Chapter 1: Introduction

### 1.1 Background

Himalayan glaciers are losing ice faster than before: the average rate of loss roughly doubled from −0.22 ± 0.13 m w.e. a⁻¹ in 1975–2000 to −0.43 ± 0.14 m w.e. a⁻¹ in 2000–2016, consistent with regional warming (Maurer et al., 2019). Many large glaciers in Nepal are long, gently sloping and debris-covered, so they thin in place rather than retreat. Meltwater collects in ponds on the lowering ice, and over years to decades the ponds merge into lakes held back by the terminal moraine (Benn et al., 2012; GAPHAZ, 2017). Imja Tsho grew this way from about 0.03 km² of scattered ponds in 1956 to a single lake of about 1.28 km² by 2014 (Haritashya et al., 2018). Worldwide, glacial lake area grew by about 51% between 1990 and 2018 (Shugar et al., 2020).

A glacial lake outburst flood (GLOF) is the sudden release of water stored by a glacier or a moraine dam (GAPHAZ, 2017). In Nepal the usual trigger has been ice or rock falling into a lake and sending a wave over the dam, as at Dig Tsho in 1985 and Langmale in 2017 (Byers et al., 2019; Vuichard & Zimmermann, 1987). The floodwater picks up sediment and can become a debris flow: a 2016 outburst in the Tibetan headwaters of the Bhote Koshi moved boulders up to about 6 m across (Cook et al., 2018).

Nepal had been affected by at least 24 GLOFs by 2011, 10 of them originating in Tibet (International Centre for Integrated Mountain Development [ICIMOD], 2011). Recent events show that the hazard is not confined to large, well-known lakes. In August 2024 a lake of about 0.11 km² in the Thame valley burst and breached a second lake below it; both had been missed by earlier assessments because they were small (Khadka et al., 2026). In July 2025 a supraglacial lake on the Purepu glacier in Tibet drained into the Bhote Koshi–Trishuli valley, damaging hydropower plants in Nepal (Q. Xu et al., 2026; "Rasuwa Flood Likely a GLOF," 2025). On 26 August 2026 a rock-and-ice collapse in the Langtang region sent a debris-laden surge down the same valley, which ICIMOD's preliminary synthesis classifies as a cascading cryospheric event rather than a GLOF (ICIMOD, 2026a); preliminary official figures reported 1,377 deaths and 5,130 people missing by 10 September (Ratopati, 2026). That disaster did not begin at a lake, which matters for how a lake-monitoring system describes its own limits.

The link between warming, lake growth and flood frequency is not simple. Veh et al. (2019) found no credible trend in Himalayan moraine-dam GLOFs since the late 1980s, which have held at about 1.3 a year while lake area grew, whereas Zhang et al. (2023), using a different inventory for the wider Third Pole, report rising frequency since 1980. Harrison et al. (2018) expect global increases in the coming decades, and Zheng et al. (2021) project that GLOF risk across the Third Pole could almost triple as lakes develop. High Mountain Asia already has the world's most exposed population, with about one million people living within 10 km of a glacial lake (Taylor et al., 2023). Lake growth is therefore worth monitoring, but on its own it is not evidence that a particular lake is about to fail.

Lakes such as Tsho Rolpa and Imja Tsho lie above 4,500 m, days from the nearest road, so field measurements are rare, and instruments at lakes are hard to keep running: lake-level updates from Tsho Rolpa stopped in 2018 for lack of a telecommunications link (Mandal, 2018). Free satellite archives, Landsat since the 1980s and Sentinel-2 since 2015, offer a consistent complement that also covers lakes across the border in Tibet. The imagery is imperfect: monsoon cloud hides lakes for months, valley walls cast long winter shadows, lakes freeze, and sediment changes the colour of meltwater. In this proposal, *geospatial intelligence* means combining such observations with terrain, rivers and downstream infrastructure while recording how reliable each one is.

Because GLOF studies often use risk-related terms loosely, this proposal follows the definitions of the United Nations Office for Disaster Risk Reduction (UNDRR, 2017) and the GAPHAZ (2017) technical guidance, summarised in Table 1.1. The distinction affects what Project Bajra may claim. A susceptibility score ranks lakes relative to one another; a flood forecast states when and how a specific event will happen. Project Bajra will produce the former only as a research output and will not attempt the latter.

**Table 1.1** *Risk terminology used in this proposal*

| Term | Definition used | What Project Bajra may claim |
| --- | --- | --- |
| Susceptibility | A relative measure of how likely a hazard is to occur at, or start from, a site (here, a lake), judged from the site's intrinsic and changing characteristics; no time window or magnitude is implied (GAPHAZ, 2017) | "Lake X ranks in the top 10% of inventoried lakes under model M", and only if the model passes its validation gate (Section 3.5.3) |
| Hazard | "A process, phenomenon or human activity that may cause loss of life, injury or other health impacts, property damage, social and economic disruption or environmental degradation" (UNDRR, 2017, "Hazard"); for floods, described along the flow path by extent, depth and velocity | "In published scenario S, the modelled flood reaches settlement V", taken from published studies rather than modelled by Project Bajra |
| Exposure | "The situation of people, infrastructure, housing, production capacities and other tangible human assets located in hazard-prone areas" (UNDRR, 2017, "Exposure") | Counts of assets inside a named, published flood-scenario footprint |
| Vulnerability | "The conditions determined by physical, social, economic and environmental factors or processes which increase the susceptibility of an individual, a community, assets or systems to the impacts of hazards" (UNDRR, 2017, "Vulnerability") | Not modelled; survey data, if collected, describe preparedness only |
| Risk | The potential loss of life, injury or damaged assets in a given period, determined probabilistically from hazard, exposure, vulnerability and capacity (UNDRR, 2017, "Disaster risk") | Not computed |

*Note.* UNDRR uses "susceptibility" within its definition of vulnerability to mean the sensitivity of people and assets to impacts. Project Bajra uses the word only for lakes.

### 1.2 Problem Statement

Nepal does not lack glacial lake data. ICIMOD has published lake inventories since 2001, and its 2020 inventory, prepared with UNDP, mapped 3,624 lakes in the Koshi, Gandaki and Karnali basins and ranked 47 of them as potentially dangerous (Bajracharya et al., 2020). Automated products now map lakes every year: Hi-MAG covers High Mountain Asia for 2008–2017 (Chen et al., 2021), and the Glacial Lake Observatory (GLO) publishes Sentinel-1 and Sentinel-2 outlines for Nepal and its transboundary catchments for 2017–2024, produced by a deep-learning model with reported F1 scores of 0.80–0.92 (Rawlins et al., 2026b). The problems Project Bajra addresses are narrower than mapping lakes.

The first is the reliability of individual measurements. Existing products give one outline per lake per year or per inventory, usually from a seasonal composite, without saying how reliable it is under the conditions in which it was made. The same lake can appear to shrink between two scenes because winter shadow or ice hides part of it, or because turbid water is misread as land, so a user comparing values cannot tell whether a difference is real. Method alone changes results: ICIMOD's 2001 and 2011 inventories of Nepal counted 2,323 and 1,466 lakes, a gap attributed mainly to method (ICIMOD, 2011).

The second is how machine-learning claims about dangerous lakes are tested. Labels are scarce and partly circular: expert rankings are themselves based on lake size, growth and setting, and a lake that has not burst is not proven stable. A 2026 preprint found that satellite-based scores for Himalayan lake outbursts, landslides and ice floods, about 0.9 under naive validation, fell to 0.54–0.76 against matched sites that had not failed (Kahn et al., 2026). The study is not yet peer reviewed, but it shows how much apparent skill can come from the validation design rather than the model.

The third is that exposure and preparedness change faster than assessments. The estimate of people likely to be affected by a Tsho Rolpa outburst, repeated in the 2020 inventory, dates from 2011 (Bajracharya et al., 2020; ICIMOD, 2011), whereas the 456 MW Upper Tamakoshi plant below the lake began operating in 2021 (Chalise, 2025). A review of GLOF research for 2017–2021 found few studies of exposure and vulnerability (Emmer et al., 2022). Tsho Rolpa's first warning system stopped working around 2002 and a later sensor system had lost its data link by 2018 (Mandal, 2018; Pandey, 2026); little is known about how residents now understand warnings.

To our knowledge, no openly available record for Tsho Rolpa or Imja Tsho gives lake area for every usable satellite scene since the late 1980s with a stated uncertainty and an analysis of what causes measurement error, and none links such a record to current exposure under published flood scenarios. There is also a software problem. The relevant information is scattered across inventories, journal figures, model reports and community knowledge; some is measured, some modelled and some expert opinion. A platform that brings it together must keep these kinds of information visibly distinct, or a modelled flood extent will be mistaken for a forecast.

### 1.3 Research Questions

The project is organised around one primary research question and four secondary questions (Table 1.2). RQ1 anchors the project because its ground truth is created by the team under a documented protocol and does not depend on rare outburst events. Each of its hypotheses can fail in a measurable way, and a failure would still say something useful about Himalayan confounders. RQ2 applies the same observations to the detection of abrupt change, and RQ4 turns to what lies downstream. RQ3 is exploratory and may well end in a negative result, and RQ5 will be pursued only if ethics approval is granted in time.

**Table 1.2** *Research questions and hypotheses*

| RQ | Status | Question | Hypotheses | Main analysis |
| --- | --- | --- | --- | --- |
| RQ1 | Primary | How accurately can an open, automated Sentinel-2 and Landsat pipeline reconstruct per-scene area histories of Tsho Rolpa and Imja Tsho from 1988 to 2026, and which Himalayan confounders (terrain shadow, lake ice and snow, turbid water, mixed pixels and cloud) drive its errors? | H1a: A Random Forest with DEM-modelled illumination achieves higher IoU than per-scene Otsu thresholding on held-out lakes, with the largest gain on shadowed scenes. H1b: Area error is larger for partly frozen and shadowed observations than for clear ones. | Paired Wilcoxon signed-rank test on per-lake IoU; mixed-effects model of area error with lake as a random effect |
| RQ2 | Secondary | Can abrupt lake-area losses from documented drainage events be detected automatically without frequent false flags? | H2: The pipeline flags each documented drainage in the test set (Langmale 2017, Ngole 2024, Purepu 2023 and 2025) in the first clear post-event scene, with fewer than one false flag per ten lake-years at lakes with no reported event. | Event recall; false-flag rate |
| RQ3 | Secondary, exploratory | Can remotely sensed lake and catchment attributes reproduce ICIMOD's 2020 ranking of potentially dangerous lakes under spatially independent validation, and can the same attributes separate lakes that burst from matched lakes that did not? | H3a: Gradient boosting exceeds logistic regression in PR-AUC for expert emulation under spatially blocked validation. H3b: Event-based discrimination shows less skill than expert emulation, measured as the gain in PR-AUC over each design's prevalence baseline. | Bootstrap intervals on PR-AUC differences; permutation tests |
| RQ4 | Secondary | Which buildings and infrastructure lie inside published Tsho Rolpa outburst-scenario footprints, and how has built-up surface inside those footprints changed since 2000? | H4: Built-up surface inside the footprints grew faster than in the rest of Dolakha district between 2000 and 2018. | Growth ratios with bootstrap resampling over settlements |
| RQ5 | Secondary, conditional on ethics approval | In the Tama Koshi corridor, how does knowledge of GLOF warning channels and evacuation routes vary with a household's height above the river and with past evacuation experience? | H5: Households living lower above the river, and those with past evacuation experience, more often identify an official warning channel correctly. | Logistic regression with settlement random effects |

### 1.4 General Objective

To design, build and evaluate an open and reproducible geospatial platform that reconstructs uncertainty-aware histories of glacial lake area from satellite imagery, relates them to downstream exposure under published flood scenarios, and presents both through an interactive 3D web interface, using Tsho Rolpa as the pilot lake and Imja Tsho as the benchmark.

### 1.5 Specific Objectives

The specific objectives in Table 1.3 each have a measure of achievement that can be checked at the end of the project, and each maps to a research question and to the section of the methodology that describes how it will be met.

**Table 1.3** *Specific objectives and measures of achievement*

| ID | Specific objective | Measure of achievement | RQ | Section |
| --- | --- | --- | --- | --- |
| SO1 | Build an expert-reviewed reference dataset of lake outlines | About 600 annotated lake-dates (minimum 400) across at least 30 lakes, each annotated independently by two people and adjudicated where they disagree; inter-annotator IoU reported | RQ1, RQ2 | 3.3.2 |
| SO2 | Develop and evaluate a lake detection pipeline | Threshold baselines and a Random Forest classifier compared under leave-one-lake-out validation. Gate A: median IoU ≥ 0.85 and median absolute area error ≤ 5% for lakes larger than 0.1 km² on clear post-monsoon scenes | RQ1 | 3.5.1 |
| SO3 | Reconstruct per-scene lake area histories with stated uncertainty | Area series for 1988–2026 for Tsho Rolpa and Imja Tsho, each observation carrying an area uncertainty, a confidence score and condition flags; error reported by condition; agreement with published areas and GLO outlines quantified | RQ1 | 3.5.1, 3.8 |
| SO4 | Analyse long-term change and abrupt events | Theil–Sen trends, Mann–Kendall tests and change points for both lakes; event recall and false flags per ten lake-years reported | RQ2 | 3.5.2 |
| SO5 | Quantify downstream exposure under published flood scenarios | Field-verified inventory of bridges, hydropower components, schools, health posts and riverside buildings in the Tsho Rolpa field corridor, with 10% re-measured; asset counts per published scenario; built-up change for 2000–2018 | RQ4 | 3.3.2, 3.6 |
| SO6 | Run a pre-specified susceptibility experiment | Analysis plan and gate documented before test results are seen; logistic regression, Random Forest and XGBoost compared under spatially blocked cross-validation with bootstrap intervals; SHAP explanations; gate decision reported whether positive or negative | RQ3 | 3.5.3 |
| SO7 | Develop and test the Project Bajra web platform | All "Must" functional requirements (Table 4.1) pass acceptance tests; every layer carries an information-class label; MVP demonstrated on 2 July 2027 | All | Ch. 4 |
| SO8 | Survey preparedness in the Tama Koshi corridor (conditional) | Subject to ethics approval: about 360 household interviews and a set of key-informant interviews completed; achieved margin of error reported; only settlement-level aggregates published | RQ5 | 3.3.2, 3.9 |

### 1.6 Scope of the Project

**In scope.** The project covers satellite analysis of Tsho Rolpa (pilot) and Imja Tsho (benchmark) for 1988–2026 using Landsat and Sentinel-2 optical imagery. At least 30 further lakes in Nepal and its transboundary catchments will be used, only to train and validate the lake detector, together with the lakes whose documented drainage events test RQ2 (Langmale, the Ngole lakes and the Purepu lake in Tibet). Downstream exposure will be analysed along the Tsho Rolpa outburst path, with fieldwork in the Rolwaling and upper Tama Koshi valleys. The susceptibility experiment covers the lakes in ICIMOD's 2020 inventory, and the web platform will have six views: Overview, 3D Explorer, Lake Profile, Assessments, Exposure and Research Lab.

**Conditional.** The community survey and key-informant interviews depend on ethics approval. Susceptibility scores will be shown outside the Research Lab only if a model passes Gate C. The event-based design within RQ3 depends on finding enough matched cases. Exposure analysis for Imja Tsho depends on obtaining the published scenario files and will use OpenStreetMap assets without fieldwork.

**Out of scope.** Early warning, alerts or notifications of any kind; forecasting the timing or probability of an outburst at a specific lake; dam-breach and hydraulic flood modelling, so that depth and velocity are shown only where published studies provide them; lake volume estimates beyond published bathymetric surveys; vulnerability and risk indices; cascading hazards that begin without a lake, such as the 2026 Gyirong–Rasuwa event; radar (Sentinel-1) water mapping, deep-learning segmentation models such as U-Net, and slope-deformation analysis; user accounts; and analysis of lakes beyond those listed above. Lower Barun is the planned expansion lake, and its analysis, including a before-and-after study of its planned lowering, is future work.

### 1.7 Limitations of the Project

The satellite record is uneven. Monsoon cloud removes most observations between June and September, clear Landsat scenes are scarce before 2000, Landsat 7 images acquired after May 2003 contain stripes of missing data caused by a failed scan-line corrector, and 30 m Landsat pixels cannot reliably resolve lakes smaller than about 0.01 km² (roughly eleven pixels). The early part of each lake history will therefore be sparse and less precise than the Sentinel-2 era. The uncertainty attached to each observation is meant to make this visible, not to remove it.

The reference outlines are interpretations, not ground truth: annotators will disagree at lake edges, and their agreement caps the accuracy any classifier can demonstrate. The Copernicus DEM, acquired in 2011–2015, predates some lake growth, so slopes at a lake's margin may be out of date (European Space Agency & Airbus, 2022).

Published flood scenarios are few, depend on assumptions about breach size, and may be available only as figures, in which case digitising them adds positional error. They describe what could happen under stated assumptions and are not predictions. The susceptibility labels are scarce and partly circular, so even a positive result would show that a model agrees with expert judgement, not that it can anticipate outbursts.

Finally, the work depends on things outside the team's control: ethics approval, permission to work in the Gaurishankar Conservation Area, access to the 2019 Tsho Rolpa survey data and to published model outputs, and the availability of a glaciologist to review annotations. The plan assumes three to four students working part-time for about ten months. Findings from two lakes in the Koshi basin will not automatically transfer to lakes in different climatic or geological settings.

### 1.8 Significance of the Project

**Academic.** The project asks a narrow question that can be answered with evidence the team will create: how much of the apparent change in a Himalayan lake record is caused by observing conditions rather than by the lake? A documented set of expert-reviewed outlines, released with its annotation guideline, would be reusable by others who develop or validate lake-mapping methods, and it complements GLO rather than duplicating it. The susceptibility experiment is designed so that a negative result is still worth reporting, which matters in a field where successes are published far more often than failures.

**Technical.** Project Bajra demonstrates a design for scientific web platforms in which every number shown to a user can be traced to its inputs, method and code version, and in which observed, simulated, predicted and expert-assessed information are stored and displayed as different classes. It also separates the terrain used for display from the terrain used for calculation, a distinction that is easy to lose when 3D web maps make attractive terrain so readily available.

**Environmental and societal.** The project would add an independent, regularly updatable record of change at two of Nepal's most closely watched lakes, and a current picture of what lies inside published flood footprints below Tsho Rolpa. The infrastructure data will be shared with the relevant rural municipalities and with DHM, and survey findings, if the survey goes ahead, will be returned to communities in Nepali. These outputs do not reduce risk by themselves. Their value depends on whether agencies, researchers and communities find them useful, which the project can encourage but not guarantee.

---

## Chapter 2: Literature Review

### 2.1 Scientific Background of GLOFs

Glacial lakes are classified by what holds the water back, because the dam type largely determines how a lake can fail (GAPHAZ, 2017). Moraine-dammed lakes, the main concern in Nepal, are held by loose and sometimes ice-cored moraines up to about 100 m high; supraglacial lakes drain through channels in the ice; ice-dammed lakes are rare in Nepal; and bedrock dams can be overtopped but do not breach. All three lakes considered in this project are moraine-dammed and in the highest hazard rank of ICIMOD's 2020 assessment (Bajracharya et al., 2020).

GAPHAZ (2017) describes three routes to moraine-dam failure: seepage that washes out fine sediment or melts buried ice; an outlet channel that erodes backwards into the dam; and sudden inflows from heavy rain, snowmelt or a displacement wave when ice or rock falls into the lake. Once a breach starts to incise, erosion tends to feed on itself, and because a wave can also overtop a dam without breaching it, a lake that has flooded once may flood again. Mass movements dominate Nepal's record; besides Dig Tsho and Langmale, an ice avalanche into Tam Pokhari caused the 1998 outburst (ICIMOD, 2011). Earthquakes are a plausible but weakly evidenced trigger: the 2015 Gorkha earthquake caused no significant moraine-dam instability (Kargel et al., 2016, as cited in GAPHAZ, 2017).

GLOFs are often one link in a chain: the 2017 Langmale flood dammed the Arun River into a temporary lake 2–3 km long (Byers et al., 2019), and the 2024 Thame outburst breached a second lake downstream (Khadka et al., 2026). Susceptibility therefore depends on a lake's surroundings, including ice or rock faces above it, the condition of its dam and lakes upstream, and not only on its size (GAPHAZ, 2017; Rounce et al., 2016). For Project Bajra this means that area change, the quantity satellites measure best, is one input to an assessment of a lake, not a measure of its hazard.

### 2.2 Glacial Lake Monitoring Techniques

Glacial lakes are monitored in three broad ways. Field methods are the most direct. Bathymetric surveys are the only reliable measure of depth and volume; at Imja Tsho, surveys between 1992 and 2014 recorded volumes rising from about 28 to 78.4 million m³, though their methods differed too much to form one consistent series (Haritashya et al., 2018; Somos-Valenzuela et al., 2014). A May 2019 expedition to Tsho Rolpa collected UAV and bathymetric data, now openly archived, and recommended repeat surveys at least every two years (ICIMOD, 2019; Maharjan et al., 2021). Sensors and sirens can support warning but have been hard to sustain in Nepal (Mandal, 2018; Pandey, 2026).

Remote sensing gives repeatable measurements over large areas. Optical satellites map extent; synthetic aperture radar (SAR) sees through cloud but is distorted in steep terrain and needs slope correction (Vollrath et al., 2020); and digital elevation models (DEMs) describe dams and surrounding slopes. None measures volume directly, and area–volume relationships carry large uncertainties (Cook & Quincey, 2015), so Project Bajra will report volume only from published surveys.

Structured hazard assessments combine both kinds of evidence with expert judgement, following guidance such as GAPHAZ (2017). Rounce et al. (2016) proposed a remote hazard and risk framework for Nepal and applied it to 131 lakes larger than 0.1 km² (Rounce et al., 2017), and ICIMOD ranks lakes using criteria such as expansion, dam condition and ice or rock that could fall into the lake (Bajracharya et al., 2020). Such assessments integrate many kinds of evidence, but they are periodic and age as lakes change.

### 2.3 Satellite-Based Water Detection

Landsat provides the longest consistent optical record of the Himalaya, at 30 m from the 1980s, and Sentinel-2 adds 10 m bands and a revisit of about five days from 2015. Their bands are similar enough for the same water indices to be computed from both, so a single record can span four decades.

Water absorbs near-infrared (NIR) and shortwave-infrared (SWIR) light but reflects green, a contrast that normalised difference indices exploit: NDWI = (Green − NIR) / (Green + NIR) (McFeeters, 1996), and MNDWI = (Green − SWIR) / (Green + SWIR), which suppresses built-up land and soil (H. Xu, 2006). NDWI has been used for glacial lakes since at least the early 2000s (Huggel et al., 2002). Water is separated by a threshold, either fixed or chosen per image, for example with Otsu's (1979) method, which picks the value that best splits a two-mode histogram.

In the Himalaya these indices fail in known ways. Deep terrain shadow lowers reflectance in every band and can produce water-like index values. Snow and lake ice are bright in visible light and dark in the SWIR, so MNDWI, which is the same band ratio as the Normalised Difference Snow Index (Hall et al., 1995), cannot separate water from snow or ice on its own. Sediment-laden meltwater reflects more red and NIR light and can fall below a threshold tuned for clear lakes, shoreline pixels at 30 m mix water and land, and cloud masks such as Cloud Score+ remove cloud only partly (Pasquarella et al., 2023).

Two features of these errors matter here. First, they are seasonal: shadow is worst when the winter sun is low, and ice comes and goes. If the seasonal mix of usable scenes changes between decades, as it does when Sentinel-2 adds many winter acquisitions, seasonal error can masquerade as a long-term trend. Second, classifiers that add other evidence can reduce the errors. GLO uses DeepLabV3 segmentation networks (Rawlins et al., 2026b); a simpler option, tested here, gives a pixel classifier each pixel's expected illumination, computed from a DEM and the sun's position, so that it can learn that a dark pixel on a shaded slope is not necessarily water.

### 2.4 Historical Lake Area Change Detection

Studies of lake change in the Himalaya range from inventories made at a few dates to annual series. Wang et al. (2020) mapped the glacial lakes of High Mountain Asia manually for 1990 and 2018; Hi-MAG provides annual automated maps at 30 m for 2008–2017 (Chen et al., 2021); and GLO provides annual outlines for Nepal for 2017–2024, mapped from May–November Sentinel-2 composites without manual editing (Rawlins et al., 2026b). Lake-specific studies supply longer series assembled from many sources, including declassified photographs and field surveys: Imja Tsho from 1956 to 2017 and Lower Barun from 1975 to 2017 (Haritashya et al., 2018), and Tsho Rolpa from 0.23 km² in 1959 to 1.65 km² in 2021 (Kayastha & Maskey, 2024).

These series are valuable references, but they combine measurements made with different sensors, methods and lake definitions. At Imja Tsho, for example, Haritashya et al. (2018) report the adjacent Amphulapche Lake separately; a study that merged the two would report a larger area for the same year without any disagreement about the lake itself. Uncertainty is often stated for individual measurements but is rarely carried through into estimates of trend.

Time-series methods allow a more systematic treatment. Veh et al. (2019) detected outbursts automatically in Landsat time series, more than doubling the known Himalayan GLOF count, which shows that sudden drainage leaves a detectable signature. For gradual change, the Theil–Sen estimator, the median of all pairwise slopes, is robust to outliers (Sen, 1968), and the Mann–Kendall test detects a monotonic trend without assuming normal errors (Kendall, 1975; Mann, 1945). Abrupt changes can be located with change-point methods such as PELT (Killick et al., 2012). None of these methods accounts by default for per-observation uncertainty or the seasonal bias described in Section 2.3, which is why this project treats observation quality as part of the analysis rather than a preprocessing detail.

### 2.5 Machine Learning in Geospatial and Environmental Analysis

Random Forest, an ensemble of decision trees grown on bootstrap samples with random feature subsets (Breiman, 2001), suits classification with limited labels: it handles correlated inputs, needs little tuning, gives class probabilities and trains quickly on ordinary computers. Gradient-boosted trees such as XGBoost (Chen & Guestrin, 2016) capture more complex interactions but overfit more easily when positives are few. Convolutional networks such as DeepLabV3 learn spatial context from image patches but need far more labelled data and, in practice, a GPU.

Environmental machine learning has two recurring weaknesses. Nearby observations resemble each other, so random train–test splits make models look better than they will be in new places; Roberts et al. (2017) set out cross-validation strategies for such data, and Ploton et al. (2020) showed spatial validation exposing poor performance in mapping models whose random cross-validation scores had looked strong. And when positives are rare, a ROC curve can look favourable even when most positive predictions are wrong, so precision–recall curves are more informative (Saito & Rehmsmeier, 2015).

SHAP attributes a prediction to input features using Shapley values (Lundberg & Lee, 2017), computed exactly for tree ensembles by TreeSHAP (Lundberg et al., 2020). It explains how a model uses its inputs, not how the physical system works: a large SHAP value for lake area means the model relies on area, not that area causes outbursts. Meyer and Pebesma (2021) propose estimating a model's area of applicability so that predictions for places unlike the training data can be flagged.

For GLOF susceptibility the evidence is thin. Labels come from expert rankings, which are judgements, or from outbursts, which are rare and unevenly recorded (Lützow et al., 2023; F. Shrestha et al., 2023). In their preprint, Kahn et al. (2026) found that five deep-learning models did not beat a gradient-boosted baseline, and they describe their output as a prioritisation aid rather than a prediction. This shapes the design in Section 3.5.3: simple models first, spatially blocked validation, precision–recall metrics and a success threshold fixed in advance.

### 2.6 Existing Glacial Lake Inventories and Monitoring Systems

Table 2.1 compares the systems most relevant to Project Bajra. They fall into three groups: lake inventories and datasets, event databases, and operational monitoring, mitigation or warning programmes.

**Table 2.1** *Comparison of existing inventories and monitoring systems*

| System (operator) | Coverage | What it provides | Limitation relevant here | Relationship to Project Bajra |
| --- | --- | --- | --- | --- |
| ICIMOD lake inventories (ICIMOD; with UNDP in 2020) | Nepal in 2001 and 2011; Koshi, Gandaki and Karnali basins in 2020, from 2015 imagery | Lake outlines and IDs; 47 potentially dangerous lakes ranked (Bajracharya et al., 2020; ICIMOD, 2011) | Periodic; the 2020 ranking rests on 2015 imagery | Source of lake IDs and expert assessments |
| Glacial Lake Observatory (Rawlins et al., 2026b) | Nepal and transboundary catchments, annual, 2017–2024 | Sentinel-1 and Sentinel-2 outlines for lakes from 0.001 km²; F1 0.80–0.92; open licence | Annual composites; no per-scene uncertainty; begins in 2017 | External benchmark for lake detection |
| Hi-MAG and HMA inventory (Chen et al., 2021; Wang et al., 2020) | High Mountain Asia; annual 2008–2017, and 1990 and 2018 | Automated and manual Landsat lake maps | 30 m resolution; annual or two dates only | Additional benchmarks |
| GLOF event databases (Lützow et al., 2023; F. Shrestha et al., 2023) | Global, 850–2022 (3,151 events); High Mountain Asia, 1833–2022 (697 events) | Version-controlled event records | Built for history, not monitoring; uneven reporting | Event records for RQ2 and RQ3 |
| River gauges, flood forecasting and SMS alerts (DHM) | National river network | Real-time river levels and rainfall-based flood forecasts | Rainfall-based warning did not trigger for the 2026 Rasuwa surge, which began with a slope collapse (ICIMOD, 2026b; preliminary) | Not duplicated; Project Bajra has no warning role |
| Lake lowering and warning at Tsho Rolpa and Imja Tsho (DHM and partners) | Two lakes | Lowering by 3 m in 2000 and about 3.4 m in 2016; downstream sirens | Warning hardware hard to maintain; scientists consider the lowering insufficient (Pandey, 2026) | Lowering dates used as sensitivity tests for change detection |
| BIPAD portal (NDRRMA) | National | Disaster incidents, losses, real-time data and an impact-based flood warning module (UNDRR, 2025) | No lake-level monitoring | Different purpose; a possible future user of Project Bajra data |
| GLOF Sanjeevani project (DHM and UNDP, Green Climate Fund) | Four lakes, including Lower Barun | Lake lowering; expanded hazard monitoring and early warning | Implementation began in March 2026, with no construction during 2026 (Green Climate Fund, 2026; Pandey, 2026) | Context for Lower Barun as the future expansion lake |

Project Bajra would therefore not fill an empty space. Mapping, event cataloguing and warning are all done elsewhere, and warning is DHM's responsibility. What is missing is an open, reproducible record of individual observations for selected lakes, each with a stated uncertainty, linked to a current account of what lies inside published flood footprints. Project Bajra is meant to complement the systems above, not replace them.

### 2.7 Nepal's GLOF Research and Monitoring Context

Research in Nepal has concentrated on a few large moraine-dammed lakes. Imja Tsho, lowered by about 3.4 m in 2016 (Bajracharya et al., 2020), has had at least five bathymetric surveys since 1992 (Haritashya et al., 2018). Somos-Valenzuela et al. (2015) found that a 3 m lowering would reduce flood impact at Dingboche only slightly, whereas 20 m would almost eliminate it, and Lala et al. (2018), modelling the chain from avalanche to flood, found no flooding outside the channel at downstream villages in either modelled case.

Tsho Rolpa, in the Rolwaling valley of Dolakha district, was lowered by 3 m in 2000, far short of the original target of up to 20 m (Pandey, 2026). ICIMOD's 2019 reassessment measured it at about 1.6 km², with the Trakarding glacier retreating about 60 m a year in 2009–2019 and about 6,000 households at risk downstream (ICIMOD, 2019). A breach model coupled with 2D hydraulic modelling gives peaks of about 8,200 m³/s for a 20 m breach and 26,700 m³/s for a 40 m breach (Kayastha & Maskey, 2024), while earlier empirical estimates spanned 7,759 to 90,296 m³/s (B. B. Shrestha et al., 2012). A range that wide is why modelled outbursts must be presented as scenarios, not forecasts. Social research in the valley has examined how a Rolwaling Sherpa community interprets the lake's threat (Sherry & Curtis, 2017).

Mitigation is expanding. The GLOF Sanjeevani project, backed by a USD 36.16 million Green Climate Fund grant approved in July 2025, began in March 2026 to lower four lakes, including Lower Barun, and to expand monitoring and early warning (Green Climate Fund, 2026). Scientists quoted in the national press argue that 3 m lowerings achieve little and that hazard assessments are out of date (Pandey, 2026). Geography also complicates monitoring: 25 of the 47 lakes ranked in 2020 lie in Tibet (Bajracharya et al., 2020), and Nepal and China agreed only in August 2025 to cooperate on GLOF information for Sindhupalchok district (Pokhrel, 2025). Satellite imagery lets researchers observe these lakes directly.

### 2.8 Research Gaps

The literature reviewed above suggests that the gaps a project of this size can credibly address are narrower than "monitoring Nepal's glacial lakes". Table 2.2 sets out four, with the evidence for each and the part of this project that responds to it.

**Table 2.2** *Research gaps addressed by Project Bajra*

| Gap | Evidence | Response in this project | RQ |
| --- | --- | --- | --- |
| G1. Lake histories that state and explain their own errors | Annual products report outlines without per-scene uncertainty (Chen et al., 2021; Rawlins et al., 2026b); published series combine sources and lake definitions (Haritashya et al., 2018) | Per-scene histories for 1988–2026 with uncertainty and condition flags; errors analysed by confounder against expert-annotated references | RQ1, RQ2 |
| G2. Susceptibility models validated honestly | Labels are scarce and partly circular (Bajracharya et al., 2020); apparent skill falls under matched, spatially independent validation (Kahn et al., 2026, preprint) | Comparison of simple and complex models under spatial validation, with a gate fixed in advance and negative results reported | RQ3 |
| G3. Exposure that changes over time | Exposure and vulnerability are under-studied (Emmer et al., 2022); Tsho Rolpa exposure estimates date from 2011, while major assets have been built since (Chalise, 2025; ICIMOD, 2011) | Field-verified asset inventory and built-up change inside published footprints | RQ4 |
| G4. Preparedness after warning systems lapsed | Tsho Rolpa's warning systems stopped working (Mandal, 2018); social research in the valley is limited (Sherry & Curtis, 2017) | Ethics-approved survey of warning knowledge and evacuation routes | RQ5 (conditional) |

Two further gaps identified in the feasibility study are treated differently. Transboundary lakes are covered indirectly, because the same pipeline can be applied to any lake visible in satellite imagery; the RQ2 test set includes the Purepu lake in Tibet. Cascading hazards that begin with a slope failure, such as the 2026 Gyirong–Rasuwa disaster, require slope-deformation analysis and specialist expertise that the team does not have, so they are outside the project's scope.

The review also rules out three claims. Project Bajra is not the first AI system for Himalayan glacial lakes, since GLO and others already map lakes with deep learning. It is not Nepal's first lake inventory, since ICIMOD's inventories date back to 2001. And it does not predict GLOFs, because no validated method can forecast when a specific lake will burst.

### 2.9 Conceptual Framework

Figure 2.1 shows how the project's components relate to one another and to the risk terms in Table 1.1. Satellite observations, interpreted by the lake detector and checked against expert-annotated outlines, produce a record of lake condition. Published flood scenarios and asset data produce an account of exposure. Expert assessments and the susceptibility experiment address relative susceptibility, and the experiment's output is held back until it passes its gate. The framework is deliberately incomplete on the right-hand side: Project Bajra does not model hazard intensity itself, does not assess vulnerability and does not compute risk. Its outputs are meant to inform, not replace, the judgements of hazard specialists and the agencies responsible for warning and response.

**Figure 2.1** *Conceptual framework of Project Bajra*

```mermaid
flowchart LR
  subgraph EV["Evidence"]
    I1["Sentinel-2 and Landsat imagery, 1988–2026"]
    I2["Scientific DEMs"]
    I3["Expert-annotated outlines"]
    I4["Expert assessments and event databases"]
    I5["Published flood scenarios"]
    I6["Assets: OSM, GHSL, field inventory"]
    I7["Community survey (conditional)"]
  end
  subgraph AN["Analysis"]
    A1["Lake detection with uncertainty"]
    A2["Change analysis"]
    A3["Susceptibility experiment (gated)"]
    A4["Exposure overlay"]
    A5["Preparedness analysis"]
  end
  subgraph OUT["What Project Bajra reports"]
    O1["Lake condition: area history, trend, flags"]
    O2["Relative susceptibility (Research Lab unless gate passed)"]
    O3["Exposure under named scenarios"]
    O4["Aggregate preparedness findings"]
  end
  subgraph EXT["Outside Project Bajra"]
    N1["Hazard modelling"]
    N2["Vulnerability and risk assessment"]
    N3["Warning and response: DHM, NDRRMA"]
  end
  I1 --> A1
  I2 --> A1
  I3 -->|"training and validation"| A1
  A1 --> A2 --> O1
  I4 --> A3
  A1 --> A3
  A3 --> O2
  I5 --> A4
  I6 --> A4
  A4 --> O3
  I7 --> A5 --> O4
  O1 -.->|informs| N1
  O2 -.->|informs| N2
  O3 -.->|informs| N2
  O4 -.->|informs| N3
```

---

## Chapter 3: Research Methodology

### 3.1 Research Design

The project combines a quantitative remote-sensing study with the design and evaluation of a software system. The remote-sensing work (RQ1 and RQ2) is an experiment in the ordinary sense: the team creates reference data under a documented protocol, applies competing methods to held-out lakes, and tests hypotheses whose success thresholds are fixed in this proposal before any imagery has been processed. Fixing the thresholds in advance guards against the familiar temptation to adjust success criteria after seeing the results. The exposure study (RQ4) is a secondary analysis of published scenarios and open data, supplemented by field verification. The susceptibility study (RQ3) is an exploratory experiment with a pre-defined gate, and the community survey (RQ5) is a cross-sectional study that will take place only if ethics approval is granted. The software is developed iteratively (Section 3.7) and evaluated against the requirements in Chapter 4.

Work completed so far consists of a desk-based feasibility study (Project Bajra Team, 2026), which reviewed the literature and available datasets, compared candidate pilot lakes and proposed the architecture used in this proposal. No imagery has yet been processed, no field data have been collected and no software has been written. Figure 3.1 shows the planned sequence of work.

**Figure 3.1** *Research methodology flowchart (asterisks mark work that depends on ethics approval)*

```mermaid
flowchart TD
  F["Desk-based feasibility study (December 2026)"] --> E["Ethics application, data requests, expert recruitment"]
  E --> D1["Public data: Sentinel-2, Landsat, DEMs, inventories, OSM, GHSL, published scenarios"]
  E --> D2["Original data: annotations, expert judgements, infrastructure inventory, survey*"]
  D1 --> P["Preprocessing: scene selection, cloud masks, indices, illumination, quality flags"]
  D2 --> P
  P --> A["Lake detection: threshold baselines vs Random Forest"]
  A --> GA{"Gate A: IoU and area-error targets met?"}
  GA -- "no" --> AR["Revise features, labels or scene rules"]
  AR --> A
  GA -- "yes" --> B["Area histories, trends and change points"]
  B --> R12["Evaluate RQ1 and RQ2"]
  D1 --> X["Exposure analysis on published scenarios"]
  D2 --> X
  X --> R4["Evaluate RQ4"]
  P --> C["Susceptibility experiment"]
  C --> GC{"Gate C: beats baselines under spatial CV?"}
  GC -- "yes" --> CP["Scores in Assessments view, labelled 'predicted'"]
  GC -- "no" --> CN["Negative result reported in Research Lab"]
  D2 --> S["Survey analysis*"]
  S --> R5["Evaluate RQ5*"]
  R12 --> W["Platform integration"]
  R4 --> W
  CP --> W
  CN --> W
  R5 --> W
  W --> V["Validation, expert review, documentation, paper draft"]
```

### 3.2 Study Area

Three lakes were considered as the pilot: Tsho Rolpa, Imja Tsho and Lower Barun. All three are large moraine-dammed lakes in ICIMOD's highest hazard rank, and each lies in a basin that has experienced outbursts (Bajracharya et al., 2020; ICIMOD, 2011). The feasibility study scored them against nine weighted criteria, including the availability of historical measurements and flood simulations, downstream exposure and suitability for undergraduate fieldwork (Project Bajra Team, 2026). Tsho Rolpa scored 4.25 out of 5, Imja Tsho 4.15 and Lower Barun 3.40.

Tsho Rolpa is proposed as the pilot because it combines a large documented exposure with a downstream corridor that a student team can reach safely and affordably. About 6,000 households are considered at risk below the lake (ICIMOD, 2019), and the 456 MW Upper Tamakoshi power station lies just below the confluence of the Rolwaling Khola and the Tama Koshi (Chalise, 2025). Published research on Tsho Rolpa is also less extensive than on Imja Tsho, so an open multi-decade record would add more there. Imja Tsho is proposed as the benchmark because it has the densest independent record of any lake in Nepal, including repeated bathymetric surveys and published area series (Haritashya et al., 2018; Somos-Valenzuela et al., 2014), against which the pipeline can be checked. Lower Barun is the planned expansion lake: its lowering under the GLOF Sanjeevani project would allow a before-and-after study once the work has been carried out.

The choice is closer than the scores suggest. If ten percentage points of weight are moved from exposure and field suitability to historical measurements and simulations, Imja Tsho leads by 4.35 to 4.15 (Project Bajra Team, 2026). The choice of pilot therefore depends on whether original fieldwork is a requirement of the project. This proposal assumes that it is; if fieldwork proves impossible, Imja Tsho would become the better pilot (Appendix A).

**Table 3.1** *Study lakes*

| Attribute | Tsho Rolpa (pilot) | Imja Tsho (benchmark) | Lower Barun (future expansion) |
| --- | --- | --- | --- |
| District; river system | Dolakha; Rolwaling Khola to Tama Koshi | Solukhumbu; Imja Khola to Dudh Koshi | Sankhuwasabha; Barun to Arun |
| ICIMOD lake ID (encodes location) | GL086476E27861N (27.861° N, 86.476° E) | GL086925E27898N (27.898° N, 86.925° E) | GL087092E27798N (27.798° N, 87.092° E) |
| Elevation | About 4,560 m | About 5,000 m | About 4,550 m |
| Documented area change | 0.23 km² (1959) to 1.65 km² (2021) | 0.03 km² of ponds (1956) to 1.28 km² (2014) | 0.04 km² (1975) to 1.8 km² (2017) |
| Mitigation | Lowered 3 m in 2000 | Lowered about 3.4 m in 2016 | Lowering planned under GLOF Sanjeevani |
| Published flood modelling | Breach model with 2D HEC-RAS (Kayastha & Maskey, 2024) | 2D debris-flow model (Somos-Valenzuela et al., 2015); process chain (Lala et al., 2018) | HEC-RAS (Sattar et al., 2021) |
| Role in this project | Full analysis, fieldwork and exposure | Satellite analysis and validation benchmark | Future work |

*Note.* Compiled from Bajracharya et al. (2020), Haritashya et al. (2018), ICIMOD (2019) and Kayastha and Maskey (2024).

Beyond the three named lakes, the detector will be trained and tested on at least 30 lakes in Nepal and its transboundary catchments, selected from the GLO and ICIMOD inventories to cover shaded valleys, frequently frozen lakes, turbid proglacial lakes and small lakes. Fieldwork for RQ4 and RQ5 will concentrate on the road-accessible part of the Tama Koshi corridor below Tsho Rolpa, around Gongar and Singati, settlements visited during ICIMOD's 2019 reassessment. The higher Rolwaling villages of Beding and Na, which are closer to the lake and harder to reach, will be included only with the precautions described in Section 3.9. The exact corridor will be fixed once access and the published footprints have been checked.

### 3.3 Data Collection

#### 3.3.1 Public and Secondary Data

Landsat and Sentinel-2 were chosen as the imagery sources because together they provide free imagery from the 1980s to the present at resolutions fine enough for lakes of the size studied here. Free sensors such as MODIS are far too coarse for this, and finer commercial imagery is neither free nor available as a consistent record for the early decades. Google Earth Engine will be used to search and extract imagery under a noncommercial project; the Community tier currently allows 150 EECU-hours of computation a month (Google, n.d.; Gorelick et al., 2017). To avoid tying the science to a single platform, the detection and change algorithms will be written in Python against standard array libraries, so that they can also run on Sentinel-2 files from open STAC catalogues. Table 3.2 lists the datasets, their uses and their main limitations.

**Table 3.2** *Public and secondary datasets*

| Dataset (provider) | Coverage and resolution | Use in Project Bajra | Main limitation |
| --- | --- | --- | --- |
| Sentinel-2 MSI Level-2A surface reflectance (European Space Agency, 2022) | 2015 onwards; 10 m visible and NIR, 20 m SWIR; about 5-day revisit | Primary lake mapping from 2015 | Monsoon cloud; winter shadow and ice; SWIR only at 20 m |
| Landsat 5, 7, 8 and 9 Collection 2 Level-2 (Earth Resources Observation and Science [EROS] Center, 2020a, 2020b, 2020c) | 1984 onwards; 30 m; 16-day revisit per satellite | Lake history before 2015; overlap with Sentinel-2 | Mixed pixels on small lakes; Landsat 7 gaps after May 2003; few clear scenes before 2000 |
| Cloud Score+ (Pasquarella et al., 2023) | Matches Sentinel-2 | Per-pixel cloud and haze masking | Imperfect over bright snow and ice |
| Copernicus DEM GLO-30 (European Space Agency & Airbus, 2022) | Acquired 2011–2015; 30 m | Default scientific terrain: slope, illumination, flow paths | Surface model; predates recent lake growth |
| High Mountain Asia 8 m DEMs (Shean, 2017) | 2002–2016; 8 m | Dam and lakeside detail where coverage exists | Patchy coverage; needs co-registration |
| Tsho Rolpa DEMs and bathymetry (Maharjan et al., 2021) | May 2019; UAV and bathymetric survey | Dam geometry and lake depth at the pilot lake | Single date; licence to be confirmed |
| Glacial Lake Observatory outlines (Rawlins et al., 2026a) | 2017–2024; annual | External benchmark for detection | Annual composites |
| ICIMOD/UNDP inventory and hazard ranks (Bajracharya et al., 2020) | 2015 imagery | Lake IDs; expert labels for RQ3 | Ranks are judgements and date from 2015 |
| Randolph Glacier Inventory 7.0 (RGI Consortium, 2023) | Outlines for about 2000 | Lake–glacier contact features | Older than current lake extents |
| GLOF event databases (Lützow et al., 2023; F. Shrestha et al., 2023) | Up to 2022 | Events for RQ2 and RQ3 | Uneven reporting; source lakes sometimes uncertain |
| Published flood scenarios (Kayastha & Maskey, 2024; Lala et al., 2018; Somos-Valenzuela et al., 2015) | Study-specific | Scenario extents for exposure (simulated data) | May be available only as figures |
| OpenStreetMap (OpenStreetMap contributors, n.d.) | Current | Roads, bridges, buildings | Completeness varies; share-alike licence (ODbL) |
| GHS-BUILT-S R2023A (Pesaresi, 2023) | 1975–2030 in five-year epochs; 100 m | Built-up change inside footprints (RQ4) | Interpolated between observed years (1975, 1990, 2000, 2014, 2018); later epochs are extrapolated |
| HydroRIVERS (Lehner & Grill, 2013) | Global river network | Regional river network | Too coarse for small headwater channels |
| Hydropower project lists (Department of Electricity Development) | Current | Hydropower components | Coordinates may need digitising |

Meteorological data were considered and deliberately deferred. Reanalysis products such as ERA5-Land (Muñoz-Sabater et al., 2021) and DHM station records could describe the weather before past events, but there is no ground truth for trigger conditions, outbursts are too rare for any alert rule to achieve useful precision, and weather layers would invite the platform to be read as a forecast. They are left for a later phase, in which they would be presented only as descriptive anomalies.

#### 3.3.2 Original Research Data

The original dataset has five components (Table 3.3), listed in order of priority. Only the first three feed the physical analysis. Survey and interview data describe people's knowledge and experience and are never treated as evidence about the condition of a lake.

**Table 3.3** *Components of the original dataset*

| Component | Information class | Sample | Instrument and procedure | Quality control | Used for |
| --- | --- | --- | --- | --- | --- |
| Expert-annotated lake outlines | Remote-sensing derived (expert-reviewed) | About 600 lake-dates (minimum 400) on at least 30 lakes, stratified by sensor, season and condition | QGIS with a versioned annotation guideline | Two independent annotators; a glaciologist adjudicates disagreements above a set IoU threshold; agreement reported | RQ1, RQ2 |
| Structured expert judgements | Expert assessment | 8–15 glaciologists and hydrologists from DHM, ICIMOD and universities | IDEA protocol (Hemming et al., 2018) | Individual estimates recorded before group discussion | RQ3 |
| Downstream infrastructure inventory | Observed | Every bridge, hydropower component, school, health post and riverside building inside the published footprint within the field corridor | Mobile form with GNSS position, photographs and laser-rangefinder height above the channel | GNSS accuracy recorded per point; 10% of assets re-measured by a second team member | RQ4 |
| Community preparedness survey (conditional) | Community-reported | About 360 households, stratified by settlement and height above the river | Offline form (KoboToolbox or ODK Collect) in Nepali, with local-language support | Pilot with 15–20 households outside the sample; back-translation; range and skip checks; 10% re-interviews | RQ5 |
| Key-informant interviews (conditional) | Community-reported and expert | Ward officials, teachers, health workers, hydropower safety staff and DHM gauge readers | Semi-structured guide; anonymised transcripts | A second researcher reviews the coding | Context for RQ5 and for platform design |

**Annotation.** Difficult conditions (shadowed, partly frozen, turbid and cloud-edge scenes) will be deliberately over-represented across all sensors. A versioned guideline will define what counts as the lake, including surface ice, connected ponds and the minimum mapping unit, and each outline will record the guideline version used. Annotators will work independently without seeing model output, and test lakes will be fixed before model development begins.

**Expert judgement.** In the IDEA protocol, experts estimate individually, discuss, then revise privately, which limits the influence of dominant voices (Hemming et al., 2018). They will rate candidate lake attributes and rank a sample of lakes without seeing ICIMOD's ranks or any model output, giving the susceptibility experiment an independent comparison.

**Infrastructure inventory.** Every listed asset inside a published footprint in the field corridor will be recorded, not sampled, together with its height above the channel, because exposure depends on height as much as on distance from the river.

**Survey sample.** ICIMOD (2019) estimates that about 6,000 households are at risk below Tsho Rolpa. To estimate a proportion to within ±5% at 95% confidence, simple random sampling requires n₀ = 1.96² × 0.5 × 0.5 / 0.05² ≈ 384 households, or about 361 after the finite-population correction n = n₀ / (1 + (n₀ − 1) / N) with N = 6,000. Because households will be sampled in settlement clusters, a design effect of 1.5 would widen the margin for a sample of 360 to about ±6%. We will therefore target 360 households and report the margin actually achieved rather than claim ±5%. The sampling frame will be compiled from ward records in consultation with local officials.

#### 3.3.3 Information Classes

Every record, map layer and chart in Project Bajra will carry exactly one information class (Table 3.4). The class is stored in the database, returned by the API and shown in the interface, so that users can always tell a measurement from a model output or an opinion.

**Table 3.4** *Information classes*

| Class | Meaning | Examples in Project Bajra |
| --- | --- | --- |
| Observed | Measured directly in the field | Asset positions and heights; depths from published bathymetric surveys |
| Remote-sensing derived | Derived from satellite or airborne imagery by a documented method | Lake outlines and areas; expert-annotated outlines |
| Simulated | Output of a physical flood model under stated assumptions | Published Tsho Rolpa breach scenarios |
| Predicted | Output of a machine-learning model | Susceptibility scores, if Gate C is passed |
| Expert assessment | Judgement by qualified specialists | ICIMOD 2020 ranks; results of the expert elicitation |
| Community-reported | Information provided by residents | Survey aggregates; interview themes |
| Demo | Synthetic data for demonstrations and tests | Seeded demonstration records, never mixed with other classes |

### 3.4 Data Preprocessing

**Scene selection.** Each lake's area of interest (AOI) is a buffer around its largest known extent. All Landsat scenes from 1988 and all Sentinel-2 scenes covering the AOI will be listed with their clear fraction. The clearest scene between mid-September and mid-November, after the monsoon and before most lakes freeze, becomes that year's reference observation. Every other usable scene is kept as a flagged observation, because shadowed or frozen scenes are still evidence and are needed to measure how conditions affect error.

**Cloud masking.** Sentinel-2 clouds will be masked with Cloud Score+, with the threshold tuned on the training lakes; GLO used a threshold of 0.6 (Rawlins et al., 2026b). Landsat clouds, cloud shadows and snow will be taken from the Collection 2 quality band. Cloud shadow and terrain shadow will be recorded separately because they have different causes and need different handling.

**Radiometric considerations.** Both archives are used as surface reflectance, so no separate atmospheric correction is planned. Earth Engine's harmonised Sentinel-2 collection removes the radiometric offset introduced with a new processing baseline in January 2022; where Level-2A products are unavailable for early years, Level-1C reflectance will be used and the processing level recorded. Because Landsat TM, ETM+ and OLI bands differ slightly, indices are computed per sensor and sensor is kept as a validation stratum; sensor-specific classifiers will be trained if errors differ substantially.

**Water indices.** NDWI and MNDWI are computed for every scene. On Sentinel-2, NDWI uses 10 m bands but MNDWI depends on a 20 m SWIR band, so its effective resolution stays coarser after resampling. Because MNDWI is the same ratio as the NDSI, a separate snow index would add nothing; the classifier instead receives the band reflectances, whose brightness separates snow from water.

**Terrain and illumination.** The Copernicus DEM is reprojected to UTM zone 45N (EPSG:32645), which contains all three lakes, to compute slope, aspect, a hillshade for each scene's sun elevation and azimuth, and a cast-shadow mask. Reflectance will not be topographically normalised, because such corrections cannot recover a signal in cast shadow, where little direct light arrives; illumination is given to the classifier as a feature instead. Terrain values over the present lake and its margin are masked, because the DEM predates recent growth.

**Image quality assessment.** Each observation will receive quality metrics: the clear, shadowed and ice- or snow-covered fractions of the AOI, the fraction affected by Landsat 7 scan-line gaps, and the sun elevation. Rules based on these metrics will assign an initial quality status, and low-confidence observations will go to a review queue for a team member to inspect.

**Spatial data preparation.** Geometries are stored in WGS 84 (EPSG:4326) with geodesic areas, and raster processing uses UTM zone 45N. Every input file is registered with its name, version and checksum, OpenStreetMap extracts record their snapshot date, and digitised scenario extents record their positional error.

### 3.5 Proposed AI/ML Techniques

#### 3.5.1 Lake Detection

Lake detection is the foundation of the project, since every later analysis uses its output. Three methods will be compared on the same held-out lakes.

The first baseline applies fixed thresholds to NDWI and MNDWI, tuned once on the training lakes. The second chooses an Otsu threshold separately for each scene within the lake's AOI. Both are transparent and widely used, and both are expected to fail in shadow and on partly frozen lakes; how badly they fail is itself a result.

The main model is a Random Forest pixel classifier whose inputs are the band reflectances, NDWI, MNDWI, slope and the modelled hillshade for the scene's sun position. Hillshade is the key addition: it tells the model how much direct light a pixel should receive, so that a dark pixel on a shaded slope is not automatically read as water. Training pixels come from inside and outside the annotated outlines, with difficult conditions oversampled, and hyperparameters are tuned by grouped cross-validation so that no lake informs the tuning of a model later tested on it.

We chose a Random Forest over a deep-learning model for four reasons. The labelled dataset of about 600 lake-dates is small for training a segmentation network. Random Forests run on ordinary laptops without a GPU. Their probability outputs and feature importances are easier to inspect. And GLO already provides a deep-learning product for this region, so the project's contribution lies in per-scene uncertainty and error analysis rather than in a new architecture. A U-Net will be considered in a later phase only if the Random Forest misses its targets on shadowed or frozen lakes and several hundred annotated image chips are available.

Each observation yields a polygon, an area, an area uncertainty, a confidence score and condition flags. The uncertainty adds a boundary term (the perimeter multiplied by half the pixel width) to a classifier term (the change in area when the probability threshold moves from 0.4 to 0.6). The confidence score combines class probabilities near the shoreline with the clear fraction of the AOI. Both will be checked on the test observations: how often the reference area falls inside the stated interval, and whether low-confidence observations really have larger errors.

**Gate A** (planned for 14 May 2027). The detector proceeds to full processing only if, on clear post-monsoon scenes of lakes larger than 0.1 km², it achieves a median IoU of at least 0.85 and a median absolute area error of no more than 5% under leave-one-lake-out validation. If it does not, the features, labels or scene-selection rules will be revised before the lake histories are produced.

#### 3.5.2 Lake Change Detection

For each lake, the per-scene observations form an irregular time series from 1988 to 2026. Trends will be estimated from the reference observations (one per year, post-monsoon, high confidence), with the full series shown alongside and used in a sensitivity analysis. Absolute and percentage change between epochs will be reported with uncertainty propagated from the individual observations.

Long-term trends will be estimated with the Theil–Sen slope and tested with the Mann–Kendall test. Lake-area series are likely to be serially correlated, which makes the standard Mann–Kendall test declare significance too readily, so autocorrelation will be checked and, where present, the test variance will be corrected or a block bootstrap used. Structural breaks will be located with PELT, with the penalty chosen on lakes that have no known events.

Abrupt drainage (RQ2) needs a different rule, because outbursts can happen at any time of year and the first clear scene afterwards may come months later. A sudden loss will be flagged when the area falls between two consecutive high-confidence observations by more than their combined uncertainty. Documented drainages provide positive controls: Langmale in 2017, the Ngole lakes in 2024 and the Purepu lake in 2023 and 2025 (Byers et al., 2019; Khadka et al., 2026; Q. Xu et al., 2026). The lowering of Tsho Rolpa in 2000 and of Imja Tsho in 2016 provides a harder test, since lowering a lake by about 3 m may reduce its area only slightly; whether the pipeline detects these changes will be reported as a measure of sensitivity, not as part of H2. Lakes with no reported events supply the false-flag rate. A flag is always a prompt for manual review, never an alert.

#### 3.5.3 Susceptibility Research

The susceptibility experiment tests whether remotely sensed attributes can reproduce expert hazard rankings or distinguish lakes that have burst. It is designed on the assumption that it may fail.

**Labels.** Two label designs will be analysed separately and never mixed. In the expert-emulation design, the positive class consists of the 47 lakes ranked as potentially dangerous by Bajracharya et al. (2020). Because 1,358 erosional and valley lakes were excluded from that analysis altogether, the negative class will be restricted to lakes that entered the screening but were not ranked, which leaves positives at about 2% of the sample. In the event-based design, lakes that produced an outburst, described by their features before the event, will be compared with matched lakes in similar settings that did not. This second design will be attempted only if enough events have a confirmed source lake and usable pre-event imagery.

**Features.** The candidate features are lake area and growth rate, contact with the parent glacier (from RGI 7.0), the extent of steep slopes above the lake that could shed ice or rock into it, dam-geometry proxies from the DEM, the presence of lakes upstream, elevation and lake type. Several of these attributes resemble the criteria that experts used to rank lakes, so the expert-emulation design is partly circular. Good performance there would show agreement with expert judgement, not an ability to anticipate outbursts.

**Models.** Models will be fitted in order of increasing complexity: a prevalence baseline, a rule-based baseline reproducing ICIMOD's published criteria as far as they are documented, L2-regularised logistic regression, a shallow decision tree, Random Forest and XGBoost. Logistic regression is the reference that the more complex models must beat, because it is transparent and hard to overfit with few positives.

**Validation.** Folds will be formed from sub-basins or spatial blocks rather than at random. Holding out whole major basins is not practical, because 42 of the 47 ranked lakes lie in the Koshi basin (Bajracharya et al., 2020). Class imbalance will be handled with class weights rather than synthetic oversampling, which can leak information between neighbouring samples. The primary metric is PR-AUC, supported by precision and recall among the top-ranked lakes, F1 at a stated threshold, the Brier score and calibration curves, all with bootstrap confidence intervals.

**Interpretation.** SHAP values will show which attributes drive each model's scores, and an area-of-applicability analysis will flag lakes that are unlike the training data (Meyer & Pebesma, 2021). Both describe the behaviour of the model; neither is a causal finding.

**Gate C** (planned for 30 July 2027). A model's scores will appear outside the Research Lab only if the model outperforms the prevalence and rule-based baselines in PR-AUC under spatial cross-validation, with non-overlapping bootstrap intervals; a decision tree, Random Forest or XGBoost model must, in addition, outperform logistic regression in the same way. This prevents complexity from being rewarded for its own sake. Even then, the scores will be presented as a relative ranking among inventoried lakes, labelled "predicted" and shown with their intervals; they will not be described as outburst probabilities. If no model passes, the result will be reported as a negative finding.

#### 3.5.4 Summary of Methods

Table 3.5 summarises the methods, the reason each was chosen and the main limitation the team expects to encounter.

**Table 3.5** *Comparison of AI/ML and statistical methods*

| Method | Role | Why chosen | Main limitation |
| --- | --- | --- | --- |
| Fixed NDWI/MNDWI threshold | Detection baseline | Transparent; standard in the literature | Fails in shadow, on ice and in turbid water |
| Per-scene Otsu threshold | Detection baseline | Adapts to each scene's brightness | Assumes a two-mode histogram; unstable when the lake fills very little or most of the AOI |
| Random Forest with illumination features | Main detector | Works with modest labelled data; runs on a CPU; gives class probabilities | Pixel-based, so ignores shape; may not transfer between sensors |
| U-Net (not in the MVP) | Possible later detector | Learns spatial context | Needs many labelled chips and a GPU |
| Theil–Sen slope with Mann–Kendall test | Trend analysis | Robust to outliers; no normality assumption | Assumes a monotonic trend; affected by serial correlation |
| PELT change-point detection | Break detection | Finds abrupt shifts efficiently | Results depend on the penalty; irregular sampling |
| L2 logistic regression | Susceptibility reference model | Transparent; hard to overfit | Linear in its inputs |
| Random Forest and XGBoost | Experimental susceptibility models | Capture non-linear interactions | Overfitting with only 47 positives |
| SHAP (TreeSHAP for tree models) | Interpretation | Consistent per-feature attributions | Explains the model, not the physical process |

### 3.6 Geospatial Analysis

**Lake boundary polygons.** Each observation's polygon is stored with its scene, method and model version. Areas are calculated geodesically, and simplified geometries are generated for display only, never for measurement.

**Terrain.** The Copernicus DEM GLO-30, ranked best among the 1-arc-second global DEMs in an independent evaluation (Guth & Geoffroy, 2021), is the default scientific terrain; the HMA 8 m DEMs and the 2019 Tsho Rolpa survey add lake-scale detail, for example on dam geometry. Every derived layer records the name, version and checksum of its DEM, and Mapbox terrain is never used in a calculation (Section 4.8).

**River networks.** HydroRIVERS supplies the regional network. Flow paths from each lake outlet will be derived from the scientific DEM, so that assets can be located by their distance downstream of the lake.

**Settlements and infrastructure.** OpenStreetMap, the Department of Electricity Development's hydropower project lists and the field inventory will be combined into one asset layer that records each asset's source and whether it was field-verified. Errors found in the field will be corrected in OpenStreetMap where appropriate.

**Exposure.** Assets will be overlaid on the published scenario extents for each lake, and counts will be reported for each scenario, labelled with the model, the breach assumptions and the source publication. Depths or arrival times at an asset will be reported only where the published study provides them. For RQ4, built-up surface from GHSL will be compared inside the footprints and across the rest of Dolakha district between 2000 and 2018. Because the GHSL layers are interpolated between observed years and extrapolated after 2018 (Pesaresi, 2023), later epochs will not be treated as observations, and the present-day situation will come from OpenStreetMap and the field inventory instead. At 100 m resolution GHSL resolves narrow valley floors poorly, so it will be used for change ratios rather than for counting buildings.

**Published scenario overlays.** Scenario files will be requested from the authors of the published studies. Where they cannot be obtained, extents will be digitised from published figures and their positional error stated. All scenario layers will carry the label "Simulated scenario, not a forecast".

### 3.7 System Development Methodology

The software will be developed iteratively in two-week cycles within the phase plan in Chapter 7. An iterative approach suits a project in which research results shape later features; whether the detector passes Gate A, for example, determines what the platform can show. Each cycle begins by selecting items from a backlog prioritised with the MoSCoW scheme used in Table 4.1 and ends with a working increment and a short review.

Several practices support the scientific requirements. All science code will live in one tested Python package that the pipelines, the API and the notebooks import, so notebooks never hold logic the product depends on. The API contract is defined first with Pydantic schemas, from which the OpenAPI documentation and the TypeScript types used by the frontend are generated. Changes are merged through pull requests reviewed by another team member, with continuous integration running linting, type checks and tests. The tests include unit tests on small reference rasters with known answers, API contract tests and end-to-end tests of the main map interactions. Significant design decisions will be recorded as short architecture decision records, and the definition of done for any new data product includes its provenance record and documentation.

### 3.8 Model Evaluation

Three principles apply to every evaluation. Test lakes and test regions are fixed before model development and never used for tuning. Validation is spatially independent wherever possible: leave-one-lake-out for the detector and spatially blocked folds for the susceptibility models. And results are reported by condition (clear, shadowed, partly frozen, turbid, cloud edge) and by sensor, not only as overall averages. Table 3.6 lists the metrics.

**Table 3.6** *Evaluation metrics*

| Component | Metric | Definition or purpose | Target or use |
| --- | --- | --- | --- |
| Lake detection | Intersection over Union (IoU) | Area of overlap between predicted and reference outlines divided by the area of their union, per lake-date | Gate A: median ≥ 0.85 on clear scenes of lakes larger than 0.1 km² |
| Lake detection | Precision, recall and F1 | Pixel-level agreement for the water class; separates over-detection from under-detection | Reported by condition and sensor |
| Lake detection | Area error | Signed and absolute percentage difference from the reference area | Gate A: median absolute error ≤ 5% |
| Lake detection | Interval coverage | Share of reference areas that fall within the stated uncertainty | Checks whether stated uncertainties are realistic |
| Lake detection | Inter-annotator IoU | Agreement between the two annotators | Practical ceiling on demonstrable accuracy |
| Change analysis | Agreement with published areas | Difference from published values relative to the combined uncertainty | Reported per lake and epoch |
| Change analysis | Event recall | Share of documented drainages flagged in the first clear post-event scene | H2: all test events |
| Change analysis | False-flag rate | Flags per ten lake-years at lakes without reported events | H2: fewer than one |
| Susceptibility | PR-AUC | Area under the precision–recall curve | Primary metric; Gate C |
| Susceptibility | Precision and recall at k | Performance among the top-ranked lakes | Practical usefulness of a ranking |
| Susceptibility | F1 at a stated threshold; Brier score; calibration | Classification quality and reliability of scores | Reported with bootstrap intervals |
| Exposure | Positional accuracy | GNSS accuracy and agreement on the 10% of re-measured assets | Reported per asset type |
| Platform | Acceptance tests | Pass rate against the functional requirements | All "Must" requirements pass |

Hypothesis H1a will be tested with a paired Wilcoxon signed-rank test on per-lake median IoU for the Random Forest and the Otsu baseline, with a bootstrap confidence interval for the difference. Aggregating to lakes first prevents lakes with many scenes from dominating the test. H1b will be tested with a mixed-effects model of absolute area error, with image condition as a fixed effect and lake as a random effect. H3a and H3b will use bootstrap intervals on differences in PR-AUC and permutation tests. Because PR-AUC depends on the proportion of positives, H3b will compare each design's gain over its own prevalence baseline, with ROC-AUC as a secondary, prevalence-independent check. H4 will use growth ratios with bootstrap resampling over settlements, and H5 a logistic regression with settlement random effects.

The platform will be evaluated through acceptance tests against Table 4.1, performance checks on a reference laptop, and a structured walkthrough with the consulted glaciologist or hydrologist, who will review whether the wording and labelling of results could mislead users.

### 3.9 Ethical Considerations

**Institutional approval.** No participant will be contacted before approval from the college's research ethics committee [committee name to be confirmed]. The application, covering the household survey, key-informant interviews and expert elicitation, will be submitted in December 2026 with approval targeted for 1 March 2027. The committee will also be asked whether any external approval is required.

**Informed consent.** Consent information will be read aloud in Nepali or the respondent's preferred local language, and a written copy offered. Consent will be recorded orally, without a signature, so that respondents who cannot read are not excluded. Only adults will be interviewed, and respondents may stop or withdraw at any time without giving a reason. Experts will be asked whether they wish to be acknowledged by name or to remain anonymous.

**Privacy and data protection.** The survey will not record names, exact household locations, or ethnicity or caste unless a research question requires it. Responses will be stored under random identifiers, and any contact list will be held in a separate encrypted file and deleted when the study ends. Survey microdata will be kept in a restricted, encrypted store that the web platform cannot reach, and only settlement-level aggregates with at least five respondents per cell will be published. Nepal's Individual Privacy Act, 2075 (2018) generally requires consent for the collection of personal information and contains provisions for research; how it applies to this study will be confirmed with the ethics committee (Government of Nepal, 2018). Physical datasets will follow the FAIR principles (Wilkinson et al., 2016), and community data the CARE principles of collective benefit, authority to control, responsibility and ethics (Carroll et al., 2020).

**Avoiding harm through communication.** Asking people about flood warnings can cause worry, and a research team has no authority to tell residents whether a lake is safe. Enumerators will be trained not to offer hazard predictions and to refer questions to DHM and the local authorities. Subject to the committee's agreement, respondents will be given a short leaflet listing official warning channels after the interview. The platform will state on every page that it is not a warning system.

**Benefit sharing.** Findings will be returned to participating communities in Nepali, and the infrastructure inventory will be shared with the relevant rural municipalities and DHM.

**Field safety and permits.** Fieldwork will take place downstream during the pre-monsoon window. No team member will visit a lake shore, or the higher Rolwaling villages, without acclimatisation, a trained guide, a satellite communicator and insurance that covers evacuation. Permission will be sought for research in the Gaurishankar Conservation Area, and no drone flights are planned.

**Licences and attribution.** Data will be used under their licences: Copernicus attribution for Sentinel-2 and the Copernicus DEM, share-alike terms for databases derived from OpenStreetMap, and the non-commercial, no-derivatives terms of ICIMOD's 2026 synthesis.

---

## Chapter 4: System Analysis and Design

### 4.1 Proposed System Overview

Project Bajra has two halves. An offline science pipeline turns imagery, terrain and reference data into versioned results, and a web platform presents those results without ever changing them. The platform is intended for three groups of users: students and researchers, who explore the data and the evaluation results; reviewers such as supervisors and consulted glaciologists, who check outputs and their provenance; and, as secondary users, local planners and hydropower safety staff, who may consult the exposure information. The MVP has no user accounts, alerts or notifications.

The platform has six views. The **Overview** lists monitored lakes with their latest observation dates and change summaries. The **3D Explorer** shows lakes and downstream areas on Mapbox terrain. The **Lake Profile** gives each lake's location, area history with uncertainty, change statistics, documented events and published assessments. The **Assessments** view presents published expert hazard assessments, and experimental susceptibility scores only after Gate C; it is called Assessments rather than Risk because Project Bajra does not compute risk (Table 1.1). The **Exposure** view overlays published flood scenarios and assets, and the **Research Lab** publishes datasets, metrics, model documentation, negative results and limitations.

### 4.2 Functional Requirements

Requirements are prioritised with the MoSCoW scheme (Must, Should, Could). All "Must" requirements are needed for the MVP demonstration on 2 July 2027.

**Table 4.1** *Functional requirements*

| ID | Requirement | Priority | Objective |
| --- | --- | --- | --- |
| FR-01 | The system shall list the monitored lakes with name, location, elevation, basin and external identifiers (ICIMOD and GLO). | Must | SO7 |
| FR-02 | The 3D Explorer shall display a satellite basemap on Mapbox terrain, with rotation, tilt up to 85°, terrain exaggeration from 1.0 to 3.0 and a 2D mode. | Must | SO7 |
| FR-03 | Selecting a lake from the list or the map shall move the camera to the lake and open its profile. | Must | SO7 |
| FR-04 | The system shall display lake outlines by date, filtered with a timeline. | Must | SO3 |
| FR-05 | Selecting an outline shall show its date, sensor, area with uncertainty, confidence, method, condition flags, QA status and information class. | Must | SO3 |
| FR-06 | The Lake Profile shall plot the area history with uncertainty bands, distinguish reference from flagged observations, and report trend and change-point results. | Must | SO3, SO4 |
| FR-07 | The system shall compare two dated Sentinel-2 images of a lake with a swipe control. | Should | SO3 |
| FR-08 | The system shall list documented events for each lake with event type (GLOF, cascade or non-GLOF), date precision, source and confidence. | Must | SO4 |
| FR-09 | The Assessments view shall show published expert hazard assessments with citations; experimental susceptibility scores shall appear there only after Gate C is passed. | Must (scores: Could) | SO6 |
| FR-10 | The Exposure view shall overlay published flood-scenario extents labelled with model, scenario and source, under a "Simulated scenario, not a forecast" banner, and list exposed assets with counts. | Must | SO5 |
| FR-11 | Selecting an asset shall show its attributes, photographs (without identifiable people), field-verification status and source. | Should | SO5 |
| FR-12 | A layer panel shall group layers and show, for each, a legend entry, an information-class badge and the source. | Must | SO7 |
| FR-13 | The Research Lab shall present datasets, evaluation metrics, annotation agreement, model cards, negative results and limitations. | Must | SO1–SO6 |
| FR-14 | Every displayed value shall link to its provenance: dataset versions, method, model version and code commit. | Must | SO7 |
| FR-15 | Users shall be able to download published lake-area series as CSV or GeoJSON, with licence and citation text. | Should | SO3 |
| FR-16 | Operators shall be able to run extraction, detection, change and exposure jobs for a lake from the command line, with low-confidence observations routed to a review queue. | Must | SO2–SO5 |

### 4.3 Non-functional Requirements

The non-functional requirements in Table 4.2 carry most of the project's scientific commitments into the software, so each has a stated method of verification.

**Table 4.2** *Non-functional requirements*

| ID | Category | Requirement | Verification |
| --- | --- | --- | --- |
| NFR-01 | Scientific integrity | Every layer, record and chart carries exactly one information class; demo data are never mixed with other classes; no page uses forecasting or warning language. | API test rejecting mixed responses; wording checklist before each release |
| NFR-02 | Reproducibility | Any published result can be regenerated from its recorded code commit and dataset versions. | Re-run of a sample lake before each release |
| NFR-03 | Terrain separation | No calculation reads Mapbox terrain; every derived layer names the scientific DEM it used. | Code-review rule; dependency check on analysis modules |
| NFR-04 | Performance | The 3D Explorer remains usable on a laptop with integrated WebGL2 graphics, with a 2D fallback; Lake Profile API responses return within 2 seconds on the demonstration server (target). | Manual test on a reference laptop; API timing tests |
| NFR-05 | Security | The API uses a read-only database role; the Mapbox public token is restricted to project domains; secrets are held only in environment variables; survey microdata cannot be reached from the API. | Configuration review; token test from an unlisted origin |
| NFR-06 | Privacy | Community data are published only as aggregates with at least five respondents per cell. | Automated suppression check |
| NFR-07 | Accessibility | All controls are keyboard-accessible, palettes are colour-blind-safe, and interface text targets WCAG 2.1 AA contrast (World Wide Web Consortium [W3C], 2018). | Automated accessibility audit and manual keyboard test |
| NFR-08 | Maintainability | Tests run in CI on every pull request; the typed API contract is shared with the frontend; decision records and a data dictionary are kept up to date. | CI status; documentation review |
| NFR-09 | Portability | The full stack runs locally through Docker Compose on Windows (with WSL2), macOS and Linux. | Clean-machine setup test |
| NFR-10 | Cost and licensing | The system runs within Earth Engine's noncommercial tier and Mapbox's free tier for a research demonstration, and every data source records its licence. | Usage monitoring; licence field check |

### 4.4 System Architecture

Project Bajra will be built as a modular monolith: one Python science library, one FastAPI service, one Next.js web application and one PostGIS database, run together with Docker Compose (Figure 4.1). A small team gains little from separate microservices, and clear package boundaries keep open the option of splitting components later. Pipelines run offline from the command line and write their results, with provenance, to the database and a file store. The API is the only route by which the web application reads data, and it cannot write to the science tables. Mapbox supplies basemap and terrain tiles directly to the browser, for display only.

**Figure 4.1** *System architecture*

```mermaid
flowchart TB
  subgraph SRC["External sources"]
    S1["Satellite archives: Sentinel-2, Landsat (Earth Engine or STAC)"]
    S2["Scientific terrain: Copernicus DEM, HMA 8 m DEMs, 2019 Tsho Rolpa survey"]
    S3["Reference data: GLO, ICIMOD inventory, event databases, published scenarios, OSM, GHSL"]
    S4["Field data: annotations, asset inventory, survey (conditional)"]
  end
  subgraph PIPE["Offline pipelines (Python, command line)"]
    A["Detection: classifier, outline, area, uncertainty"]
    B["Change: series, trends, change points"]
    C["Susceptibility: research only, spatial CV, SHAP"]
    E["Exposure: assets in published scenarios"]
  end
  subgraph STORE["Storage"]
    DB[("PostgreSQL + PostGIS: lakes, observations, events, assessments, scores, assets; information class and source on every row")]
    FS[("File store: Cloud-optimised GeoTIFFs, image clips, model files, all checksummed")]
    RS[("Restricted store: encrypted survey microdata, not reachable by the API")]
  end
  API["FastAPI service: read-only, Pydantic schemas, OpenAPI, GeoJSON and vector tiles"]
  WEB["Next.js web application: Overview, 3D Explorer, Lake Profile, Assessments, Exposure, Research Lab"]
  MB["Mapbox: satellite and terrain tiles (display only)"]
  SRC --> PIPE
  PIPE -- "results with provenance" --> DB
  PIPE --> FS
  S4 -. "survey microdata" .-> RS
  DB --> API
  FS --> API
  API -- "JSON, GeoJSON, tiles" --> WEB
  MB -. "display tiles" .-> WEB
```

### 4.5 Data Flow

Figure 4.2 traces data from external sources to the user, for a single lake observation and for the exposure analysis. Two features of the flow are deliberate. A human review step sits between automatic processing and publication, so that low-confidence observations are inspected before users see them. And the API serves only records whose status is "published", so work in progress never reaches the interface.

**Figure 4.2** *Data flow for lake observations and exposure analysis*

```mermaid
flowchart LR
  EXT1[/"Satellite archives"/] --> P1["1. Extract scene stack for lake AOI"]
  EXT2[/"Scientific DEM"/] --> P2
  P1 --> P2["2. Classify water; outline, area, uncertainty, flags"]
  M[("Model registry")] --> P2
  P2 --> P3{"3. QA rules"}
  P3 -- "high confidence" --> D1[("Observations")]
  P3 -- "low confidence" --> Q["Review queue"]
  Q --> RV(["Team reviewer"])
  RV -- "reviewed or rejected" --> D1
  D1 --> P4["4. Update series, trends, change points"]
  P4 --> D1
  EXT3[/"Published scenarios, OSM, GHSL"/] --> P5["5. Exposure overlay"]
  EXT4[/"Field inventory"/] --> P5
  P5 --> D2[("Exposure tables")]
  D1 -- "status = published" --> P6["6. Read-only API"]
  D2 --> P6
  P6 --> U(["Web user"])
```

### 4.6 Database Design

A single PostgreSQL database with the PostGIS extension holds all non-sensitive data, organised in seven schemas: *meta* (sources and dataset versions), *core* (lakes, glaciers and basins), *obs* (scenes and lake observations), *ref* (events and expert assessments), *field* (annotations and asset observations), *ml* (model versions, scores and SHAP values) and *exposure* (scenarios, assets and their overlay). Survey microdata are kept in a separate restricted database. Figure 4.3 shows the core entities and their relationships.

Two rules carry the scientific requirements into the schema. Every row that makes a claim has a non-null information class and a source, enforced with an enumerated type, so the API cannot return an observation, a simulation and a prediction as if they were the same kind of thing. And every result references the dataset versions and model version that produced it, so any number can be traced back to its inputs. The central table illustrates both rules:

```sql
CREATE TYPE data_class AS ENUM ('observed', 'remote_sensing_derived', 'simulated',
  'predicted', 'expert_assessment', 'community_reported', 'demo');
CREATE TYPE qa_status AS ENUM ('auto', 'needs_review', 'reviewed', 'rejected', 'published');

CREATE TABLE obs.lake_observation (
  id                  uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  lake_id             uuid NOT NULL REFERENCES core.lake(id),
  scene_id            uuid REFERENCES obs.scene(id),
  observed_on         date NOT NULL,
  geom                geometry(MultiPolygon, 4326) NOT NULL,
  area_m2             double precision NOT NULL,   -- geodesic area
  area_uncertainty_m2 double precision NOT NULL,
  method              text NOT NULL,               -- e.g. 'otsu_v1', 'rf_v1', 'manual'
  model_version_id    uuid REFERENCES ml.model_version(id),
  confidence          real CHECK (confidence BETWEEN 0 AND 1),
  qa_status           qa_status NOT NULL DEFAULT 'auto',
  data_class          data_class NOT NULL DEFAULT 'remote_sensing_derived',
  provenance          jsonb NOT NULL               -- inputs, checksums, parameters, commit
);
```

**Figure 4.3** *Core entity–relationship diagram*

```mermaid
erDiagram
  SOURCE ||--o{ DATASET_VERSION : "versioned as"
  DATASET_VERSION ||--o{ MODEL_VERSION : "trains"
  LAKE ||--o{ LAKE_OBSERVATION : "observed as"
  SCENE ||--o{ LAKE_OBSERVATION : "provides"
  MODEL_VERSION ||--o{ LAKE_OBSERVATION : "produces"
  LAKE ||--o{ ANNOTATION : "reference outline"
  SCENE ||--o{ ANNOTATION : "drawn on"
  LAKE ||--o{ GLOF_EVENT : "source of"
  LAKE ||--o{ HAZARD_ASSESSMENT : "assessed in"
  SOURCE ||--o{ HAZARD_ASSESSMENT : "published in"
  LAKE ||--o{ SUSCEPTIBILITY_SCORE : "scored"
  MODEL_VERSION ||--o{ SUSCEPTIBILITY_SCORE : "produces"
  LAKE ||--o{ FLOOD_SCENARIO : "modelled for"
  SOURCE ||--o{ FLOOD_SCENARIO : "published in"
  FLOOD_SCENARIO ||--o{ ASSET_EXPOSURE : "contains"
  ASSET ||--o{ ASSET_EXPOSURE : "exposed in"
  ASSET ||--o{ ASSET_OBSERVATION : "checked in field"
  LAKE {
    uuid id PK
    text icimod_id
    text name
    geometry centroid
  }
  LAKE_OBSERVATION {
    uuid id PK
    date observed_on
    float area_m2
    float area_uncertainty_m2
    float confidence
    enum qa_status
    enum data_class
  }
  FLOOD_SCENARIO {
    uuid id PK
    text model
    text breach_assumptions
    enum data_class
  }
  ASSET {
    uuid id PK
    text asset_type
    geometry geom
    bool field_verified
  }
```

### 4.7 Machine Learning Pipeline

Machine learning in Project Bajra runs in batches, never inside a web request (Figure 4.4). Models are trained offline, evaluated under the validation schemes in Section 3.8, and registered with their training dataset version, features, hyperparameters, metrics and code commit. Inference applies a registered model to every scene and stores each output with the version of the model that produced it, so results can be reproduced and a new model never silently changes old results. Each registered model is documented with a model card describing its intended use, training data, performance by condition and known limitations. The two gates control what reaches users: Gate A decides whether detector outputs are used to build the lake histories, and Gate C decides whether susceptibility scores leave the Research Lab.

**Figure 4.4** *Machine learning pipeline and validation gates*

```mermaid
flowchart LR
  subgraph TRAIN["Detector training (offline)"]
    T1["Annotated outlines, training lakes"] --> T2["Pixel sampling stratified by condition"]
    T2 --> T3["Grouped CV tuning, no lake in two folds"]
    T3 --> T4["Leave-one-lake-out evaluation"]
  end
  T4 --> GA{"Gate A"}
  GA -- "fail" --> T2
  GA -- "pass" --> REG[("Model registry: version, data, metrics, commit, model card")]
  REG --> INF["Batch inference on all scenes"]
  INF --> OBS[("Observations with model version")]
  OBS --> CHG["Change analysis"]
  subgraph SUS["Susceptibility experiment"]
    F1["Lake and catchment features"] --> F2["Baselines, LR, RF, XGBoost"]
    F2 --> F3["Spatially blocked CV, bootstrap, SHAP"]
  end
  OBS --> F1
  F3 --> GC{"Gate C"}
  GC -- "pass" --> ASM["Assessments view, labelled 'predicted'"]
  GC -- "fail" --> LAB["Research Lab: negative result"]
```

### 4.8 Geospatial Architecture

**Imagery access.** Earth Engine is used only as an extraction layer behind a scene-source interface; a second implementation reading Cloud-optimised GeoTIFFs from open STAC catalogues keeps the science code independent of Earth Engine's quotas and terms.

**Storage and serving.** Rasters are stored as Cloud-optimised GeoTIFFs, small per-lake layers are served as GeoJSON and large layers such as buildings as PostGIS vector tiles. Dated Sentinel-2 images for comparison will be pre-rendered as small georeferenced clips; a dynamic tile server will be added only if this proves impractical.

**Visual and scientific terrain.** Mapbox Terrain-DEM is designed for display, combines several sources and is not published as a versioned dataset a scientific result could cite, so no slope, flow path, depth or volume in Project Bajra is computed from it. Calculations use only the versioned DEMs in Section 3.6, and the interface labels the basemap "visual terrain" and names the scientific DEM behind every derived layer.

**Boundaries.** Commercial basemaps may draw international boundaries differently from Nepal's official map, so the Survey Department's official boundary will be overlaid where they differ.

### 4.9 User Interface Design

The 3D Explorer is the platform's central view (Figure 4.5). The map occupies at least 70% of the screen. A collapsible panel on the left holds the lake list and the selected lake's profile, the layer panel opens on the right, a timeline along the bottom filters lake outlines by date, and navigation controls float at the top right.

The map uses Mapbox GL JS v3 with the Standard Satellite style and the Terrain-DEM source, following Mapbox's terrain example (Mapbox, n.d.-a). Exaggeration starts at 1.5 and can be set between 1.0 and 3.0, pitch is capped at 85°, a 2D mode serves weak graphics hardware, and the fly-to animation respects reduced-motion settings. The map component is kept alive across page changes because each initialisation counts as a billable load; Mapbox currently lists the first 50,000 web map loads a month as free (Mapbox, n.d.-b), and the public token will be restricted to the project's own web addresses (Mapbox, n.d.-c).

Design rules follow from the information classes. Colour carries meaning only (shades of one hue for time, hatching for simulated layers, dashed outlines for predicted ones), every active layer has a legend entry with its class badge and source, palettes are colour-blind-safe and every control is keyboard-accessible.

Wording is part of the design. The interface will describe what was observed and under which assumptions, for example "Lake area changed by X ± Y km² between [year] and [year] (remote-sensing derived)" or "In published scenario S, the modelled flood reaches settlement V". It will not use phrases such as "danger level", "GLOF risk this week" or "trigger detected". The 3D map visualises terrain and results computed elsewhere; it is not a flood-modelling engine.

**Figure 4.5** *Low-fidelity wireframe of the 3D Explorer (X and Y are placeholders, not results)*

```text
+-------------------------------------------------------------------------------+
| Project Bajra   Overview | 3D Explorer | Lakes | Assessments | Exposure | Lab     |
+------------------+------------------------------------------+-----------------+
| Lakes        [<] |                                    [+]   | Layers          |
| > Tsho Rolpa     |                                    [-]   | [x] Outlines RS |
|   Imja Tsho      |   3D map: satellite image on terrain     | [x] Rivers      |
|                  |   ("visual terrain", Mapbox)       [2D]  | [ ] Scenario SIM|
| Tsho Rolpa       |                                          | [ ] Assets OBS  |
| Dolakha, 4,560 m |                                          |                 |
| Area: X +/- Y km2|   Exaggeration 1.0 ----o---- 3.0         | Legend, sources |
| [area chart with |                                          |                 |
|  uncertainty]    |                                          |                 |
+------------------+------------------------------------------+-----------------+
| Timeline 1988 |----|----|----|----|----|----|----o| 2026        [swipe]     |
+-------------------------------------------------------------------------------+
| Not a warning system. RS = remote-sensing derived; SIM = simulated scenario,  |
| not a forecast; OBS = observed.                                               |
+-------------------------------------------------------------------------------+
```

---

## Chapter 5: Tools and Technologies

### 5.1 Technology Stack

The technology choices follow from three constraints. The science libraries the project depends on are written in Python; the 3D map needs a WebGL library with terrain support; and everything must run on ordinary laptops within free or noncommercial service tiers. Table 5.1 gives the purpose of each technology and the reason it was preferred.

**Table 5.1** *Technology stack*

| Layer | Technology | Purpose in Project Bajra | Reason for choice |
| --- | --- | --- | --- |
| Frontend | Next.js | Routing and rendering for the six views; the map is rendered as a client-only component | Mature React framework; static pages load quickly |
| Frontend | React | Components for panels, timeline, legends and charts | Large ecosystem, including a maintained Mapbox wrapper |
| Frontend | TypeScript | Type-checked frontend code using types generated from the API schema | Stops the frontend drifting from the API contract |
| Frontend | Tailwind CSS | Consistent interface styling | Utility classes keep styling next to components without a custom CSS framework |
| Frontend | Mapbox GL JS | 3D terrain and satellite visualisation, with Project Bajra layers drawn on top | WebGL library with built-in terrain; free tier sufficient for a research demonstration |
| Frontend | Recharts | Area-history charts with uncertainty bands; evaluation plots | Declarative React charts, adequate for time series |
| Backend | Python | Pipelines, science library and API | The geospatial and machine-learning libraries the project needs are Python libraries |
| Backend | FastAPI | Read-only REST API serving JSON, GeoJSON and vector tiles | Generates OpenAPI documentation from type hints |
| Backend | Pydantic | Response schemas; enforces information-class fields at the API boundary | Validation and schema generation in one place |
| Database | PostgreSQL | Relational store with enumerated types, constraints and roles | Integrity rules, such as non-null information classes, are enforced by the database itself |
| Database | PostGIS | Spatial types, geodesic area, spatial indexes and vector tiles | Standard open spatial database; avoids a separate tile server |
| Machine learning | scikit-learn | Random Forest, logistic regression, decision trees and grouped cross-validation (Pedregosa et al., 2011) | Well-documented implementations that run on a CPU |
| Machine learning | XGBoost | Gradient-boosted trees for the susceptibility experiment (Chen & Guestrin, 2016) | Strong baseline for tabular data, with class weighting |
| Machine learning | SHAP | Model explanations, using TreeSHAP for tree models (Lundberg et al., 2020) | Consistent attributions in an established library |
| Geospatial | Google Earth Engine | Scene search, cloud masks and extraction of lake-sized image stacks (Gorelick et al., 2017) | Avoids downloading whole scenes; free for noncommercial use |
| Geospatial | GDAL | Format conversion and reprojection, and the engine beneath Rasterio | Standard geospatial translation library |
| Geospatial | Rasterio | Reading and writing rasters, including Cloud-optimised GeoTIFFs | Pythonic interface to GDAL |
| Geospatial | GeoPandas | Vector analysis: overlays, spatial joins and exposure counts | Combines tables with geometry operations |
| Geospatial | Shapely | Geometry operations: buffers, simplification and validity checks | Used directly and through GeoPandas |
| Geospatial | xarray | Labelled arrays for scene stacks through time | Keeps time, band and coordinate labels with the data, whether it comes from Earth Engine or STAC |
| Development | Git and GitHub | Version control, pull-request review, issue tracking and CI | Shared history and review for a team |
| Development | VS Code | Code editor | Good support for Python, TypeScript and Docker |
| Development | JupyterLab | Exploration and evaluation notebooks, never production logic | Interactive analysis and figure preparation |
| Development | Docker | Reproducible PostGIS and GDAL environment on every machine | Avoids fragile native GDAL installations, especially on Windows |

### 5.2 Supporting Tools

A few further tools are needed for specific tasks: QGIS for annotating lake outlines; KoboToolbox or ODK Collect for offline survey forms, if the survey goes ahead; SciPy for statistical tests; pytest and Playwright for automated testing; and Alembic for database migrations. Two components proposed in the feasibility study, TiTiler for dynamic raster tiles and DVC for versioning large files, will be adopted only if simpler alternatives (pre-rendered image clips and a checksummed dataset-version table) prove inadequate during the architecture phase.

### 5.3 Hardware, Services and Resources

No specialised hardware is required. Development laptops need at least 8 GB of RAM (16 GB recommended) and 50–100 GB of free disk space, and the Random Forest, logistic regression and XGBoost models all train on a CPU. Earth Engine's Community tier provides 150 EECU-hours a month; the Contributor tier, which needs a billing account but does not charge noncommercial projects, provides 1,000 if regional feature extraction for RQ3 needs more (Google, n.d.). The demonstration system can run on one small virtual machine (2 vCPUs, 4–8 GB of RAM). Survey data, if collected, will be kept on an encrypted, college-controlled volume, never on personal cloud drives.

Fieldwork requires tablets or phones with offline forms, a GNSS receiver or a phone that records positional accuracy, a laser rangefinder and spare power banks. The main costs are field travel and accommodation along the Tama Koshi corridor, enumerator and translator fees, equipment, insurance and hosting. A budget will be prepared with the supervisor. [Budget table to be inserted.]

---

## Chapter 6: Expected Outcomes

### 6.1 Deliverables

Table 6.1 lists the expected outcomes and separates those the project commits to from those that depend on approvals, external data or validation results. The MVP demonstration on 2 July 2027 needs only the lake detection, change analysis and exposure components, so the susceptibility experiment and the survey can slip without delaying it.

**Table 6.1** *Expected outcomes and their status*

| # | Outcome | What will be delivered | Status | Evidence of completion |
| --- | --- | --- | --- | --- |
| 1 | Functional Project Bajra web platform | Six views meeting all "Must" requirements; MVP on 2 July 2027 and validated release on 15 October 2027 | Committed | Acceptance-test report; demonstration |
| 2 | Satellite-based lake detection pipeline | Threshold baselines and a Random Forest detector producing areas, uncertainties and condition flags | Committed; Gate A decides which detector is used | Evaluation report and model card |
| 3 | Historical lake-area datasets and visualisations | Per-scene series for 1988–2026 for Tsho Rolpa and Imja Tsho, shown in the Lake Profile | Committed | Documented dataset; platform views |
| 4 | Uncertainty-aware change analysis | Trends, change points and event-detection results answering RQ1 and RQ2 | Committed | Validation report |
| 5 | Original research dataset | Annotated outlines and infrastructure inventory; expert judgements; survey and interviews | Outlines and inventory committed; expert judgements subject to ethics approval; survey conditional | Data dictionary; quality-control report |
| 6 | Mapbox 3D terrain explorer | Lake selection and fly-to, rotation and tilt, terrain exaggeration, dated outlines with timeline, image comparison, layer panel with class badges | Committed | Demonstration on an ordinary laptop |
| 7 | Exposure visualisation on published scenarios | Tsho Rolpa with field-checked assets; Imja Tsho with OpenStreetMap assets | Tsho Rolpa committed; Imja Tsho depends on obtaining scenario files | Exposure tables and map layers |
| 8 | Susceptibility and explainability results | Experiment report with PR-AUC, SHAP and the gate decision | Experiment committed; display outside the Research Lab only if Gate C is passed | Research Lab report, positive or negative |
| 9 | Technical documentation and evaluation reports | Architecture and decision records, data dictionary, model cards, validation report, limitations page and a paper draft on RQ1 | Committed | Repository and final report |

### 6.2 Postponed Work

Several items are deliberately left out of this project, either because they need expertise the team does not have or because they would invite the platform to be read as a forecast: Project Bajra's own hydraulic flood modelling, and with it any depth or velocity layers not taken from published studies; Sentinel-1 radar water mapping, U-Net models and slope-deformation analysis; descriptive weather and climate anomalies; the Lower Barun analysis; regional scaling beyond the lakes in Section 1.6; and any form of alerting or user accounts.

---

## Chapter 7: Project Schedule

### 7.1 Work Plan and Gantt Chart

The plan runs from December 2026 to October 2027 and follows the phases proposed in the feasibility study (Figure 7.1). The phases overlap on purpose. Annotation starts while the platform skeleton is being built, and fieldwork is placed in the pre-monsoon window from mid-March to mid-May, before monsoon rain makes mountain roads and trails unreliable.

**Figure 7.1** *Gantt chart, December 2026 to October 2027*

```mermaid
gantt
  title Project Bajra plan, December 2026 to October 2027
  dateFormat YYYY-MM-DD
  axisFormat %b %Y
  section Phases
  1 Research and feasibility     :p1, 2026-12-02, 2027-01-08
  2 Technical architecture       :p2, 2027-01-11, 2027-02-05
  3 Dataset development          :p3, 2027-01-25, 2027-05-28
  Fieldwork, pre-monsoon         :fw, 2027-03-15, 2027-05-15
  4 ML development               :p4, 2027-03-01, 2027-07-30
  5 Geospatial platform          :p5, 2027-02-15, 2027-06-25
  6 Application integration      :p6, 2027-06-01, 2027-08-27
  7 Validation and documentation :p7, 2027-08-02, 2027-10-15
  section Milestones
  Scope confirmed                :milestone, m1, 2027-01-08, 0d
  Ethics approval target         :milestone, m2, 2027-03-01, 0d
  Gate A                         :milestone, m3, 2027-05-14, 0d
  MVP demonstration              :crit, milestone, m4, 2027-07-02, 0d
  Gate C                         :milestone, m5, 2027-07-30, 0d
  Final demonstration and paper draft :milestone, m6, 2027-10-15, 0d
```

### 7.2 Milestones

**Table 7.1** *Phases and milestones*

| Phase or milestone | Dates | Main deliverables | Exit criterion |
| --- | --- | --- | --- |
| 1. Research and feasibility | 2 Dec 2026 – 8 Jan 2027 | Feasibility report reviewed; proposal approved; ethics application submitted; data requests sent for the 2019 Tsho Rolpa survey and published scenario files | Pilot lake and scope confirmed by the supervisor |
| 2. Technical architecture | 11 Jan – 5 Feb 2027 | Repository, Docker Compose setup, database schema v1, API skeleton, CI, decision records | Architecture review passed |
| 3. Dataset development | 25 Jan – 28 May 2027 | Scene inventories for 1988–2026; annotation guideline v1; about 600 annotated lake-dates; DEM products; reference area table; infrastructure inventory; survey data if approved | Inter-annotator agreement reported; data dictionary complete |
| Fieldwork | 15 Mar – 15 May 2027 | Infrastructure inventory; survey and interviews if approved | Quality-control checks passed |
| 4. ML development | 1 Mar – 30 Jul 2027 | Baselines and Random Forest; lake histories and change analysis; susceptibility experiment | Gate A met; Gate C decided either way |
| 5. Geospatial platform | 15 Feb – 25 Jun 2027 | 3D Explorer with terrain, layers, timeline and lake profiles | Explorer interactions work on an ordinary laptop |
| 6. Application integration | 1 Jun – 27 Aug 2027 | Overview, Lake Profile, Assessments, Exposure and Research Lab views | A pipeline run appears in the interface with its provenance visible |
| 7. Validation and documentation | 2 Aug – 15 Oct 2027 | Validation report, model cards, limitations page, paper draft | External review by a glaciologist |
| Milestone: ethics approval (target) | 1 Mar 2027 | | |
| Milestone: Gate A | 14 May 2027 | | |
| **Milestone: MVP demonstration** | **2 Jul 2027** | | |
| Milestone: Gate C | 30 Jul 2027 | | |
| **Milestone: final demonstration and paper draft** | **15 Oct 2027** | | |

### 7.3 Schedule Assumptions and the Academic Calendar

The schedule assumes three to four students working 15–20 hours a week, ethics approval by 1 March 2027, and timely responses to data requests. It has not been checked against the college's submission deadlines, which were not available when this proposal was drafted. If the academic calendar requires final submission before October 2027, the mismatch should be resolved with the supervisor rather than by compressing every phase. One option would be to treat the MVP demonstration on 2 July 2027 as the assessed submission, with the validation phase continuing as research beyond the assessed project; another would be to remove RQ3 and RQ5 from the assessed scope. Either choice changes what the project can claim, so it should be agreed explicitly.

### 7.4 Risks and Contingencies

**Table 7.2** *Risks and contingencies*

| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
| Ethics approval arrives late and pushes the survey past the pre-monsoon window | Medium | High | Submit in December 2026; the MVP does not depend on survey data; fall back to October–November 2027, after the final demonstration, or drop RQ5 |
| Annotation takes longer than planned | High | Medium | Start in January; prioritise difficult cases; accept 400 lake-dates as a floor |
| The detector fails Gate A | Low to medium | High | Revise features and labels; restrict histories to clear observations; report the shortfall as a finding |
| Published scenario files cannot be obtained | Medium | Medium | Digitise extents from figures and state the positional error |
| Earth Engine quotas or terms change | Medium | Medium | STAC-based scene source; cache extracted data |
| Users read Project Bajra as a warning system | Medium | High | Disclaimers on every page; information-class badges; wording rules; no alert features |
| The susceptibility experiment gives a negative result | High | Low, because it is planned for | Gate defined in advance; negative result reported |
| Access to the 2019 Tsho Rolpa survey data is refused or restricted | Medium | Low | Use the Copernicus DEM and HMA DEMs only |
| A field safety incident | Low | Very high | Downstream-first plan; safety protocol; insurance; satellite communicator |
| A team member leaves or knowledge is lost | Medium | Medium | Decision records, data dictionary, tests and a shared repository |
| Basemap boundaries differ from Nepal's official map | Medium | Medium | Check Mapbox boundary options; overlay the official boundary |

---

## Chapter 8: References

References follow APA 7th edition. They are grouped by type so that peer-reviewed work can be distinguished from preprints, institutional sources, datasets and news reports; within each group they are in alphabetical order. News and agency pages are cited only for recent events and operational facts, and casualty figures taken from them are preliminary. Bibliographic details were checked against the DOI registration agencies (Crossref and DataCite) or the publisher's page on 2 December 2026.

### 8.1 Peer-Reviewed Publications

Benn, D. I., Bolch, T., Hands, K., Gulley, J., Luckman, A., Nicholson, L. I., Quincey, D., Thompson, S., Toumi, R., & Wiseman, S. (2012). Response of debris-covered glaciers in the Mount Everest region to recent warming, and implications for outburst flood hazards. *Earth-Science Reviews*, *114*(1–2), 156–174. <https://doi.org/10.1016/j.earscirev.2012.03.008>

Breiman, L. (2001). Random forests. *Machine Learning*, *45*(1), 5–32. <https://doi.org/10.1023/A:1010933404324>

Byers, A. C., Rounce, D. R., Shugar, D. H., Lala, J. M., Byers, E. A., & Regmi, D. (2019). A rockfall-induced glacial lake outburst flood, Upper Barun Valley, Nepal. *Landslides*, *16*(3), 533–549. <https://doi.org/10.1007/s10346-018-1079-9>

Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., Holbrook, J., Lovett, R., Materechera, S., Parsons, M., Raseroka, K., Rodriguez-Lonebear, D., Rowe, R., Sara, R., Walker, J. D., Anderson, J., & Hudson, M. (2020). The CARE principles for Indigenous data governance. *Data Science Journal*, *19*, Article 43. <https://doi.org/10.5334/dsj-2020-043>

Chen, F., Zhang, M., Guo, H., Allen, S., Kargel, J. S., Haritashya, U. K., & Watson, C. S. (2021). Annual 30 m dataset for glacial lakes in High Mountain Asia from 2008 to 2017. *Earth System Science Data*, *13*(2), 741–766. <https://doi.org/10.5194/essd-13-741-2021>

Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. In *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 785–794). Association for Computing Machinery. <https://doi.org/10.1145/2939672.2939785>

Cook, K. L., Andermann, C., Gimbert, F., Adhikari, B. R., & Hovius, N. (2018). Glacial lake outburst floods as drivers of fluvial erosion in the Himalaya. *Science*, *362*(6410), 53–57. <https://doi.org/10.1126/science.aat4981>

Cook, S. J., & Quincey, D. J. (2015). Estimating the volume of Alpine glacial lakes. *Earth Surface Dynamics*, *3*(4), 559–575. <https://doi.org/10.5194/esurf-3-559-2015>

Emmer, A., Allen, S. K., Carey, M., Frey, H., Huggel, C., Korup, O., Mergili, M., Sattar, A., Veh, G., Chen, T. Y., Cook, S. J., Correas-Gonzalez, M., Das, S., Diaz Moreno, A., Drenkhan, F., Fischer, M., Immerzeel, W. W., Izagirre, E., Joshi, R. C., . . . Yde, J. C. (2022). Progress and challenges in glacial lake outburst flood research (2017–2021): A research community perspective. *Natural Hazards and Earth System Sciences*, *22*(9), 3041–3061. <https://doi.org/10.5194/nhess-22-3041-2022>

Gorelick, N., Hancher, M., Dixon, M., Ilyushchenko, S., Thau, D., & Moore, R. (2017). Google Earth Engine: Planetary-scale geospatial analysis for everyone. *Remote Sensing of Environment*, *202*, 18–27. <https://doi.org/10.1016/j.rse.2017.06.031>

Guth, P. L., & Geoffroy, T. M. (2021). LiDAR point cloud and ICESat-2 evaluation of 1 second global digital elevation models: Copernicus wins. *Transactions in GIS*, *25*(5), 2245–2261. <https://doi.org/10.1111/tgis.12825>

Hall, D. K., Riggs, G. A., & Salomonson, V. V. (1995). Development of methods for mapping global snow cover using moderate resolution imaging spectroradiometer data. *Remote Sensing of Environment*, *54*(2), 127–140. <https://doi.org/10.1016/0034-4257(95)00137-P>

Haritashya, U. K., Kargel, J. S., Shugar, D. H., Leonard, G. J., Strattman, K., Watson, C. S., Shean, D., Harrison, S., Mandli, K. T., & Regmi, D. (2018). Evolution and controls of large glacial lakes in the Nepal Himalaya. *Remote Sensing*, *10*(5), Article 798. <https://doi.org/10.3390/rs10050798>

Harrison, S., Kargel, J. S., Huggel, C., Reynolds, J., Shugar, D. H., Betts, R. A., Emmer, A., Glasser, N., Haritashya, U. K., Klimeš, J., Reinhardt, L., Schaub, Y., Wiltshire, A., Regmi, D., & Vilímek, V. (2018). Climate change and the global pattern of moraine-dammed glacial lake outburst floods. *The Cryosphere*, *12*(4), 1195–1209. <https://doi.org/10.5194/tc-12-1195-2018>

Hemming, V., Burgman, M. A., Hanea, A. M., McBride, M. F., & Wintle, B. C. (2018). A practical guide to structured expert elicitation using the IDEA protocol. *Methods in Ecology and Evolution*, *9*(1), 169–180. <https://doi.org/10.1111/2041-210X.12857>

Huggel, C., Kääb, A., Haeberli, W., Teysseire, P., & Paul, F. (2002). Remote sensing based assessment of hazards from glacier lake outbursts: A case study in the Swiss Alps. *Canadian Geotechnical Journal*, *39*(2), 316–330. <https://doi.org/10.1139/t01-099>

Kayastha, R. B., & Maskey, S. (2024). Glacial lake outburst flood (GLOF) modeling of Tsho Rolpa glacial lake, Nepal. *Proceedings of IAHS*, *387*, 59–63. <https://doi.org/10.5194/piahs-387-59-2024>

Kendall, M. G. (1975). *Rank correlation methods* (4th ed.). Charles Griffin.

Khadka, N., Pandey, V. P., Watson, C. S., Zheng, G., Wu, T., Sharma, K., Rawlins, L. D., Allen, S., Gouli, M. R., & Shrestha, D. (2026). The 2024 cascading glacial lake outburst flood in the Thame Valley of Everest region, Nepal: Process, impacts and implications. *Natural Hazards and Earth System Sciences*, *26*(8), 4131–4152. <https://doi.org/10.5194/nhess-26-4131-2026>

Killick, R., Fearnhead, P., & Eckley, I. A. (2012). Optimal detection of changepoints with a linear computational cost. *Journal of the American Statistical Association*, *107*(500), 1590–1598. <https://doi.org/10.1080/01621459.2012.737745>

Lala, J. M., Rounce, D. R., & McKinney, D. C. (2018). Modeling the glacial lake outburst flood process chain in the Nepal Himalaya: Reassessing Imja Tsho's hazard. *Hydrology and Earth System Sciences*, *22*(7), 3721–3737. <https://doi.org/10.5194/hess-22-3721-2018>

Lehner, B., & Grill, G. (2013). Global river hydrography and network routing: Baseline data and new approaches to study the world's large river systems. *Hydrological Processes*, *27*(15), 2171–2186. <https://doi.org/10.1002/hyp.9740>

Lundberg, S. M., Erion, G., Chen, H., DeGrave, A., Prutkin, J. M., Nair, B., Katz, R., Himmelfarb, J., Bansal, N., & Lee, S.-I. (2020). From local explanations to global understanding with explainable AI for trees. *Nature Machine Intelligence*, *2*(1), 56–67. <https://doi.org/10.1038/s42256-019-0138-9>

Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems*, *30*. <https://papers.nips.cc/paper_files/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html>

Lützow, N., Veh, G., & Korup, O. (2023). A global database of historic glacier lake outburst floods. *Earth System Science Data*, *15*(7), 2983–3000. <https://doi.org/10.5194/essd-15-2983-2023>

Mann, H. B. (1945). Nonparametric tests against trend. *Econometrica*, *13*(3), 245–259. <https://doi.org/10.2307/1907187>

Maurer, J. M., Schaefer, J. M., Rupper, S., & Corley, A. (2019). Acceleration of ice loss across the Himalayas over the past 40 years. *Science Advances*, *5*(6), Article eaav7266. <https://doi.org/10.1126/sciadv.aav7266>

McFeeters, S. K. (1996). The use of the Normalized Difference Water Index (NDWI) in the delineation of open water features. *International Journal of Remote Sensing*, *17*(7), 1425–1432. <https://doi.org/10.1080/01431169608948714>

Meyer, H., & Pebesma, E. (2021). Predicting into unknown space? Estimating the area of applicability of spatial prediction models. *Methods in Ecology and Evolution*, *12*(9), 1620–1633. <https://doi.org/10.1111/2041-210X.13650>

Muñoz-Sabater, J., Dutra, E., Agustí-Panareda, A., Albergel, C., Arduini, G., Balsamo, G., Boussetta, S., Choulga, M., Harrigan, S., Hersbach, H., Martens, B., Miralles, D. G., Piles, M., Rodríguez-Fernández, N. J., Zsoter, E., Buontempo, C., & Thépaut, J.-N. (2021). ERA5-Land: A state-of-the-art global reanalysis dataset for land applications. *Earth System Science Data*, *13*(9), 4349–4383. <https://doi.org/10.5194/essd-13-4349-2021>

Otsu, N. (1979). A threshold selection method from gray-level histograms. *IEEE Transactions on Systems, Man, and Cybernetics*, *9*(1), 62–66. <https://doi.org/10.1109/TSMC.1979.4310076>

Pasquarella, V. J., Brown, C. F., Czerwinski, W., & Rucklidge, W. J. (2023). Comprehensive quality assessment of optical satellite imagery using weakly supervised video learning. In *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)* (pp. 2125–2135). IEEE. <https://doi.org/10.1109/CVPRW59228.2023.00206>

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, *12*, 2825–2830. <https://jmlr.org/papers/v12/pedregosa11a.html>

Ploton, P., Mortier, F., Réjou-Méchain, M., Barbier, N., Picard, N., Rossi, V., Dormann, C., Cornu, G., Viennois, G., Bayol, N., Lyapustin, A., Gourlet-Fleury, S., & Pélissier, R. (2020). Spatial validation reveals poor predictive performance of large-scale ecological mapping models. *Nature Communications*, *11*(1), Article 4540. <https://doi.org/10.1038/s41467-020-18321-y>

Rawlins, L. D., Watson, C. S., Bhambri, R., Khadka, N., & Chand, M. B. (2026b). Glacial Lake Observatory (GLO): Annual dataset of glacial lakes in Nepal and transboundary catchments (2017–2024). *Earth System Science Data*, *18*(7), 5143–5165. <https://doi.org/10.5194/essd-18-5143-2026>

Roberts, D. R., Bahn, V., Ciuti, S., Boyce, M. S., Elith, J., Guillera-Arroita, G., Hauenstein, S., Lahoz-Monfort, J. J., Schröder, B., Thuiller, W., Warton, D. I., Wintle, B. A., Hartig, F., & Dormann, C. F. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography*, *40*(8), 913–929. <https://doi.org/10.1111/ecog.02881>

Rounce, D. R., McKinney, D. C., Lala, J. M., Byers, A. C., & Watson, C. S. (2016). A new remote hazard and risk assessment framework for glacial lakes in the Nepal Himalaya. *Hydrology and Earth System Sciences*, *20*(9), 3455–3475. <https://doi.org/10.5194/hess-20-3455-2016>

Rounce, D. R., Watson, C. S., & McKinney, D. C. (2017). Identification of hazard and risk for glacial lakes in the Nepal Himalaya using satellite imagery from 2000–2015. *Remote Sensing*, *9*(7), Article 654. <https://doi.org/10.3390/rs9070654>

Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLOS ONE*, *10*(3), Article e0118432. <https://doi.org/10.1371/journal.pone.0118432>

Sattar, A., Haritashya, U. K., Kargel, J. S., Leonard, G. J., Shugar, D. H., & Chase, D. V. (2021). Modeling lake outburst and downstream hazard assessment of the Lower Barun Glacial Lake, Nepal Himalaya. *Journal of Hydrology*, *598*, Article 126208. <https://doi.org/10.1016/j.jhydrol.2021.126208>

Sen, P. K. (1968). Estimates of the regression coefficient based on Kendall's tau. *Journal of the American Statistical Association*, *63*(324), 1379–1389. <https://doi.org/10.1080/01621459.1968.10480934>

Sherry, J., & Curtis, A. (2017). At the intersection of disaster risk and religion: Interpretations and responses to the threat of Tsho Rolpa glacial lake. *Environmental Hazards*, *16*(4), 314–329. <https://doi.org/10.1080/17477891.2017.1298983>

Shrestha, B. B., Nakagawa, H., Kawaike, K., & Zhang, H. (2012). Glacial and sediment hazards in the Rolwaling valley, Nepal. *International Journal of Erosion Control Engineering*, *5*(2), 123–133. <https://doi.org/10.13101/ijece.5.123>

Shrestha, F., Steiner, J. F., Shrestha, R., Dhungel, Y., Joshi, S. P., Inglis, S., Ashraf, A., Wali, S., Walizada, K. M., & Zhang, T. (2023). A comprehensive and version-controlled database of glacial lake outburst floods in High Mountain Asia. *Earth System Science Data*, *15*(9), 3941–3961. <https://doi.org/10.5194/essd-15-3941-2023>

Shugar, D. H., Burr, A., Haritashya, U. K., Kargel, J. S., Watson, C. S., Kennedy, M. C., Bevington, A. R., Betts, R. A., Harrison, S., & Strattman, K. (2020). Rapid worldwide growth of glacial lakes since 1990. *Nature Climate Change*, *10*(10), 939–945. <https://doi.org/10.1038/s41558-020-0855-4>

Somos-Valenzuela, M. A., McKinney, D. C., Byers, A. C., Rounce, D. R., Portocarrero, C., & Lamsal, D. (2015). Assessing downstream flood impacts due to a potential GLOF from Imja Tsho in Nepal. *Hydrology and Earth System Sciences*, *19*(3), 1401–1412. <https://doi.org/10.5194/hess-19-1401-2015>

Somos-Valenzuela, M. A., McKinney, D. C., Rounce, D. R., & Byers, A. C. (2014). Changes in Imja Tsho in the Mount Everest region of Nepal. *The Cryosphere*, *8*(5), 1661–1671. <https://doi.org/10.5194/tc-8-1661-2014>

Taylor, C., Robinson, T. R., Dunning, S., Carr, J. R., & Westoby, M. (2023). Glacial lake outburst floods threaten millions globally. *Nature Communications*, *14*(1), Article 487. <https://doi.org/10.1038/s41467-023-36033-x>

Veh, G., Korup, O., von Specht, S., Roessner, S., & Walz, A. (2019). Unchanged frequency of moraine-dammed glacial lake outburst floods in the Himalaya. *Nature Climate Change*, *9*(5), 379–383. <https://doi.org/10.1038/s41558-019-0437-5>

Vollrath, A., Mullissa, A., & Reiche, J. (2020). Angular-based radiometric slope correction for Sentinel-1 on Google Earth Engine. *Remote Sensing*, *12*(11), Article 1867. <https://doi.org/10.3390/rs12111867>

Vuichard, D., & Zimmermann, M. (1987). The 1985 catastrophic drainage of a moraine-dammed lake, Khumbu Himal, Nepal: Cause and consequences. *Mountain Research and Development*, *7*(2), 91–110. <https://doi.org/10.2307/3673305>

Wang, X., Guo, X., Yang, C., Liu, Q., Wei, J., Zhang, Y., Liu, S., Zhang, Y., Jiang, Z., & Tang, Z. (2020). Glacial lake inventory of high-mountain Asia in 1990 and 2018 derived from Landsat images. *Earth System Science Data*, *12*(3), 2169–2182. <https://doi.org/10.5194/essd-12-2169-2020>

Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., Appleton, G., Axton, M., Baak, A., Blomberg, N., Boiten, J.-W., da Silva Santos, L. B., Bourne, P. E., Bouwman, J., Brookes, A. J., Clark, T., Crosas, M., Dillo, I., Dumon, O., Edmunds, S., Evelo, C. T., Finkers, R., . . . Mons, B. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, *3*(1), Article 160018. <https://doi.org/10.1038/sdata.2016.18>

Xu, H. (2006). Modification of normalised difference water index (NDWI) to enhance open water features in remotely sensed imagery. *International Journal of Remote Sensing*, *27*(14), 3025–3033. <https://doi.org/10.1080/01431160600589179>

Zhang, T., Wang, W., An, B., & Wei, L. (2023). Enhanced glacial lake activity threatens numerous communities and infrastructure in the Third Pole. *Nature Communications*, *14*(1), Article 8250. <https://doi.org/10.1038/s41467-023-44123-z>

Zheng, G., Allen, S. K., Bao, A., Ballesteros-Cánovas, J. A., Huss, M., Zhang, G., Li, J., Yuan, Y., Jiang, L., Yu, T., Chen, W., & Stoffel, M. (2021). Increasing risk of glacial lake outburst floods from future Third Pole deglaciation. *Nature Climate Change*, *11*(5), 411–417. <https://doi.org/10.1038/s41558-021-01028-3>

### 8.2 Preprints (Not Yet Peer Reviewed)

Kahn, M., Arjel, M., Adhikari, N., Sherpa, M., & Pope, J. (2026). *Which site, and when: A free-satellite-data test of Himalayan glacial lake bursts, landslides, and ice floods* [Preprint]. arXiv. <https://doi.org/10.48550/arXiv.2608.12422>

Xu, Q., Kang, S., Du, W., Wu, W., Hu, Z., He, X., Cao, B., & Xie, B. (2026). *Brief communication: Repeated supraglacial lake drainage from the Purepu Glacier system, central Himalaya* [Preprint]. EGUsphere. <https://doi.org/10.5194/egusphere-2026-4065>

### 8.3 Reports, Guidance, Standards and Legislation

Bajracharya, S. R., Maharjan, S. B., Shrestha, F., Sherpa, T. C., Wagle, N., & Shrestha, A. B. (2020). *Inventory of glacial lakes and identification of potentially dangerous glacial lakes in the Koshi, Gandaki, and Karnali River Basins of Nepal, the Tibet Autonomous Region of China, and India*. International Centre for Integrated Mountain Development; United Nations Development Programme. <https://doi.org/10.53055/ICIMOD.773>

GAPHAZ. (2017). *Assessment of glacier and permafrost hazards in mountain regions: Technical guidance document*. Standing Group on Glacier and Permafrost Hazards in Mountains of the International Association of Cryospheric Sciences and the International Permafrost Association. <https://geoclimalp.irpi.cnr.it/wp-content/uploads/2020/08/gaphaz.pdf>

Project Bajra Team. (2026). *Project Bajra Phase 1 research and technical feasibility report* [Unpublished internal report]. [College name].

Government of Nepal. (2018). *The Individual Privacy Act, 2075 (2018)*. <https://lpr.adb.org/resource/privacy-act-2075-2018-nepal>

International Centre for Integrated Mountain Development. (2011). *Glacial lakes and glacial lake outburst floods in Nepal*. <https://documents1.worldbank.org/curated/en/150061467986261271/pdf/98829-WP-Box393178B-PUBLIC-Glacial-lakes-and-glacial-late-outburst-floods-in-Nepal.pdf>

International Centre for Integrated Mountain Development. (2019, July 24). *Reassessing Tsho Rolpa glacial lake*. <https://icimod.org/reassessing-tsho-rolpa-glacial-lake/>

International Centre for Integrated Mountain Development. (2026a). *Understanding the Gyirong–Rasuwa disaster of 26 August 2026: A preliminary synthesis*. <https://doi.org/10.53055/ICIMOD.1150>

International Centre for Integrated Mountain Development. (2026b, August 28). *Kyirong–Rasuwa flood 2026: Nepal–China cryosphere risk* [Resource page]. <https://www.icimod.org/kyirong-rasuwa-flood-2026-nepal-china-border/>

United Nations Office for Disaster Risk Reduction. (2017). *Sendai Framework terminology on disaster risk reduction*. <https://www.undrr.org/terminology>

United Nations Office for Disaster Risk Reduction. (2025, June 20). *An impact-based early warning module in Nepal's BIPAD portal* [Case study]. <https://www.undrr.org/resource/case-study/impact-based-early-warning-module-nepals-bipad-portal>

World Wide Web Consortium. (2018). *Web Content Accessibility Guidelines (WCAG) 2.1* [W3C Recommendation]. <https://www.w3.org/TR/WCAG21/>

### 8.4 Datasets

Earth Resources Observation and Science Center. (2020a). *Landsat 4-5 Thematic Mapper Level-2, Collection 2* [Data set]. U.S. Geological Survey. <https://doi.org/10.5066/P9IAXOVV>

Earth Resources Observation and Science Center. (2020b). *Landsat 7 Enhanced Thematic Mapper Plus Level-2, Collection 2* [Data set]. U.S. Geological Survey. <https://doi.org/10.5066/P9C7I13B>

Earth Resources Observation and Science Center. (2020c). *Landsat 8-9 Operational Land Imager / Thermal Infrared Sensor Level-2, Collection 2* [Data set]. U.S. Geological Survey. <https://doi.org/10.5066/P9OGBGM6>

European Space Agency. (2022). *Sentinel-2 MSI Level-2A BOA reflectance* [Data set]. <https://doi.org/10.5270/S2_-znk9xsj>

European Space Agency & Airbus. (2022). *Copernicus DEM* [Data set]. <https://doi.org/10.5270/ESA-c5d3d65>

Maharjan, S. B., Joshi, S., Peppa, M. V., Xiao, W., & Liang, Q. (2021). *Digital elevation models and bathymetry data of Tsho Rolpa glacier lake, Nepal, 2019* [Data set]. NERC EDS Environmental Information Data Centre. <https://doi.org/10.5285/8e483692-3b65-41d2-a7fd-5a3cd589a71c>

OpenStreetMap contributors. (n.d.). *OpenStreetMap* [Data set]. OpenStreetMap Foundation. <https://www.openstreetmap.org>

Pesaresi, M. (2023). *GHS-BUILT-S R2023A: GHS built-up surface grid, derived from Sentinel2 composite and Landsat, multitemporal (1975–2030)* [Data set]. European Commission, Joint Research Centre. <https://doi.org/10.2905/9F06F36F-4B11-47EC-ABB0-4F8B7B1D72EA>

Rawlins, L. D., Watson, C. S., Bhambri, R., Khadka, N., & Chand, M. B. (2026a). *Datasets supporting: Glacial Lake Observatory (GLO): A dataset of glacial lakes in Nepal and transboundary catchments (2017–2024)* [Data set]. Zenodo. <https://doi.org/10.5281/zenodo.17802333>

RGI Consortium. (2023). *Randolph Glacier Inventory: A dataset of global glacier outlines* (Version 7) [Data set]. NASA National Snow and Ice Data Center Distributed Active Archive Center. <https://doi.org/10.5067/f6jmovy5navz>

Shean, D. (2017). *High Mountain Asia 8-meter DEMs derived from along-track optical imagery* (Version 1) [Data set]. NASA National Snow and Ice Data Center Distributed Active Archive Center. <https://doi.org/10.5067/GSACB044M4PK>

### 8.5 Technical Documentation

Google. (n.d.). *Earth Engine noncommercial tiers*. Google for Developers. Retrieved December 2, 2026, from <https://developers.google.com/earth-engine/guides/noncommercial_tiers>

Mapbox. (n.d.-a). *Add 3D terrain to a map*. Mapbox GL JS documentation. Retrieved December 2, 2026, from <https://docs.mapbox.com/mapbox-gl-js/example/add-terrain/>

Mapbox. (n.d.-b). *Mapbox pricing*. Retrieved December 2, 2026, from <https://www.mapbox.com/pricing/>

Mapbox. (n.d.-c). *Token management*. Mapbox accounts and pricing documentation. Retrieved December 2, 2026, from <https://docs.mapbox.com/accounts/guides/tokens/>

### 8.6 News and Programme Pages

Chalise, A. (2025, November 11). Hydropower on thin ice. *Nepali Times*. <https://nepalitimes.com/hydropower-on-thin-ice>

Green Climate Fund. (2026, September 4). *Strengthening resilience to glacier risks in Nepal and beyond* [News release]. <https://www.greenclimate.fund/about/news-and-updates/strengthening-resilience-glacier-risks-nepal-and-beyond>

Mandal, C. K. (2018, July 31). Lack of telecom network drops Tsho-Rolpa lake level updates. *The Kathmandu Post*. <https://kathmandupost.com/miscellaneous/2018/07/31/lack-of-telecom-network-drops-tsho-rolpa-lake-level-updates>

Pandey, U. R. (2026, September 6). Nepal is draining four glacial lakes. Scientists say it is not enough. *The Kathmandu Post*. <https://kathmandupost.com/climate-environment/2026/09/06/nepal-is-draining-four-glacial-lakes-scientists-say-it-is-not-enough>

Pokhrel, M. (2025, August 27). *Nepal and China agree to cooperate on glacial lake flooding, as warming hikes threat*. Climate Home News. <https://climatechangenews.com/2025/08/27/nepal-and-china-agree-to-cooperate-on-glacial-lake-flooding-as-warming-hikes-threat/>

Rasuwa flood likely a GLOF. (2025, July 8). *Nepali Times*. <https://nepalitimes.com/news/rasuwa-flood-likely-a-glof>

Ratopati. (2026, September 10). *1,377 dead, 5,130 missing in Rasuwa flood*. <https://english.ratopati.com/story/78638>

---

## Appendix A: Assumptions and Decisions Requiring Supervisor Confirmation

The proposal rests on the assumptions below. Each needs to be confirmed, or a decision made, before the proposal is finalised.

| # | Item | Assumption in this draft | Decision or information needed |
| --- | --- | --- | --- |
| 1 | Institutional details | Placeholders on the title page, in the declaration and for the ethics committee | Names, registration numbers, supervisor, programme, college, university and submission date |
| 2 | Format and length | About 10–15 pages of substantive content; APA 7th edition | The college's template, page limit and citation style, and whether a particular Gantt or budget format is required |
| 3 | Academic calendar | The project runs from December 2026 to October 2027 | Submission deadlines; if earlier than October 2027, one of the options in Section 7.3 |
| 4 | Team size and effort | Three to four students at 15–20 hours a week | Actual team size and availability |
| 5 | Fieldwork requirement | Original fieldwork is required, which makes Tsho Rolpa the pilot | Whether fieldwork is required; if not, Imja Tsho becomes the pilot (Section 3.2) |
| 6 | Ethics route | The college committee; application in December 2026; approval by 1 March 2027 | The committee, its timetable, whether expert elicitation and the post-interview leaflet need approval, and whether any external approval is required |
| 7 | Survey scope (RQ5) | Conditional; about 360 households | Keep, reduce or drop |
| 8 | Title | The title names "GLOF Susceptibility Assessment" | Whether the title should signal that susceptibility is an exploratory, gated component |
| 9 | Expert support | A glaciologist or hydrologist adjudicates annotations and reviews outputs; 8–15 experts take part in the elicitation | Named contacts at DHM, ICIMOD or universities, and authorship rules |
| 10 | Data access | The 2019 Tsho Rolpa survey data and published scenario files can be obtained | Licence of the 2019 dataset; responses from the authors of the scenario studies |
| 11 | Field access and permits | Road access along the Tama Koshi; permission needed for the Gaurishankar Conservation Area | Access, permit procedure and the final field corridor |
| 12 | Budget | Not yet estimated | A budget and funding source for travel, enumerators, equipment, insurance and hosting |
| 13 | Service accounts | Earth Engine noncommercial Community tier; Mapbox free tier of 50,000 web map loads a month (as listed on 2 December 2026) | Institutional accounts, and confirmation that the project qualifies as noncommercial |
| 14 | Open release | Code released as open source; derived data under licences compatible with their sources; dataset DOI | The college's intellectual property and publication policy |
| 15 | Generative AI disclosure | Placeholder in the declaration | The college's policy, and completion of the statement |
| 16 | Lower Barun | Future expansion only | Confirmation that it is outside the assessed scope |
| 17 | Official boundary | Survey Department boundary overlaid on the basemap | Source and permitted use of the official boundary data |
