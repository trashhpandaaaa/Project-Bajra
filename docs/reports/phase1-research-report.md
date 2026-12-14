# Project Bajra — Phase 1 Research & Technical Feasibility Report

As of 2 December 2026 · Draft for team review

> This file is an export of the project's working document ([Claude Doc](https://claude.ai/artifact/Jh25xoaYbyeL69xU3vwNji), revision 36, access-controlled) with three additions: Appendix A keeps research notes that did not fit the report body, Appendix B lists open verification items, and Appendix C records how the research was done. The two diagrams are redrawn as Mermaid blocks. Evidence tags: **[E]** established, **[R]** recommendation, **[A]** assumption, **[P]** preliminary.

## Executive summary

[R] Project Bajra is feasible and credible if it is built on observed lake change and published flood scenarios, and treats outburst prediction as a research question, not a product feature. Pilot it on Tsho Rolpa and demo an MVP on 2 July 2027.

### What the evidence says

- [E] Nepal recorded at least 24 outbursts by 2011. The three most recent major events (Thame 2024, Rasuwa 2025, Rasuwa 2026) came from small lakes, a Tibetan supraglacial lake and a lake-free rock–ice cascade. Regional assessments had missed the Thame lakes, and the 2026 event began without a lake, so lists of large dangerous lakes are not enough on their own.
- [E] Lake growth does not translate simply into more floods: Himalayan GLOFs have held at about 1.3 a year since the late 1980s. Risk is still projected to almost triple as lakes develop.
- [E] Annual mapping of Nepal's lakes now exists (Glacial Lake Observatory, 2017–2024). Project Bajra's real contributions are per-scene lake histories with stated uncertainty, honest model validation, exposure that changes over time, and community preparedness.
- [E] Susceptibility labels are scarce and partly circular, and a 2026 preprint finds near-chance skill against matched controls. Module C must pass a validation gate before it reaches users.
- [E] All core data are free. Earth Engine caps noncommercial compute and needs a paid licence for commercial use; Mapbox's first 50,000 web map loads a month are free.

### Decisions recommended

| Decision | Recommendation |
| --- | --- |
| Pilot lake | Tsho Rolpa (4.25 of 5), with Imja Tsho (4.15) as benchmark and Lower Barun (3.40) for phase 2 |
| Research question | RQ1: per-scene lake area histories, 1988–2026, and the Himalayan confounders behind their errors |
| First ML model | A Random Forest water classifier with DEM-modelled illumination; logistic regression is the first susceptibility baseline |
| MVP | Lake histories, 3D Explorer, lake profiles, exposure on published scenarios, Research Lab |
| Postponed | Susceptibility scores in the Risk page, trigger-style alerts, own flood modelling, U-Net, radar water mapping |
| Timeline | MVP demo 2 July 2027; validated release and paper draft 15 October 2027 |

Reviewers need to confirm three things: the pilot lake, whether original fieldwork is required (it decides the pilot), and the MVP scope.

## How to read this report

Every substantive statement carries an evidence tag, and the risk vocabulary follows UNDRR (2017) and GAPHAZ (2017), so a susceptibility score can never be read as a flood forecast.

The report is written for the Project Bajra team and its reviewers: supervisors, Karkhana mentors and the glaciologists or hydrologists we consult. It assumes software and ML literacy, and defines glaciology terms where they first appear.

### Evidence tags

| Tag | Meaning | Example |
| --- | --- | --- |
| **[E] Established** | Supported by cited peer-reviewed papers, official datasets or agency reports | Global glacial lake volume grew about 48% from 1990 to 2018 (Shugar et al., 2020) |
| **[R] Recommendation** | The author's design or research judgement; open to challenge | Use Tsho Rolpa as the pilot lake |
| **[A] Assumption** | Taken as given for planning; the team must confirm it | A team of three to four part-time undergraduates |
| **[P] Preliminary** | Reported by agencies, media or preprints, not yet settled in peer-reviewed work | Cause and final toll of the 26 August 2026 Rasuwa disaster |

### Risk vocabulary

| Term | Definition used in Project Bajra | What Project Bajra may claim | Source |
| --- | --- | --- | --- |
| Susceptibility | "A relative measure of the likelihood (or probability) that a hazard will occur or initiate from a given site, based on intrinsic properties and dynamic characteristics of that site." Here the site is a lake. No time window or magnitude is implied. | "Lake X scores in the top 10% of Nepal's inventoried lakes under model M" | GAPHAZ (2017), susceptibility and stability assessment |
| Hazard | A function of the probability that an event occurs and its intensity (GAPHAZ: Hazard = f(probability, intensity)), mapped along the flow path as extent, depth and velocity. GAPHAZ places forecasting and early warning outside hazard assessment. | "In published scenario S, the modelled flood reaches village V at depth d" | GAPHAZ (2017) impact assessment; [UNDRR hazard](https://www.undrr.org/terminology/hazard) |
| Exposure | "The situation of people, infrastructure, housing, production capacities and other tangible human assets located in hazard-prone areas" | Counts of assets inside a named scenario footprint | [UNDRR exposure](https://www.undrr.org/terminology/exposure) |
| Vulnerability | "The conditions determined by physical, social, economic and environmental factors or processes which increase the susceptibility of an individual, a community, assets or systems to the impacts of hazards" | Not modelled in the MVP. Survey data describe preparedness, not a vulnerability index. | [UNDRR vulnerability](https://www.undrr.org/terminology/vulnerability) |
| Risk | Potential adverse consequences from the interaction of hazard, exposure and vulnerability | Not computed in the MVP | IPCC (2022) AR6 WGII glossary |
| Anomaly | An observation outside a stated statistical baseline | "Unusual against the 1991–2020 baseline", never "trigger detected" | [R] |

UNDRR also uses "susceptibility" inside its vulnerability definition, meaning people's sensitivity to impacts. Project Bajra uses the word only for lakes.

### Information classes

Every record, map layer and chart in Project Bajra carries exactly one class, shown in the UI and stored in the database (section 13): **observed** (measured in situ), **remote-sensing derived**, **simulated** (a flood-model scenario), **predicted** (an ML output), **expert assessment**, **community-reported** and **demo**. Demo data never mixes with the other classes in a view.

## 1. Scientific background of Himalayan GLOFs

[E] A glacial lake outburst flood (GLOF) is the sudden release of water held by a glacier or its moraines. In Nepal the main threat comes from moraine-dammed lakes, and most documented outbursts began with ice or rock falling into a lake. [E] Lake growth does not translate simply into more floods: Himalayan GLOFs have held at about 1.3 per year since the late 1980s while lakes expanded ([Veh et al., 2019](https://doi.org/10.1038/s41558-019-0437-5)).

### 1.1 Lake types that matter in Nepal

| Lake type | What holds the water | Typical failure path | Nepal examples |
| --- | --- | --- | --- |
| Moraine-dammed proglacial | Loose, sometimes ice-cored moraine, up to about 100 m high | Seepage and piping, ice-core melt, channel incision, displacement-wave overtopping | Imja Tsho, Tsho Rolpa, Lower Barun, Dig Tsho (1985), Tam Pokhari (1998) |
| Supraglacial | Glacier ice on a debris-covered tongue | Drainage through englacial conduits; ponds can merge into large lakes | Purepu glacier, Tibet, which drained into Nepal in 2025 |
| Ice-dammed | A glacier blocking a valley | Repeated drainage as the ice dam floats or fails | Rare in Nepal; common in the Karakoram |
| Bedrock-dammed | A bedrock sill | Overtopping waves only; the dam itself is stable | Many small cirque lakes |
| Debris- or avalanche-dammed | A landslide, avalanche or debris-flow deposit | Overtopping, then rapid incision | Arun River (2017), Lhende Khola (2026) |

Failure paths follow [GAPHAZ (2017)](https://geoclimalp.irpi.cnr.it/wp-content/uploads/2020/08/gaphaz.pdf); events are detailed in section 2.

### 1.2 How the lakes formed

- [E] Long, flat, debris-covered glaciers respond to mass loss by thinning rather than retreating, so large lakes "typically develop through the gradual expansion and coalescence of supraglacial ponds" (GAPHAZ, 2017; Benn et al., 2012). Imja Tsho is the textbook case.
- [E] Himalayan ice loss doubled, from −0.22 ± 0.13 m w.e. per year in 1975–2000 to −0.43 ± 0.14 m w.e. per year in 2000–2016, consistent with regional atmospheric warming ([Maurer et al., 2019](https://doi.org/10.1126/sciadv.aav7266)).
- [E] Worldwide, glacial lake number, area and volume grew 53%, 51% and 48% between 1990 and 2018, with volume reaching about 156.5 km³ ([Shugar et al., 2020](https://doi.org/10.1038/s41558-020-0855-4)).

### 1.3 How moraine dams fail

- [E] GAPHAZ (2017) gives three breach routes: seepage, fine-sediment loss and degrading ice cores; retrogressive channel erosion that incises the dam; and rapid inflow from rain or snowmelt, or displacement waves from ice or rock avalanches. Once a channel incises, breach erosion is self-enhancing until outflow falls.
- [E] Mass movements into lakes dominate Nepal's record: ice avalanches into Dig Tsho in 1985 and Tam Pokhari in 1998, and a rockfall-triggered rock–ice avalanche into Langmale in 2017 (Vuichard and Zimmermann, 1987; [Byers et al., 2019](https://doi.org/10.1007/s10346-018-1079-9)).
- [E] Earthquakes are a plausible but weakly evidenced trigger. The 2015 Gorkha earthquake "did not cause any significant moraine dam instability" (Kargel et al., 2016, cited in GAPHAZ, 2017).
- [E] A displacement wave can overtop a dam without breaching it, so the same lake can produce a second event (GAPHAZ, 2017).

### 1.4 Process chains and cascades

- [E] Outburst water entrains sediment and often becomes a debris flow. The 2016 Bhote Koshi GLOF moved boulders up to about 6 m across and widened the channel, with an impact that far exceeded the 2009–2016 monsoon floods ([Cook et al., 2018](https://doi.org/10.1126/science.aat4981)).
- [E] Chains cross hazard types. The 2017 Langmale flood dammed the Arun River into a lake 2–3 km long (Byers et al., 2019).
- [P] Nepal's deadliest recent disaster had no lake at its start. On 26 August 2026 a rock-and-ice collapse in the Langtang region sent a debris-laden surge down the Lhende Khola, Bhote Koshi and Trishuli. ICIMOD calls it "a cascading cryospheric geohazard rather than a conventional glacial lake outburst flood" ([ICIMOD, 2026](https://lib.icimod.org/records/qdvc1-tc123)).

### 1.5 What the evidence says about frequency and the future

- [E] Veh et al. (2019) built an automated Landsat inventory from the late 1980s. They found "the average annual frequency of 1.3 GLOFs has no credible posterior trend despite reported increases in glacial lake areas", so outbursts per unit lake area have fallen.
- [E] Globally, moraine-dam GLOFs rose around 1930 as a lagged response to post-Little Ice Age warming, then declined in recent decades; increases are predicted for the coming decades ([Harrison et al., 2018](https://doi.org/10.5194/tc-12-1195-2018)).
- [E] Across the Third Pole, GLOF risk "will potentially almost triple" as lakes keep developing. Risk centres on the eastern Himalaya today, with new hotspots emerging westward and in transboundary basins ([Zheng et al., 2021](https://doi.org/10.1038/s41558-021-01028-3)).
- [E] About 15 million people worldwide are exposed to potential GLOFs. High Mountain Asia's population is the most exposed, with about 1 million people within 10 km of a glacial lake ([Taylor et al., 2023](https://doi.org/10.1038/s41467-023-36033-x)).
- [E] Small lakes are underrated. The Thame lakes that failed in 2024 were 0.11 km² or smaller and had been "missed in the previous GLOF hazard and risk assessments" ([Khadka et al., 2026](https://doi.org/10.5194/nhess-26-4131-2026)).

### 1.6 Implications for Project Bajra

- [R] Treat lake-area growth as a monitoring signal, never as an outburst predictor on its own.
- [R] Assess susceptibility with the lake's surroundings: avalanche and rockfall source areas, dam geometry and upstream lakes.
- [R] Keep small and new lakes in scope. ICIMOD's 0.003 km² minimum equals 30 Sentinel-2 pixels; Landsat-era mapping needs about 0.01 km² (11 pixels) to be reliable.
- [R] State the scope in the product itself: Project Bajra monitors lakes and downstream exposure, not every cryosphere hazard. The 2026 Rasuwa disaster shows why users must see that boundary.

## 2. Nepal's documented GLOF events

[E] ICIMOD counted at least 24 GLOFs affecting Nepal by 2011: 14 originating inside Nepal and 10 crossing from Tibet ([ICIMOD, 2011](https://documents1.worldbank.org/curated/en/150061467986261271/pdf/98829-WP-Box393178B-PUBLIC-Glacial-lakes-and-glacial-late-outburst-floods-in-Nepal.pdf)). The 2020 inventory's foreword gives 26 since 1977 ([Bajracharya et al., 2020](https://nepal.un.org/sites/default/files/2020-10/Inventory_Glacial_Lakes_2020_Full2.pdf)). All three candidate pilot basins have outburst history: Tama Koshi (1991), Dudh Koshi (1977, 1985, 1998, 2024) and Arun (2017).

| Date | Source | River basin | Type and trigger | Reported impacts | Sources |
| --- | --- | --- | --- | --- | --- |
| 26 Aug 2026 | Rock-and-ice collapse in the Langtang region, into the Lhende Khola on the border | Bhote Koshi–Trishuli | [P] Not a GLOF: a cascading rock–ice avalanche and debris-laden surge; a temporary river blockage is still being assessed | [P] 1,377 bodies recovered and 5,130 missing as of 10 Sep 2026 (NDRRMA); hydropower plants, bridges and river gauges destroyed | [ICIMOD, 2026](https://lib.icimod.org/records/qdvc1-tc123); [Ratopati, 2026](https://english.ratopati.com/story/78638) |
| 8 Jul 2025 | Supraglacial lake on Purepu glacier, Gyirong, Tibet | Lhende Khola–Bhote Koshi–Trishuli | [P] Supraglacial lake drainage of about 0.68 km²; about 7.2 million m³ released over about 35 hours | Early reports: 9 dead, 20 missing; border bridge washed away; about 230 MW of hydropower knocked out | [Nepali Times, 2025](https://nepalitimes.com/news/rasuwa-flood-likely-a-glof); Zhang et al. (2026, in press) |
| 16 Aug 2024 | Upper and lower Ngole lakes, Thame valley | Bhote Koshi (Khumbu)–Dudh Koshi | [E] Cascade: the upper lake's outburst overtopped and breached the lower lake's moraine dam; trigger modelled as a hydrological tipping point or a displacement wave | About 0.77 million m³ released; peak above 800 m³/s; reached Thame in 22 minutes; USD 6.18 million losses in one rural municipality | [Khadka et al., 2026](https://doi.org/10.5194/nhess-26-4131-2026) |
| 15 Jun 2021 | Melamchi headwaters | Melamchi–Indrawati | [E] Multi-cause cascade: intense rainfall, river damming and outburst, moraine disintegration at a glacial lake | Settlements and riverbanks damaged down to Melamchi Bazaar | [ICIMOD, 2021](https://lib.icimod.org/record/35284) |
| 20 Apr 2017 | Langmale lake, upper Barun valley | Barun–Arun | [E] Rockfall from Saldim Peak set off a rock–ice avalanche into the lake | Canyons cut along the Barun; a temporary 2–3 km lake on the Arun | [Byers et al., 2019](https://doi.org/10.1007/s10346-018-1079-9) |
| 5 Jul 2016 | Moraine-dammed lake in the Bhote Koshi headwaters, Tibet | Bhote Koshi–Sun Koshi | [E] Moraine-dam failure | Boulders up to about 6 m moved; channel widened by several metres | [Cook et al., 2018](https://doi.org/10.1126/science.aat4981) |
| 15 Aug 2003 and 8 Aug 2004 | Kabache Lake | Madi | [E] Moraine collapse | Not documented | ICIMOD (2011) |
| 3 Sep 1998 | Tam Pokhari (Sabai Tsho) | Hinku–Dudh Koshi | [E] Ice avalanche; surge wave overtopped the moraine dam | Lives lost; NRs 156 million (about USD 2 million) in damage | ICIMOD (2011) |
| 12 Jul 1991 | Chubung Lake | Tama Koshi | [E] Moraine collapse | Houses and farmland destroyed | ICIMOD (2011) |
| 4 Aug 1985 | Dig Tsho, Langmoche glacier | Bhote Koshi (Khumbu)–Dudh Koshi | [E] Ice avalanche; surge wave; complete breach releasing 6–10 million m³ in about 4 hours | Nearly completed Namche Small Hydel destroyed; 4–5 lives lost; 14 bridges; long sections of the Everest trail | ICIMOD (2011); Vuichard and Zimmermann (1987) |
| 11 Jul 1981 | Zhangzangbo (Cirenmaco), Tibet | Bhote Koshi–Sun Koshi | [E] Avalanche-triggered outburst | Friendship Bridge and Sun Koshi hydropower intake destroyed; Arniko Highway damaged; about USD 3 million losses | ICIMOD (2011); Bajracharya et al. (2020) |
| 23 Jun 1980 | Nagma Pokhari | Tamor | [E] Moraine collapse | Villages destroyed up to 71 km downstream | ICIMOD (2011) |
| 3 Sep 1977 | Nare lake, below Ama Dablam | Imja Khola–Dudh Koshi | [E] Inflow from a higher lake overtopped the moraine dam | 2–3 lives lost; every bridge for 35 km destroyed | ICIMOD (2011) |

ICIMOD (2011) also lists six undated events found geomorphologically, two of them in the Barun Khola, and Tibetan outbursts in 1935, 1964 (twice), 1968–1970, 1982 and 1995. The [HMA GLOF database](https://doi.org/10.5194/essd-15-3941-2023) (Shrestha et al., 2023) is the version-controlled successor to these lists.

### What the record teaches

- [E] Outbursts from Tibet are a large share of Nepal's record, and both 2025 and 2026 disasters entered through the Bhote Koshi. Satellite monitoring must ignore the border.
- [E] Hydropower is hit again and again: Sun Koshi (1981), Namche (1985), the Trishuli plants (2025, 2026).
- [E] The three most recent major events came from small lakes missed by most assessments, a supraglacial lake in Tibet, and a lake-free cascade. Lists of large dangerous lakes are not enough on their own.
- [R] Project Bajra's event table must store the event type (GLOF, cascade, non-GLOF), the source lake when known, and a confidence level, so that "GLOF" is never applied loosely.

## 3. Existing monitoring and research systems

[E] Nepal's GLOF defence rests on the Department of Hydrology and Meteorology (DHM) river network and two partly lowered lakes, Tsho Rolpa (2000) and Imja Tsho (2016). [E] A Green Climate Fund project entered implementation in March 2026 to lower four more lakes, including Lower Barun. [E] Lake-specific warning systems have a poor maintenance record, and there is still no standing real-time data link with China.

| System | Operator | What it does | Status and gaps | Sources |
| --- | --- | --- | --- | --- |
| River gauges, flood forecasting and SMS alerts | DHM | Real-time river levels and rainfall-driven flood forecasts | [P] In the 2026 Rasuwa disaster, "the flood came from the mountain, not the sky, which is exactly why rainfall-based flood warning did not trigger" | [ICIMOD resource page, 2026](https://www.icimod.org/kyirong-rasuwa-flood-2026-nepal-china-border/) |
| Tsho Rolpa lowering and warning | DHM; Netherlands-funded in the late 1990s | Lowered 3 m in 2000; sirens installed downstream | [E] The original plan was up to 20 m. The first warning system stopped working around 2002; a post-2015 sensor system lost its data link by 2018. Current status unclear. | [Kathmandu Post, 2026](https://kathmandupost.com/climate-environment/2026/09/06/nepal-is-draining-four-glacial-lakes-scientists-say-it-is-not-enough); [Kathmandu Post, 2018](https://kathmandupost.com/miscellaneous/2018/07/31/lack-of-telecom-network-drops-tsho-rolpa-lake-level-updates) |
| Imja Tsho lowering and warning | DHM and Nepal Army, under the UNDP/GEF project CFGORRP (USD 7.2 million) | Lowered about 3.4 m in 2016 through an open channel with flow regulation; sirens in six downstream settlements and SMS alerts along about 50 km | [E] Scientists had advised 10–20 m. The Kathmandu Post (2026) reports that neither Imja nor Tsho Rolpa "is now entirely safe". | Kathmandu Post (2016, 2026); [EGU21-4163](https://meetingorganizer.copernicus.org/EGU21/EGU21-4163.html) |
| GLOF Sanjeevani project | DHM and UNDP; USD 36.16 million GCF grant within about USD 50 million | Lower Thulagi, Lower Barun, Lumding Tsho and Hongu-2; expand hazard monitoring and early warning | [E] Approved July 2025, implementation from March 2026. No construction in 2026; depth studies pending. Scientists say 3 m lowering "is not sufficient". | [GCF, 2026](https://www.greenclimate.fund/about/news-and-updates/strengthening-resilience-glacier-risks-nepal-and-beyond); Kathmandu Post (2026) |
| BIPAD portal | National Disaster Risk Reduction and Management Authority (NDRRMA) | National disaster information system with incident, loss, real-time and risk modules, plus an impact-based flood warning module built with DHM | [E] Covers disasters broadly; no lake-level monitoring | [UNDRR case study](https://www.undrr.org/resource/case-study/impact-based-early-warning-module-nepals-bipad-portal) |
| Lake inventories and dangerous-lake rankings | ICIMOD, with UNDP | Basin-wide lake mapping (2001, 2011, 2020); 47 potentially dangerous lakes ranked in 2020 | [E] The 2020 ranking used 2015 Landsat imagery. Researchers now call the assessments "out of date". | Bajracharya et al. (2020); Kathmandu Post (2026) |
| Event syntheses and databases | ICIMOD; University of Potsdam | Post-event reports (Melamchi 2021, Rasuwa 2026); HMA GLOF database; global GLOF database | [E] Strong for history; not designed for monitoring | Shrestha et al. (2023); Lützow et al. (2023) |
| Transboundary data sharing | Governments of Nepal and China | Lhasa meeting, August 2025: GLOF information for Sindhupalchok. Ministers agreed in late August 2026 to expand real-time hydrological data sharing. | [P] No signed, standing real-time arrangement for the lakes that feed the Bhote Koshi | [Climate Home News, 2025](https://climatechangenews.com/2025/08/27/nepal-and-china-agree-to-cooperate-on-glacial-lake-flooding-as-warming-hikes-threat/) |
| Emergency mapping | Copernicus EMS | Rapid post-disaster damage maps, e.g. activation EMSR927 for Rasuwa 2026 | [E] Response, not monitoring | [Copernicus EMS](https://mapping.emergency.copernicus.eu/news/flood-in-nepal-emsr927/) |

### Where Project Bajra fits

- [R] Not as a warning system. DHM holds that mandate, and warning hardware at lakes has decayed without long-term maintenance.
- [R] As an independent, reproducible, satellite-based record of lake condition and downstream exposure that refreshes when new imagery arrives. It complements the ageing inventories and the GLOF Sanjeevani assessments.
- [R] As a transboundary observer: imagery shows the Tibetan lakes that drain into Nepal whether or not data sharing works.

## 4. Research gaps Project Bajra can credibly address

[E] Mapping Nepal's lakes is no longer a gap. The Glacial Lake Observatory (GLO) now publishes annual Sentinel-1 and Sentinel-2 lake outlines for Nepal and its transboundary catchments, 2017–2024 ([Rawlins et al., 2026](https://doi.org/10.5194/essd-18-5143-2026)). [R] The defensible gaps are narrower: lake histories that state their own uncertainty, honest validation of susceptibility models, exposure that changes over time, and preparedness long after warning systems were installed.

| Gap | Evidence | What Project Bajra can contribute | Feasibility |
| --- | --- | --- | --- |
| 1. Lake histories that explain their own errors | GLO maps annual May–November composites with deep learning (F1 0.80–0.92), without manual editing. Hi-MAG covers 2008–2017 annually at 30 m ([Chen et al., 2021](https://doi.org/10.5194/essd-13-741-2021)). ICIMOD's 2020 ranking rests on 2015 imagery. | Per-scene lake areas for 1988–2026 at the pilot and benchmark lakes, each with a confidence score, cloud, shadow and ice flags, and an area uncertainty; errors broken down by confounder against expert-annotated references | High |
| 2. Susceptibility models validated honestly | Expert rankings use physical criteria (Bajracharya et al., 2020). [P] A 2026 preprint finds terrain-based scores near 0.9 fall to 0.76, 0.71 and 0.54 against matched unfailed sites, and deep models fail to beat a gradient-boosted baseline ([Kahn et al., 2026](https://arxiv.org/abs/2608.12422)). | A transparent comparison of expert-emulation and event-based models, with matched controls, leave-region-out validation and published negative results | Medium |
| 3. Exposure that changes over time | Emmer et al. (2022) "confirmed a lack of studies addressing vulnerabilities and exposure to GLOFs". ICIMOD's Tsho Rolpa exposure counts date from 2011; the 456 MW Upper Tamakoshi plant began operating in 2021. | Exposure change in one corridor, 2000–2025, from multi-date built-up layers, OpenStreetMap and field checks, tied to published flood scenarios | Medium to high |
| 4. Preparedness long after warning systems | Tsho Rolpa's first sirens stopped around 2002 and a post-2015 sensor system lost its link by 2018 (section 3). Sherry and Curtis (2017) studied how a Rolwaling Sherpa community interprets the hazard. | An ethics-approved survey of warning awareness and evacuation knowledge along the Tama Koshi corridor | Medium; needs ethics approval |
| 5. Transboundary lakes | 25 of the 47 ranked dangerous lakes are in Tibet (Bajracharya et al., 2020). The 2025 Rasuwa flood came from a supraglacial lake in Gyirong. | The same pipeline run on Tibetan lakes that drain into Nepal | High; satellite only |
| 6. Cascades and slope failures | The 2026 Rasuwa disaster began without a lake. Emmer et al. (2022): "predicting future GLOF process chains remains a major challenge". | Out of MVP scope; a later research track on slope deformation (InSAR) with specialists | Low for this team |

Sources: [Emmer et al., 2022](https://doi.org/10.5194/nhess-22-3041-2022); [Sherry and Curtis, 2017](https://researchportal.scu.edu.au/esploro/outputs/journalArticle/At-the-intersection-of-disaster-risk/991013127412302368).

### Claims Project Bajra should not make

- "The first AI system for Himalayan glacial lakes": GLO and others already map lakes with deep learning.
- "Predicts GLOFs": no validated method forecasts the timing of a specific lake's outburst.
- "Nepal's first lake inventory": ICIMOD inventories date back to 2001.

## 5. Pilot lake comparison: Imja Tsho, Tsho Rolpa, Lower Barun

[R] Tsho Rolpa should be the pilot, with Imja Tsho as the validation benchmark and Lower Barun as the third lake. Tsho Rolpa leads narrowly (4.25 of 5, against 4.15 for Imja and 3.40 for Lower Barun) on downstream exposure and field feasibility. Imja leads on validation data. If fieldwork proves impossible, Imja should become the pilot.

### 5.1 What the evidence says about each lake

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

Sources: Imja and Lower Barun areas, bathymetry and elevations from [Haritashya et al. (2018)](https://doi.org/10.3390/rs10050798). Imja modelling from [Somos-Valenzuela et al. (2015)](https://doi.org/10.5194/hess-19-1401-2015) and [Lala et al. (2018)](https://doi.org/10.5194/hess-22-3721-2018). Tsho Rolpa from [ICIMOD (2019)](https://icimod.org/reassessing-tsho-rolpa-glacial-lake/), [Kayastha and Maskey (2024)](https://doi.org/10.5194/piahs-387-59-2024), [Shrestha et al. (2012)](https://doi.org/10.13101/ijece.5.123) and [Nepali Times](https://nepalitimes.com/hydropower-on-thin-ice). Lower Barun modelling from [Sattar et al. (2021)](https://ui.adsabs.harvard.edu/abs/2021JHyd..59826208S) and the [combined-outburst study (2023)](https://preventionweb.net/quick/83774). Ranks from Bajracharya et al. (2020); people affected as cited there from ICIMOD (2011).

### 5.2 Weighted scoring

Scores run from 1 (weak) to 5 (strong). The weights are a [R] judgement that favours the brief's original-dataset requirement; edit them in the table to test your own.

| Criterion | Weight | Imja Tsho | Tsho Rolpa | Lower Barun | Basis |
| --- | --- | --- | --- | --- | --- |
| Historical GLOF research in the basin | 10% | 5 | 3 | 4 | Outburst record in section 2 |
| Satellite imagery availability | 10% | 4 | 4 | 4 | Same Landsat and Sentinel coverage; each has ice or shadow issues |
| Historical lake measurements | 15% | 5 | 4 | 3 | Imja: five bathymetries since 1992; Lower Barun: one |
| Available terrain data | 5% | 4 | 5 | 4 | Tsho Rolpa has a 2019 UAV DEM |
| Existing flood simulations | 15% | 5 | 4 | 4 | Imja has process-chain modelling |
| Scientific literature | 5% | 5 | 4 | 3 | Depth of peer-reviewed work |
| Downstream exposure | 15% | 3 | 5 | 4 | People affected and national assets |
| Dataset availability | 10% | 4 | 4 | 3 | All in GLO and ICIMOD inventories |
| Suitability for undergraduate research | 15% | 3 | 5 | 2 | Access, cost and safety for fieldwork |
| **Weighted total** | 100% | **4.15** | **4.25** | **3.40** |  |

Sensitivity: move 10 points of weight from exposure and undergraduate suitability to lake measurements and simulations, and Imja leads 4.35 to 4.15. The choice therefore turns on whether original field data is truly required. The brief says it is.

### 5.3 Recommendation

- [R] **Pilot: Tsho Rolpa.** It has the largest documented exposure, including a 456 MW national asset. Its downstream corridor allows affordable community and infrastructure fieldwork. Project Bajra can deliver the satellite parts of ICIMOD's 2019 monitoring recommendations, and modern reproducible work on this lake is thinner than on Imja.
- [R] **Benchmark: Imja Tsho.** Run the same detection and change pipeline here to test it against the densest independent record in Nepal.
- [R] **Third lake: Lower Barun.** Its planned lowering under GLOF Sanjeevani creates a before-and-after natural experiment for phase 2.
- [R] Pilot risks and mitigations: winter terrain shadow in the narrow Rolwaling valley (use post-monsoon scenes and DEM-derived shadow masks); no recent bathymetry in hand (request the 2019 survey data first).

## 6. Available satellite datasets

[R] Sentinel-2 (from 2015) and Landsat (from 1984) are enough to build the lake record; Sentinel-1 radar fills monsoon gaps later. [E] Every core dataset here is free, but Google Earth Engine (GEE) caps noncommercial compute, and commercial use needs a paid licence.

| Dataset | Years | Resolution and revisit | Use in Project Bajra | Main limitations | Access |
| --- | --- | --- | --- | --- | --- |
| Sentinel-2 MSI, Level-2A | 2015 onward (2A, 2B, 2C) | 10 m visible and NIR, 20 m SWIR; about 5 days | Primary lake mapping (NDWI, MNDWI, classifier); dated true-colour overlays | Monsoon cloud, winter lake ice, terrain shadow; a 2022 processing-baseline offset | GEE `COPERNICUS/S2_SR_HARMONIZED` with Cloud Score+ (`GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED`); Copernicus Data Space Ecosystem |
| Landsat 5, 7, 8, 9 (Collection 2, Level-2) | 1984 onward | 30 m; 16 days per satellite | Lake history from the late 1980s | Mixed pixels on small lakes; Landsat 7 scan-line gaps after May 2003; few clear scenes before 2000 | GEE `LANDSAT/LT05/C02/T1_L2`, `LE07`, `LC08`, `LC09`; USGS EarthExplorer |
| Landsat MSS | 1972–1992 | About 60 m | Earliest baselines for large lakes | Too coarse for small lakes | USGS EarthExplorer |
| Sentinel-1 SAR (C-band) | 2014 onward (1B lost in 2021; 1C launched December 2024; 1D November 2025) | 10 m pixels; 6–12 days | Cloud-free water mapping in the monsoon; lake-ice state | Layover and radar shadow in steep terrain; wind roughening; needs slope correction ([Vollrath et al., 2020](https://doi.org/10.3390/rs12111867)) | GEE `COPERNICUS/S1_GRD`; Alaska Satellite Facility (ASF) |
| NISAR (L-band SAR) | Launched July 2025; provisional science products from 20 July 2026 | L-band | Phase 2: deformation of moraines and slopes | New products, still being validated | [ASF](https://asf.alaska.edu/notices/nisar-l-band-data-now-publicly-available/) |
| Corona and Hexagon (declassified film) | 1960–1986 | About 2–9 m panchromatic | Pre-Landsat baselines; Imja's 1956–1964 ponds were mapped this way | Manual orthorectification; no spectral bands | USGS EarthExplorer |
| PlanetScope | 2016 onward | About 3 m; near-daily | Spot validation of small lakes and shorelines | Commercial licence | Planet research programmes (eligibility to confirm) |
| ICESat-2 inland water heights (ATL13) | 2018 onward | Along-track laser points | Independent lake-surface height checks | Sparse tracks may miss a given lake | NSIDC |
| ERA5-Land reanalysis | 1950 onward | About 9 km; hourly | Temperature, precipitation and snow baselines (Module D) | Too coarse for steep terrain; biased at high elevation | GEE `ECMWF/ERA5_LAND/HOURLY`; Copernicus Climate Data Store |
| GPM IMERG precipitation | 2000 onward | About 10 km; 30 minutes | Rainfall anomalies | Underestimates orographic rain | GEE `NASA/GPM_L3/IMERG_V07` |
| MODIS snow cover (MOD10A1) | 2000 onward | 500 m; daily | Snow-cover anomalies | Cloud gaps; coarse | GEE `MODIS/061/MOD10A1` |
| DHM station records | Varies by station | Point gauges | Ground truth for rainfall, temperature and discharge | Sparse above 4,000 m; access by request | Department of Hydrology and Meteorology |

### Practical rules

- [E] Copernicus Sentinel data are free and open, including for commercial use; Landsat is in the US public domain.
- [E] GEE noncommercial projects have monthly compute quotas since 27 April 2026: Community tier 150 EECU-hours, Contributor tier 1,000 (billing account required, not charged), Partner tier by application ([GEE tiers](https://developers.google.com/earth-engine/guides/noncommercial_tiers)).
- [R] Keep GEE as an extraction layer only. Write detection and change algorithms in NumPy and xarray so they also run on Sentinel-2 cloud-optimised GeoTIFFs from open STAC catalogues. This keeps a commercial path open without rewriting science code.
- [R] Take each year's reference observation between mid-September and mid-November: after the monsoon clouds and, at most lakes, before winter freeze-up. Keep every other clear scene as a flagged observation.
- [R] Flag rather than discard: an ice-covered or shadowed observation is still evidence, and it trains the confidence model.

## 7. Available elevation datasets

[R] Use the Copernicus DEM GLO-30 as the default scientific terrain model, the HMA 8 m DEMs or UAV surveys where lake-scale detail matters, and Mapbox terrain for display only. [E] Every global DEM here is a snapshot of a changing surface: glaciers have thinned and lakes have grown since acquisition.

| Dataset | Acquisition | Resolution | Strengths | Limits for Project Bajra | Licence and access |
| --- | --- | --- | --- | --- | --- |
| Copernicus DEM GLO-30 | TanDEM-X radar, 2011–2015; gaps filled from older DEMs | 30 m | Ranked best of the 1-arc-second global DEMs ([Guth and Geoffroy, 2021](https://doi.org/10.1111/tgis.12825)); absolute vertical accuracy under 6 m (90%) | A surface model (includes vegetation and buildings); water surfaces edited flat; ice surfaces as of 2011–2015 | Free worldwide licence with attribution; GEE `COPERNICUS/DEM/GLO30`; [Copernicus Data Space](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) |
| NASADEM (reprocessed SRTM) | February 2000 | 30 m | A consistent year-2000 surface for change studies | Voids and artefacts on steep slopes; C-band penetration into snow and ice | Public domain; GEE `NASA/NASADEM_HGT/001` |
| ALOS World 3D (AW3D30) | Optical stereo, 2006–2011 | 30 m | Independent check on the other DEMs | Cloud and snow artefacts in high terrain | Free with JAXA terms; GEE |
| HMA 8 m DEMs (along-track stereo) | WorldView, GeoEye and QuickBird pairs, January 2002 to November 2016 | 8 m | Resolves moraine dams, outlet channels and lake-side slopes; multiple dates allow elevation-change maps | Patchy coverage and dates; needs co-registration | Free with NASA Earthdata login ([Shean, 2017](https://nsidc.org/data/hma_dem8m_at)) |
| FABDEM | Copernicus DEM with forests and buildings removed | 30 m | Better bare-earth terrain for downstream valleys | Licence listed as non-commercial in mirrors; confirm before any commercial use | Fathom / University of Bristol |
| Tsho Rolpa UAV DEM and bathymetry | May 2019 | Sub-metre to metre (to confirm) | Lake bed plus dam surface for breach and volume work | One date; licence to confirm | UK NERC data service |
| ICESat-2 (ATL06, ATL08) | 2018 onward | Along-track points | Validates DEM heights and detects surface change | Sparse tracks | NSIDC |
| Mapbox Terrain-DEM | Mixed sources, undocumented per tile | Tiled, zoom-dependent | Smooth 3D visualisation | Not citable or versioned for science | Mapbox access token |

### The rule separating visual and scientific terrain

- [R] No calculation in Project Bajra may read Mapbox terrain. Slopes, flow paths, HAND (height above nearest drainage), flood depths and volumes come only from versioned DEM files in the pipeline, recorded by name, version and checksum.
- [R] The UI labels the basemap "visual terrain" and names the scientific DEM behind every derived layer.
- [R] Where a DEM pre-dates a lake's growth (Copernicus DEM, 2011–2015), mask the current lake outline and flag derived values near the lake as "surface may have changed".
- [E] Lake volume cannot be measured from optical imagery or a DEM; it needs bathymetry or empirical area–volume scaling with large uncertainty ([Cook and Quincey, 2015](https://doi.org/10.5194/esurf-3-559-2015)). Project Bajra will report volume only from published surveys.

## 8. Historical GLOF, lake inventory and hazard assessment datasets

[E] Event databases, lake inventories and expert hazard rankings are all open and citable. [E] None of them is a set of ready-made training labels: events are rare and unevenly reported, and expert ranks are judgements, not outcomes.

### 8.1 Outburst event databases

| Dataset | Coverage | Content | Access |
| --- | --- | --- | --- |
| HMA GLOF database ([Shrestha et al., 2023](https://doi.org/10.5194/essd-15-3941-2023)) | High Mountain Asia, 1833–2022 | 697 GLOFs from 115 sources; version-controlled; 23% are repeats from three ice-dammed lakes | Zenodo, DOI 10.5281/zenodo.7271187; GitHub |
| Global GLOF database ([Lützow et al., 2023](https://doi.org/10.5194/essd-15-2983-2023)) | Global, 850–2022 CE | 3,151 reported GLOFs from 27 countries; pre- and post-outburst lake areas for 391 cases | Zenodo, DOI 10.5281/zenodo.7330344; updated online |
| Landsat-derived Himalayan GLOF inventory ([Veh et al., 2019](https://doi.org/10.1038/s41558-019-0437-5)) | Himalaya, late 1980s onward | Outbursts detected automatically in Landsat time series | With the paper |
| ICIMOD event tables | Nepal and Tibetan sources affecting Nepal | 24 events by 2011; nine damaging events since 1980 tabulated in 2020 | ICIMOD (2011); Bajracharya et al. (2020) |

[E] Trend claims depend on the inventory. Veh et al. (2019) find no trend in Himalayan outburst frequency since the late 1980s, while Zhang et al. (2023) report rising frequency since 1980 across the Third Pole ([Nature Communications](https://doi.org/10.1038/s41467-023-44123-z)). Project Bajra should cite both and not pick a side without its own analysis.

### 8.2 Lake and glacier inventories

| Dataset | Coverage | Method | Use |
| --- | --- | --- | --- |
| Glacial Lake Observatory (Rawlins et al., 2026) | Nepal and transboundary catchments, annual 2017–2024; lakes from 0.001 km² | Deep learning on Sentinel-1 and Sentinel-2; 22,294 Sentinel-2 outlines; CC BY 4.0 | Regional lake list and an external benchmark for Module A |
| ICIMOD/UNDP inventory (Bajracharya et al., 2020) | Koshi, Gandaki and Karnali basins, 2015 | Landsat mapping of 3,624 lakes from 0.003 km²; 47 dangerous lakes ranked | Lake IDs and expert ranks |
| ICIMOD inventories (2001, 2011) | Nepal | 2,323 lakes (2001) and 1,466 lakes (2011), differing by method | Historical baselines |
| HMA inventory ([Wang et al., 2020](https://doi.org/10.5194/essd-12-2169-2020)) | High Mountain Asia, 1990 and 2018 | Manual Landsat interpretation | Long-baseline change check |
| Hi-MAG ([Chen et al., 2021](https://doi.org/10.5194/essd-13-741-2021)) | High Mountain Asia, annual 2008–2017 | Automated Landsat mapping, 30 m | Annual benchmark |
| Randolph Glacier Inventory 7.0 | Global | Glacier outlines (about 2000) | Glacier proximity and lake–glacier contact |

### 8.3 Hazard and risk assessments (candidate expert labels)

| Assessment | Lakes | Output | Caveat |
| --- | --- | --- | --- |
| Bajracharya et al. (2020) | 47 potentially dangerous lakes in three basins | Rank I (31), II (12), III (4), from physical criteria | Built on 2015 imagery; Rank I includes lakes already lowered |
| [Rounce et al. (2017)](https://doi.org/10.3390/rs9070654) | 131 Nepal lakes over 0.1 km² | 11 very high and 31 high risk, from Landsat 2000 and 2015 | Combines hazard with downstream impact, so it is a risk label |
| [Rounce et al. (2016)](https://doi.org/10.5194/hess-20-3455-2016) | Nepal | A remote hazard and risk framework | Method reference |
| [Zheng et al. (2021)](https://doi.org/10.1038/s41558-021-01028-3) | Third Pole | Present and future GLOF risk | Regional scale |

### 8.4 Exposure datasets

| Dataset | What it gives | Licence |
| --- | --- | --- |
| OpenStreetMap | Roads, bridges, buildings, settlements | ODbL (share-alike for derived databases) |
| GHSL built-up surface (R2023A) | 100 m built-up area in five-year epochs, 1975–2030 | CC BY 4.0; GEE `JRC/GHSL/P2023A/GHS_BUILT_S` |
| WorldPop or GHSL population grids | Gridded population estimates | CC BY 4.0 |
| Building-footprint layers (Microsoft, Google) | Machine-detected footprints | Check Nepal coverage and licence |
| HydroSHEDS / HydroRIVERS | River network | Check licence terms |
| Department of Electricity Development licences | Hydropower projects by stage | Public lists; coordinates may need digitising |

[R] Store every label with its source, date and type (event, expert rank or risk class) and never merge types into one target column.

## 9. Feasibility of the ML modules

[R] Modules A and B are feasible now and should come first. Module E is feasible for exposure counts on published scenarios. Module C is a research experiment that may end in a negative result, and Module D should only describe unusual conditions, never triggers.

| Module | Feasibility | Ground truth | First method | Headline metric | Main risk |
| --- | --- | --- | --- | --- | --- |
| A. Lake detection | High | Expert-annotated outlines; GLO outlines as an external check | NDWI/MNDWI threshold baseline, then a Random Forest pixel classifier | IoU and area error on held-out lakes, broken down by condition | Shadow, lake ice, turbid water and mixed pixels misread as water or land |
| B. Change detection | High | Published areas; known lowering and outburst dates | Robust trend (Theil–Sen with Mann–Kendall) plus change-point detection | Agreement with published areas; recall of known breaks | Seasonal ice and imagery gaps creating false "changes" |
| C. Susceptibility | Medium to low | Expert ranks or rare outburst events, each with caveats | Logistic regression baseline, then Random Forest and XGBoost with SHAP | PR-AUC and precision at k under spatial cross-validation | Few positives, circular labels, spatial leakage |
| D. Environmental anomalies | Medium (descriptive only) | None for triggers | Climatology-based standardised anomalies; Isolation Forest as exploration | Case-study plausibility only | Being read as a trigger forecast |
| E. Downstream exposure | High for overlays; low for own hydraulics | Published model outputs; field-checked assets | Asset overlays on published scenario extents | Positional and attribute accuracy of assets | Treating a screening envelope as a flood forecast |

### Module A: glacial lake detection

- [E] NDWI ([McFeeters, 1996](https://doi.org/10.1080/01431169608948714)) and MNDWI ([Xu, 2006](https://doi.org/10.1080/01431160600589179)) separate open water from land well in clear conditions, and NDWI has long been used for glacial lakes (Huggel et al., 2002). Their failure modes in the Himalaya are known: terrain shadow, ice and snow on lakes, and sediment-laden water.
- [R] Baselines: a fixed index threshold, and a per-scene Otsu threshold inside a buffer around each known lake.
- [R] Model: a Random Forest ([Breiman, 2001](https://doi.org/10.1023/A:1010933404324)) on Sentinel-2 or Landsat bands, NDWI, MNDWI and NDSI, slope from the scientific DEM, and modelled hillshade at the scene's sun position. The hillshade feature is what stops dark shadow being read as water.
- [R] Outputs per observation: polygon, area with uncertainty (a half-pixel buffer along the outline plus classifier disagreement), a confidence score from class probabilities and the clear-sky fraction of the lake buffer, and flags for cloud, shadow, ice and partial coverage.
- [R] Validation: leave-one-lake-out across at least 30 annotated lakes, with errors reported separately for clear, shadowed, partly frozen and turbid cases. Compare against the Glacial Lake Observatory, which reports F1 of 0.80–0.92 for its deep-learning outlines.
- [R] Go/no-go: on clear post-monsoon scenes, median IoU of at least 0.85 and median area error within 5% for lakes over 0.1 km². Consider a U-Net only if the Random Forest misses that bar on ice or shadow cases and at least several hundred annotated chips exist.

### Module B: change detection

- [R] Build the per-scene area series for 1988–2026, then compute absolute and percentage change between epochs with propagated uncertainty.
- [R] Fit trends with the Theil–Sen slope ([Sen, 1968](https://doi.org/10.1080/01621459.1968.10480934)) and Mann–Kendall test, and detect breaks with a change-point method.
- [R] Use known events as positive controls: the 2000 Tsho Rolpa and 2016 Imja lowerings, and the drained lakes of 2017 (Langmale) and 2024 (Ngole). A sudden area loss at any monitored lake triggers manual review, never an automatic alert.
- [E] Published series exist for validation: Imja 1956–2017 and Lower Barun 1975–2017 ([Haritashya et al., 2018](https://doi.org/10.3390/rs10050798)); Tsho Rolpa 1959–2021 (Kayastha and Maskey, 2024).

### Module C: susceptibility

- [E] Positives are scarce. Bajracharya et al. (2020) ranked 47 of 3,624 lakes as potentially dangerous, about 1.3%. Event labels are rarer still, and a lake that has not burst is not proven stable.
- [R] Run two label designs and never mix them: (1) expert emulation, learning ICIMOD's ranks from remote-sensing features; (2) event-based case–control, comparing lakes before their outburst with matched lakes that did not burst, using pre-event Landsat features.
- [R] Features: lake area and growth rate, contact with the parent glacier, steep slopes that could shed ice or rock into the lake, dam geometry proxies from the DEM, upstream lakes, elevation and lake type.
- [R] Models in order: prevalence baseline, a rule baseline reproducing ICIMOD's criteria, L2 logistic regression, a shallow decision tree, Random Forest, and XGBoost ([Chen and Guestrin, 2016](https://doi.org/10.1145/2939672.2939785)).
- [E] Spatial cross-validation is required: random splits inflate skill when nearby samples are similar ([Roberts et al., 2017](https://doi.org/10.1111/ecog.02881); [Ploton et al., 2020](https://doi.org/10.1038/s41467-020-18321-y)). [P] One 2026 preprint shows terrain-based GLOF scores near 0.9 falling to 0.54–0.76 against matched controls (Kahn et al., 2026).
- [E] On rare classes, precision–recall curves are more informative than ROC curves ([Saito and Rehmsmeier, 2015](https://doi.org/10.1371/journal.pone.0118432)). [R] Report PR-AUC, precision and recall at the top k lakes, F1 at a stated threshold, Brier score and calibration, with bootstrap intervals.
- [R] Handle imbalance with class weights and grouped stratified folds, not synthetic oversampling, which leaks spatial information.
- [E] SHAP explains a model's output, not physical causation ([Lundberg and Lee, 2017](https://arxiv.org/abs/1705.07874)). [R] Pair it with the model's area of applicability ([Meyer and Pebesma, 2021](https://doi.org/10.1111/2041-210X.13650)) so lakes unlike the training data are flagged.
- [R] Go/no-go: the model reaches the Risk Intelligence page only if it beats both logistic regression and the rule baseline on PR-AUC under spatial cross-validation, with non-overlapping bootstrap intervals. Otherwise the result is published as a negative finding in the Research Lab.

### Module D: environmental anomalies

- [R] Compute standardised anomalies and percentiles against a 1991–2020 baseline for temperature, precipitation and snow cover (ERA5-Land, GPM IMERG, MODIS), plus lake-area and lake-ice anomalies from Modules A and B.
- [R] Use Isolation Forest ([Liu et al., 2008](https://doi.org/10.1109/ICDM.2008.17)) only to explore multivariate oddities, and review every flag by hand.
- [E] There is no ground truth for trigger conditions, and outbursts are so rare that any alert rule would have very low precision. [P] A 2026 preprint reports some timing signal in antecedent weather (ROC 0.73–0.83), which is far from an operational forecast.
- [R] Allowed wording: "temperature over the past 10 days was in the 98th percentile for this lake since 1991". Disallowed wording: "elevated GLOF risk this week".

### Module E: downstream exposure

- [R] Phase 1: digitise or request the published scenario extents for the three lakes (Kayastha and Maskey, 2024; Sattar et al., 2021; Somos-Valenzuela et al., 2015) and overlay field-checked assets. Every layer names its source model and scenario.
- [R] Exposure change: count buildings and built-up area inside each published footprint for 2000, 2010, 2020 and 2025 using GHSL epochs and OpenStreetMap.
- [R] Experimental screening: a HAND-based envelope ([Nobre et al., 2011](https://doi.org/10.1016/j.jhydrol.2011.03.051)) marks land within set heights above the channel, labelled "screening, not a flood model". Empirical peak-discharge formulas show only order-of-magnitude ranges ([Walder and O'Connor, 1997](https://doi.org/10.1029/97WR01616)); one Tsho Rolpa study spans 7,759 to 90,296 m³/s.
- [R] Own hydraulic modelling (HEC-RAS 2D or r.avaflow, [Mergili et al., 2017](https://doi.org/10.5194/gmd-10-553-2017)) waits for phase 2 and a supervising hydrologist.

## 10. Original dataset collection methodology

[R] Project Bajra's original dataset should have five parts, in this priority order: expert-annotated lake outlines, structured expert judgements, a downstream infrastructure inventory, a community preparedness survey, and key-informant interviews. Only the first three feed physical analysis; survey and interview data describe people's knowledge and never count as evidence about a lake.

### 10.1 Components

| Component | Data class | Sampling | Instrument | Feeds |
| --- | --- | --- | --- | --- |
| Expert-annotated lake outlines | Remote-sensing derived, expert-reviewed | About 600 lake-dates across 30+ lakes, stratified by sensor, season and condition (clear, shadow, ice, turbid, cloud edge) | QGIS with a versioned annotation guideline; two annotators plus a glaciologist adjudicator | Module A training and test sets |
| Structured expert judgements | Expert assessment | 8–15 glaciologists and hydrologists (DHM, ICIMOD, universities) | IDEA protocol: investigate, discuss, estimate, aggregate ([Hemming et al., 2018](https://doi.org/10.1111/2041-210X.12857)) | Feature priorities and an independent comparison for Module C |
| Downstream infrastructure inventory | Measured physical observation | Every bridge, hydropower component, school, health post and riverside building within the published flood footprint of the pilot corridor | Mobile form with GNSS, photos and laser-rangefinder heights above the channel | Module E; corrections to OpenStreetMap |
| Community preparedness survey | Community-reported | Households stratified by settlement and height above the river | Offline form (KoboToolbox or ODK Collect) in Nepali, with local-language support | Research question 4; the Exposure page in aggregate only |
| Key-informant interviews | Community-reported and expert | Ward officials, teachers, health workers, hydropower safety staff, DHM gauge readers | Semi-structured guide; anonymised transcripts | Context for the survey and for design |

### 10.2 Survey sample size

[A] ICIMOD (2019) puts about 6,000 households at risk below Tsho Rolpa. For a proportion at ±5% and 95% confidence, simple random sampling needs about 361 households after finite-population correction; a cluster design effect of 1.5 raises this to about 540. [R] Start with 360 and report the achieved margin honestly.

```latex
n_0 = \frac{1.96^2 \cdot 0.5 \cdot 0.5}{0.05^2} \approx 384, \qquad n = \frac{n_0}{1 + (n_0 - 1)/N} \approx 361 \quad (N = 6000)
```

### 10.3 What the survey asks, and what it never asks

- [R] Asks: awareness of GLOF hazard; knowledge of warning signals and their sources; trust in each source; known evacuation routes and safe places; past experience of floods, evacuations and false alarms; phone and radio access; preferred warning channels.
- [R] Never asks: names, exact household coordinates, ethnicity or caste unless a research question requires it, or opinions about whether the lake is about to burst used as evidence.

### 10.4 Ethics, consent and privacy

- [R] Obtain institutional ethics approval before any fieldwork; no participant contact before approval.
- [E] Nepal's Individual Privacy Act, 2075 (2018) generally requires consent to collect personal information and has a research exception for information given voluntarily with consent ([ADB legal portal](https://lpr.adb.org/resource/privacy-act-2075-2018-nepal)). [A] Confirm current requirements with the ethics committee.
- [R] Informed consent read aloud in Nepali or the local language, with a written copy offered; oral consent recorded without a signature; adults only; withdrawal at any time.
- [R] Store responses under random IDs. Keep any contact list in a separate encrypted file, deleted when the study ends. Publish only settlement- or ward-level aggregates, and suppress any cell with fewer than five respondents.
- [E] Follow the FAIR principles ([Wilkinson et al., 2016](https://doi.org/10.1038/sdata.2016.18)) for physical data and the CARE principles ([Carroll et al., 2020](https://doi.org/10.5334/dsj-2020-043)) for community data: collective benefit, authority to control, responsibility and ethics.
- [R] Return results to each community in Nepali, and share the infrastructure inventory with the rural municipality and DHM.

### 10.5 Permits and safety

- [A] Rolwaling lies in the Gaurishankar Conservation Area, Imja in Sagarmatha National Park and Lower Barun in Makalu-Barun National Park; research there needs protected-area permission. Drone flights need approvals that sources describe inconsistently across CAAN, the Ministry of Home Affairs and park authorities. Check with each agency.
- [R] No team member visits a lake shore without acclimatisation, a trained guide and a satellite communicator. Downstream fieldwork needs none of these and comes first.

### 10.6 Quality control

- [R] Annotation: two independent annotators per lake-date; inter-annotator IoU reported; disagreements above a set threshold go to the adjudicator; the guideline is versioned and every outline records its guideline version.
- [R] Survey: enumerator training, a pilot of 15–20 households outside the sample, back-translation of the questionnaire, built-in range and skip checks, daily data review, and re-interviews of 10% of households.
- [R] Infrastructure: GNSS accuracy recorded per point, photos for every asset, and a 10% re-measurement by a second team member.

## 11. Research questions and hypotheses

[R] Five questions, each answerable with data the team can obtain, each with a hypothesis that can fail. RQ1 is the most defensible and should anchor the thesis; RQ3 is the most ambitious and may end in a useful negative result.

| # | Research question | Hypothesis (falsifiable) | Test | Data |
| --- | --- | --- | --- | --- |
| RQ1 | How accurately can an open, automated Sentinel-2 and Landsat pipeline reconstruct per-scene area histories (1988–2026) of Tsho Rolpa, Imja Tsho and Lower Barun, and which Himalayan confounders drive its errors? | H1a: A Random Forest with DEM-modelled illumination beats per-scene Otsu thresholding on IoU for held-out lakes, with the largest gain on shadowed scenes. H1b: Area error is larger for partly frozen and shadowed observations than for clear ones. | Paired Wilcoxon test with bootstrap effect sizes; mixed-effects model with lake as a random effect | Expert-annotated outlines; published areas; GLO outlines |
| RQ2 | Can sudden lake-area losses from known outbursts be detected automatically without frequent false flags? | H2: The pipeline flags each known drainage (Langmale 2017, Ngole 2024, Purepu 2023 and 2025) in the first clear post-event scene, with fewer than one false flag per 10 lake-years on lakes with no reported event. | Event recall and false-flag rate | Module A and B outputs; event databases |
| RQ3 | Can remotely sensed lake and catchment attributes reproduce ICIMOD's 2020 dangerous-lake ranking, and separate lakes that burst from matched lakes that did not, under spatially independent validation? | H3a: Gradient boosting exceeds logistic regression on PR-AUC for expert emulation under leave-basin-out validation. H3b: Event discrimination scores lower PR-AUC than expert emulation, meaning models reproduce expert judgement more easily than they anticipate outbursts. | Bootstrap intervals on PR-AUC differences; permutation tests | ICIMOD 2020 ranks; HMA GLOF database; Landsat features |
| RQ4 | How did buildings and roads inside the published Tsho Rolpa outburst footprints change between 2000 and 2025? | H4: Built-up surface inside the footprints grew faster than in the rest of Dolakha district over 2000–2020. | Growth ratios with bootstrap over settlements | GHSL epochs; OpenStreetMap; field inventory; published scenarios |
| RQ5 | In the Tama Koshi corridor, how does knowledge of GLOF warning signals and evacuation routes vary with height above the river and with past evacuation experience? | H5: Households lower above the river, and those with past evacuation experience, more often identify the official warning signal correctly. | Logistic regression with settlement random effects | Community survey |

### Why RQ1 is the most defensible

- [R] Its ground truth is created by the team under a documented protocol, so it does not depend on scarce outburst events.
- [R] Each hypothesis can fail in a measurable way, and a failure still teaches something publishable about Himalayan confounders.
- [R] It builds on GLO and Hi-MAG rather than duplicating them: per-scene histories with stated uncertainty, error analysis by condition, and a back-extension to 1988.

## 12. System architecture

[R] Build Project Bajra as a modular monolith: one Python science library, one FastAPI service, one Next.js app and one PostGIS database, run together with Docker Compose.

```mermaid
flowchart TB
  subgraph SRC["External sources"]
    S1["Satellite archives<br/>Sentinel-2, Landsat, Sentinel-1<br/>via GEE or STAC"]
    S2["Elevation<br/>Copernicus DEM 30 m, HMA 8 m DEMs,<br/>2019 UAV survey"]
    S3["Reference data<br/>GLO, ICIMOD ranks, GLOF databases,<br/>OSM, GHSL"]
    S4["Field data<br/>lake annotations, asset inventory,<br/>survey via KoboToolbox"]
  end
  subgraph PIPE["Offline pipelines: Python 3.12, uv, command line"]
    A["A · Detect<br/>water classifier, outline,<br/>area, confidence"]
    B["B · Change<br/>area series, trends,<br/>break points"]
    C["C · Score<br/>research only,<br/>spatial CV, SHAP"]
    D["D · Anomaly<br/>unusual vs 1991–2020,<br/>baseline only"]
    E["E · Exposure<br/>assets inside<br/>published scenarios"]
  end
  subgraph STORE["Storage"]
    DB[("PostgreSQL + PostGIS<br/>lakes, observations, events,<br/>assessments, scores, assets,<br/>provenance on every row")]
    FS[("File store<br/>cloud-optimised GeoTIFFs, Parquet,<br/>model files, versioned by checksum")]
    RS[("Restricted store<br/>survey microdata, encrypted,<br/>never served by the API")]
  end
  API["FastAPI service: the only read path for the web app<br/>REST JSON with Pydantic schemas · vector tiles from PostGIS (ST_AsMVT)<br/>raster tiles from COGs (TiTiler router) · stored-model outputs · no writes to science tables"]
  WEB["Next.js web app (TypeScript)<br/>Overview · 3D Explorer · Lake Intelligence<br/>Risk · Exposure · Research Lab"]
  MB["Mapbox (external)<br/>satellite and terrain tiles,<br/>public token, display only"]

  SRC --> PIPE
  PIPE -- "results with provenance" --> DB
  PIPE --> FS
  S4 -. "survey microdata" .-> RS
  DB --> API
  FS --> API
  API -- "JSON and tiles" --> WEB
  MB -. "display tiles" .-> WEB
```

*Figure: Project Bajra architecture. Pipelines write to PostGIS; the web app reads only through the API; Mapbox supplies display tiles only. In viewers without Mermaid support, the block above reads as a plain list of components and links.*

Pipelines run offline and write results with provenance. The browser never touches the database or the science code, and Mapbox supplies display tiles only.

### Key decisions

| Decision | Choice | Reason |
| --- | --- | --- |
| Service shape | Modular monolith with strict package boundaries | A small team; one deployable; modules can split later if load demands it |
| Where science code lives | A `glofcore` Python package imported by pipelines, API and notebooks | One tested implementation; notebooks never hold logic the product depends on |
| Imagery extraction | GEE behind a `SceneSource` interface, with a STAC implementation later | Keeps the commercial path open (section 6) |
| Raster tiles | Cloud-optimised GeoTIFFs served by a TiTiler router mounted in FastAPI | Standard tooling that stays inside the monolith |
| Vector data | GeoJSON for small per-lake layers; PostGIS `ST_AsMVT` vector tiles for large layers | Fast maps without a separate tile server |
| ML inference | Batch: pipelines score and store results; the API serves stored outputs | Reproducible, cheap, and every score carries its model version |
| Orchestration | Typer command-line tasks plus a Makefile; scheduled runs later via cron or GitHub Actions | No Airflow-class system for a handful of jobs |
| Data versioning | Git for code; DVC for large files; a dataset-version table in PostGIS | Every figure traces to exact inputs |
| API contract | Pydantic v2 schemas, OpenAPI, generated TypeScript types | The frontend cannot drift from the backend |
| Testing | pytest with small golden rasters; API contract tests; Playwright for core map flows; GitHub Actions CI | Science regressions caught before release |
| Windows development | Docker Desktop with WSL2 for PostGIS and GDAL tools; rasterio and pyogrio wheels bundle GDAL for Python | Avoids fragile native GDAL installs on Windows |

### Data flow for one lake observation

1. Extract the scene stack for the lake's area of interest (GEE or STAC).
2. Classify water, ice, shadow and cloud (Module A); compute outline, area, uncertainty and confidence.
3. Apply QA rules; low-confidence observations go to a human review queue.
4. Write the observation row and its raster to storage with full provenance.
5. Update the lake's series and change statistics (Module B).
6. The API serves only observations whose status is published.

## 13. Database design

[R] One PostgreSQL database with PostGIS, split into seven schemas. Every row that carries a claim also carries a non-null data class and a source, so the API can never serve an observation, a simulation and a prediction as if they were the same thing. Survey microdata lives in a separate restricted database the API cannot reach.

| Schema | Table | Key columns | Purpose |
| --- | --- | --- | --- |
| meta | `source` | id, title, authors, year, doi, url, licence, accessed_on | Every citation and dataset origin |
| meta | `dataset_version` | id, name, version, checksum, source_id, created_at | Exact inputs behind every result |
| core | `lake` | id, icimod_id (e.g. GL086476E27861N), glo_id, name, alt_names, basin_id, centroid, elevation_m, lake_type, is_transboundary | One row per lake, linked to external IDs |
| core | `glacier`, `basin` | rgi_id or basin id, geom, attributes, source_id | Context layers |
| obs | `scene` | id, sensor, scene_ref, acquired_at, sun_elevation, sun_azimuth, cloud_fraction_aoi | One row per satellite acquisition used |
| obs | `lake_observation` | lake_id, scene_id, observed_on, geom, area_m2, area_uncertainty_m2, method, model_version_id, confidence, clear/shadow/ice fractions, qa_status, data_class, provenance | Module A output; the backbone of the product |
| obs | `env_anomaly` | lake_id, variable, window_start, window_end, value, baseline_percentile, method | Module D output; raw climate series stay in Parquet files |
| ref | `glof_event` | lake_id (nullable), event_date, date_precision, event_type, trigger_reported, volume_m3, peak_discharge_m3s, impacts, source_id, confidence | Historical events, with GLOF, cascade and non-GLOF kept distinct |
| ref | `hazard_assessment` | lake_id, scheme (e.g. ICIMOD 2020 rank), category, assessed_year, source_id | Expert assessments, never mixed with model scores |
| field | `annotation` | lake_id, scene_id, annotator_code, guideline_version, geom, condition_flags, adjudicated | The expert-annotated ground truth |
| field | `asset_observation` | asset_id, observed_on, photos, height_above_channel_m, gnss_accuracy_m, observer_code | Field-verified infrastructure facts |
| ml | `model_version` | module, algorithm, label_design, training_dataset_version_id, features, hyperparameters, spatial-CV metrics, git_commit, status | Model registry |
| ml | `susceptibility_score` | lake_id, model_version_id, as_of, score, score_low, score_high, percentile, in_area_of_applicability | Module C output, data class "predicted" |
| ml | `shap_value` | score_id, feature, shap, feature_value | Explanations stored with each score |
| exposure | `flood_scenario` | lake_id, name, model, source_type (published or experimental), breach_parameters, extent, depth and velocity raster URIs, validation_status | Module E scenarios, data class "simulated" |
| exposure | `asset` | asset_type, geom, attributes, source_id, field_verified | Buildings, roads, bridges, hydropower, schools, health posts |
| exposure | `asset_exposure` | scenario_id, asset_id, max_depth_m, max_velocity_ms, arrival_min | The overlay result per scenario |
| (restricted DB) | `survey_response`, `survey_aggregate` | respondent_code, settlement_code, answers; aggregates with at least five respondents per cell | Community data; only aggregates leave this database |

### Core definitions

```sql
CREATE TYPE data_class AS ENUM (
  'observed', 'remote_sensing_derived', 'simulated', 'predicted',
  'expert_assessment', 'community_reported', 'demo');
CREATE TYPE qa_status AS ENUM ('auto', 'needs_review', 'reviewed', 'rejected', 'published');

CREATE TABLE obs.lake_observation (
  id                   uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  lake_id              uuid NOT NULL REFERENCES core.lake(id),
  scene_id             uuid REFERENCES obs.scene(id),
  observed_on          date NOT NULL,
  geom                 geometry(MultiPolygon, 4326) NOT NULL,
  area_m2              double precision NOT NULL,   -- geodesic: ST_Area(geom::geography)
  area_uncertainty_m2  double precision NOT NULL,
  method               text NOT NULL,               -- e.g. 'otsu_v1', 'rf_v1', 'manual'
  model_version_id     uuid REFERENCES ml.model_version(id),
  confidence           real CHECK (confidence BETWEEN 0 AND 1),
  clear_fraction       real, shadow_fraction real, ice_fraction real,
  qa_status            qa_status NOT NULL DEFAULT 'auto',
  data_class           data_class NOT NULL DEFAULT 'remote_sensing_derived',
  provenance           jsonb NOT NULL,              -- inputs, checksums, parameters, code commit
  UNIQUE (lake_id, scene_id, method)
);
CREATE INDEX ON obs.lake_observation USING gist (geom);
CREATE INDEX ON obs.lake_observation (lake_id, observed_on);
```

### Design rules

- [R] Store geometry in EPSG:4326 and compute area geodesically. All three pilot lakes also fall in UTM zone 45N (EPSG:32645), which the pipeline uses for raster work.
- [R] Manage the schema with Alembic migrations, and map geometry columns with GeoAlchemy2 on SQLAlchemy 2.0.
- [R] The API connects with a read-only role; pipelines use a writer role; nobody but the survey lead can reach the restricted database.
- [R] Demo data uses the `demo` class and a separate seed script, and the API refuses to mix `demo` with any other class in one response.

## 14. Mapbox 3D implementation strategy


[R] Use Mapbox GL JS v3 with the Standard Satellite style and Mapbox Terrain-DEM v1 for the 3D scene, and draw every Project Bajra layer from the API on top. The map shows; the API measures: any number a user reads comes from the API, never from the map's terrain.

### 14.1 Map stack

- [E] Mapbox's own v3 example loads `mapbox://styles/mapbox/standard-satellite`, adds a `raster-dem` source `mapbox://mapbox.mapbox-terrain-dem-v1` (tile size 512, max zoom 14) and calls `setTerrain` with an exaggeration of 1.5 ([Mapbox example](https://docs.mapbox.com/mapbox-gl-js/example/add-terrain/)). Terrain works only in globe and Mercator projections.
- [E] In Standard styles, custom layers go into the `bottom`, `middle` or `top` slots ([v3 migration guide](https://docs.mapbox.com/mapbox-gl-js/guides/migrate/)).
- [E] react-map-gl v8 provides a `react-map-gl/mapbox` entry point for mapbox-gl 3.5 and later ([upgrade guide](https://visgl.github.io/react-map-gl/docs/upgrade-guide)). [R] Render the map in a client-only component and keep one map instance alive across page changes, since each map initialisation counts as a billable load.

```tsx
'use client';
import Map, { NavigationControl, Source } from 'react-map-gl/mapbox';
import 'mapbox-gl/dist/mapbox-gl.css';

// Example only: Tsho Rolpa (ICIMOD ID GL086476E27861N)
export function ExplorerMap({ exaggeration }: { exaggeration: number }) {
  return (
    <Map
      mapboxAccessToken={process.env.NEXT_PUBLIC_MAPBOX_TOKEN}
      initialViewState={{ longitude: 86.476, latitude: 27.861, zoom: 12.5, pitch: 60, bearing: 90 }}
      mapStyle="mapbox://styles/mapbox/standard-satellite"
      terrain={{ source: 'mapbox-dem', exaggeration }}
      maxPitch={85}
    >
      <Source id="mapbox-dem" type="raster-dem" url="mapbox://mapbox.mapbox-terrain-dem-v1" tileSize={512} maxzoom={14} />
      <NavigationControl visualizePitch />
    </Map>
  );
}
```

### 14.2 Layers

| Layer | Source | Data class shown | Rendering | Default |
| --- | --- | --- | --- | --- |
| Lake outlines by date | API GeoJSON (published observations) | Remote-sensing derived | Thin outline, translucent fill; shades of one hue from oldest to newest | On |
| Dated Sentinel-2 image | TiTiler tiles from a stored COG | Observation | Raster with its acquisition date in the legend; swipe comparison | Off |
| Glacier outlines | API vector tiles (RGI 7.0) | Reference | Thin white line | On |
| Rivers | API vector tiles (HydroRIVERS) | Reference | Width by stream order | On |
| Settlements and buildings | OpenStreetMap plus field inventory | Observed or derived | Footprints draped on terrain from zoom 13 | On |
| Roads and bridges | OpenStreetMap plus field inventory | Observed | Lines; bridge symbols with field-verified badge | On |
| Hydropower | Department of Electricity Development list plus field checks | Observed | Symbols by component (intake, powerhouse) | On |
| Published flood scenario | API (published scenarios) | Simulated | Hatched fill labelled with model, breach scenario and source | Off; on in the Exposure page |
| Flood depth | TiTiler tiles | Simulated | Sequential blue ramp with a depth legend in metres | Off |
| Susceptibility score | API | Predicted | Lake symbol by percentile with an uncertainty ring | Research Lab only until Module C passes its gate |
| Environmental anomalies | API | Derived | Badge on the lake, with the baseline stated | Off |

### 14.3 The ten interactions in the brief

1. Select a lake from the side-panel list or by clicking its symbol.
2. Fly to it with `flyTo` (zoom about 13, pitch about 65, bearing along the valley); honour reduced-motion settings.
3. Rotate and tilt with the navigation control, the keyboard or right-drag; pitch capped at 85°.
4. Explore surrounding ranges freely, with a terrain exaggeration slider from 1.0 to 3.0 and a 2D toggle.
5. Inspect a boundary: a popup gives date, area with uncertainty, confidence, method and data class.
6. Compare dates: a timeline filters outlines by date; a swipe view compares two dated Sentinel-2 images.
7. See area change: a Recharts series with an uncertainty band, linked to the timeline.
8. Toggle layers in a grouped panel where each layer carries its data-class badge.
9. Inspect infrastructure: click an asset for attributes, photos and field-verification status.
10. Explore scenarios: only published or clearly experimental scenarios appear, under a banner reading "Simulated scenario, not a forecast".

### 14.4 Visual design

- [R] Map takes at least 70% of the Explorer viewport. A collapsible left panel holds the lake list and lake profile; floating controls sit top right; the layer panel opens on the right; the timeline spans the bottom.
- [R] Neutral interface colours and one accent for selection. Data colours carry meaning only: shades of one hue for time, hatching for simulated layers, dashed outlines for predicted ones.
- [R] Every active layer has a visible legend entry with its data-class badge and source.
- [R] Colour-blind-safe palettes, keyboard access to every control, and text contrast that survives the satellite background.

### 14.5 Performance on ordinary hardware

- [R] Start at exaggeration 1.5, load heavy layers only above set zoom levels, simplify outlines server-side for overview zooms, and serve large layers as vector tiles.
- [R] Offer a 2D mode that turns terrain off for weak GPUs.

### 14.6 Token security

- [E] Public tokens (`pk`) are for browsers; secret tokens (`sk`) are for servers. URL restrictions make a token work only from listed origins, and the default public token cannot be restricted ([Mapbox token guide](https://docs.mapbox.com/accounts/guides/tokens/)).
- [R] Create a new public token with only the read scopes the map needs and URL restrictions for the production domains; use a separate token for local development. Expose it as `NEXT_PUBLIC_MAPBOX_TOKEN`. Keep any secret token in server or CI environment variables only.
- [E] Mapbox's pricing page lists the first 50,000 web map loads per month as free ([pricing](https://www.mapbox.com/pricing/)). [A] Confirm current terms before launch.

## 15. Project directory structure

[R] One repository with a uv workspace for Python and a pnpm-managed Next.js app. The science library sits in `packages/glofcore`, and both the pipelines and the API import it.

```text
bajra/
├── README.md                 # setup, data licences, "not a warning system" disclaimer
├── CLAUDE.md                 # project rules for AI-assisted development
├── .env.example              # every variable name, no values
├── docker-compose.yml        # postgis, api (with TiTiler router), web
├── Makefile                  # setup, lint, test, pipeline shortcuts
├── pyproject.toml            # uv workspace root, Python 3.12
├── uv.lock
├── .github/workflows/        # CI: lint, type-check, tests, build
├── apps/
│   ├── api/                  # FastAPI service
│   │   ├── src/bajra_api/
│   │   │   ├── main.py
│   │   │   ├── settings.py   # pydantic-settings; reads environment variables
│   │   │   ├── db/           # SQLAlchemy 2.0 + GeoAlchemy2 models, sessions
│   │   │   ├── schemas/      # Pydantic v2 response models
│   │   │   ├── routers/      # lakes, observations, events, exposure, models, tiles
│   │   │   └── services/
│   │   ├── migrations/       # Alembic
│   │   └── tests/
│   └── web/                  # Next.js App Router, TypeScript, Tailwind
│       ├── src/app/          # overview, explorer, lakes/[lakeId], risk, exposure, lab
│       ├── src/components/   # map/ (ExplorerMap, LayerPanel, Timeline, Legend), charts/
│       ├── src/lib/api/      # generated OpenAPI types + TanStack Query hooks
│       └── tests/            # Playwright
├── packages/
│   └── glofcore/             # the science library
│       ├── src/glofcore/
│       │   ├── io/           # scene sources (GEE, STAC), DEM readers
│       │   ├── detection/    # Module A
│       │   ├── change/       # Module B
│       │   ├── susceptibility/  # Module C
│       │   ├── anomalies/    # Module D
│       │   ├── exposure/     # Module E
│       │   ├── provenance/   # data classes, checksums, run records
│       │   └── qa/
│       └── tests/            # small golden rasters and polygons
├── pipelines/                # Typer CLI entry points
│   ├── src/bajra_pipelines/
│   └── configs/              # per-lake and per-run YAML
├── notebooks/                # exploration only; imports glofcore, never the reverse
├── data/                     # gitignored, DVC-tracked: raw/ interim/ processed/ external/
│   └── demo/                 # synthetic demo data, labelled as such in every file
├── research/
│   ├── protocols/            # annotation guideline, survey protocol, ethics documents
│   ├── instruments/          # questionnaire (Nepali, English), interview guides
│   └── references.bib
├── docs/
│   ├── architecture.md
│   ├── adr/                  # architecture decision records
│   ├── data-dictionary.md
│   └── model-cards/
└── infra/
    ├── docker/
    └── db/init/              # PostGIS extensions, database roles
```

- [R] Survey microdata never enters the repository or the DVC remote; it lives only in the restricted store.
- [R] Secrets live in a gitignored `.env`; `.env.example` lists names only, and CI reads secrets from the platform's secret store.
- [R] Each architectural choice gets a short decision record in `docs/adr/`, so later contributors see why, not just what.

## 16. Development milestones

[R] The seven phases overlap on purpose: annotation starts while the platform skeleton is built, and fieldwork fits the pre-monsoon window. [A] Dates assume three to four students at 15–20 hours a week and ethics approval by March 2027.

```mermaid
gantt
  title Project Bajra plan, December 2026 to October 2027
  dateFormat YYYY-MM-DD
  axisFormat %b %Y
  section Phases
  1 Research and feasibility     :p1, 2026-12-02, 2027-01-08
  2 Technical architecture       :p2, 2027-01-11, 2027-02-05
  3 Dataset development          :p3, 2027-01-25, 2027-05-28
  Fieldwork (pre-monsoon)        :fw, 2027-03-15, 2027-05-15
  4 ML development               :p4, 2027-03-01, 2027-07-30
  5 Geospatial platform          :p5, 2027-02-15, 2027-06-25
  6 Application integration      :p6, 2027-06-01, 2027-08-27
  7 Validation and documentation :p7, 2027-08-02, 2027-10-15
  section Gates and milestones
  Gate - report approved         :milestone, g1, 2027-01-08, 0d
  Ethics approval (target)       :milestone, eth, 2027-03-01, 0d
  Gate - Module A go/no-go       :milestone, ga, 2027-05-14, 0d
  MVP demo                       :crit, milestone, mvp, 2027-07-02, 0d
  Gate - Module C go/no-go       :milestone, gc, 2027-07-30, 0d
  Final demo and paper draft     :milestone, fin, 2027-10-15, 0d
```

| Phase or milestone | Dates |
| --- | --- |
| 1 Research and feasibility | 2 Dec 2026 to 8 Jan 2027 |
| 2 Technical architecture | 11 Jan to 5 Feb 2027 |
| 3 Dataset development | 25 Jan to 28 May 2027 |
| Fieldwork (pre-monsoon) | 15 Mar to 15 May 2027 |
| 4 ML development | 1 Mar to 30 Jul 2027 |
| 5 Geospatial platform | 15 Feb to 25 Jun 2027 |
| 6 Application integration | 1 Jun to 27 Aug 2027 |
| 7 Validation and documentation | 2 Aug to 15 Oct 2027 |
| Gate: report approved | 8 Jan 2027 |
| Ethics approval (target) | 1 Mar 2027 |
| Gate: Module A go/no-go | 14 May 2027 |
| **MVP demo** | **2 Jul 2027** |
| Gate: Module C go/no-go | 30 Jul 2027 |
| Final demo and paper draft | 15 Oct 2027 |

*Figure and table: planned milestones. The table repeats the chart's dates for viewers without Mermaid support.*

The MVP demo (2 July 2027) needs only Modules A, B and E; Modules C and D can slip without delaying it.

| Phase | Main deliverables | Exit criterion |
| --- | --- | --- |
| 1 Research and feasibility | This report reviewed; ethics application submitted; requests sent for the 2019 Tsho Rolpa survey data and published scenario GIS files | Pilot lake and scope confirmed by reviewers |
| 2 Technical architecture | Repository, Docker Compose, PostGIS schema v1 with migrations, API skeleton, CI, decision records | Architecture review passed |
| 3 Dataset development | Scene inventories 1988–2026; annotation guideline v1; about 600 annotated lake-dates; DEM products; reference area table; infrastructure inventory; survey data if approved | Inter-annotator agreement reported; data dictionary complete |
| 4 ML development | Module A baselines and Random Forest; Module B series and change points; Module C experiment; Module D baselines | Module A gate met; Module C gate decided either way |
| 5 Geospatial platform | Mapbox Explorer with terrain, layers, timeline and lake profiles | All ten interactions work on an ordinary laptop |
| 6 Application integration | Overview, Lake Intelligence, Risk (expert assessments first), Exposure and Research Lab pages | A pipeline run appears in the UI with provenance visible |
| 7 Validation and documentation | Validation report, model cards, limitations page, paper draft, final demo | External review by a glaciologist; limitations shown in the product |

## 17. Hardware and infrastructure requirements

[R] Ordinary laptops are enough for everything except optional deep learning, because Earth Engine does the heavy imagery work and the MVP's data fits in tens of gigabytes. The demo runs on one small cloud machine.

| Need | Minimum | Recommended | Notes |
| --- | --- | --- | --- |
| Developer laptop | 8 GB RAM, 4 cores, 50 GB free SSD | 16 GB RAM, 100 GB or more free SSD | [A] Docker Desktop with WSL2 on Windows plus PostGIS, API and Next.js dev servers use several gigabytes of RAM |
| GPU for the 3D map | Any WebGL2-capable integrated GPU | A discrete GPU helps at high pitch and exaggeration | The 2D mode covers weak machines |
| GPU for ML | None for Random Forest, XGBoost or logistic regression | Free notebook GPUs or a university GPU, only if a U-Net is justified | No GPU purchase is needed for the MVP |
| Imagery compute | GEE Community tier, 150 EECU-hours a month | Contributor tier, 1,000 EECU-hours, if regional feature extraction needs it | Billing account required for Contributor, but noncommercial use is not charged |
| Data storage | 50 GB | 200 GB with a DVC remote for backups | [A] Estimate: lake-sized Sentinel-2 clips, 2016–2026, for about 30 lakes, plus Landsat and DEMs |
| Database | PostGIS in Docker | The same, on a cloud machine for the demo | Well under 5 GB for the MVP |
| Demo hosting | One small virtual machine (2 vCPU, 4–8 GB RAM) running Docker Compose | A managed PostGIS plus a container host when traffic grows | Mapbox's free tier covers a research demo |
| Restricted survey store | An encrypted volume on a university-controlled machine | Encrypted storage with access logging | Never on personal cloud drives |
| Backups | Weekly copies of the DVC remote and database dumps | 3-2-1 backups: three copies, two media, one off-site | Test a restore before fieldwork data arrives |

### Field equipment

- [R] Tablets or phones with offline forms (KoboToolbox or ODK Collect), and spare power banks or a small solar charger.
- [R] A handheld GNSS receiver or a phone with recorded accuracy, and a laser rangefinder for bridge deck and building heights above the channel.
- [R] For any trip above about 3,500 m: acclimatisation days, a trained guide, a satellite communicator, a first-aid kit and travel insurance that covers evacuation.

### Cost categories to budget

- [A] Field travel and lodging along the Tama Koshi corridor; enumerator and translator fees; participant compensation if the ethics committee approves it.
- [A] Equipment above; optional commercial imagery; cloud hosting; publication fees for open-access journals (section 18).

## 18. Research publication opportunities

[R] Three papers and one dataset are realistic from this plan, led by an RQ1 methods paper. Publishing the dataset with a DOI early gives the project a citable output even if later modules slip.

| Planned output | Research questions | Candidate venues | Why it fits |
| --- | --- | --- | --- |
| Per-scene lake area histories with stated uncertainty, 1988–2026, plus error analysis by condition | RQ1, RQ2 | Remote Sensing; Natural Hazards and Earth System Sciences (NHESS); The Cryosphere | Methods and validation for glacial lake monitoring |
| The lake-history and annotation dataset | RQ1 | Earth System Science Data (data paper); Zenodo DOI | Reusable, citable data; complements GLO |
| Exposure growth and warning awareness below Tsho Rolpa | RQ4, RQ5 | International Journal of Disaster Risk Reduction; Mountain Research and Development; NHESS | Links physical exposure with community preparedness |
| Can satellite features reproduce expert GLOF rankings? A spatially validated test | RQ3 | NHESS; Geomatics, Natural Hazards and Risk | A rigorous answer, positive or negative, on a contested method |
| Open-source science library | All | Journal of Open Source Software | Credit for reusable code |
| Early results | Any | EGU General Assembly; AGU Annual Meeting; Climate Change AI workshops at ML conferences; ICIMOD events; Nepal journals such as Jalawaayu and the Journal of Hydrology and Meteorology | Feedback from the GLOF community before journal submission |

- [R] Post preprints (EarthArXiv, or the EGUsphere discussion stage for Copernicus journals) so reviewers and ICIMOD or DHM scientists can comment early.
- [R] Release derived outlines under CC BY 4.0 with Copernicus attribution; anything derived from OpenStreetMap stays under ODbL.
- [R] Invite the glaciologists who review annotations or the method as co-authors where their contribution warrants it, and agree authorship rules at the start.
- [A] Check each venue's current open-access fees and deadlines; budget for fees or seek waivers.

## 19. Potential commercial applications

[R] The most credible commercial path is independent exposure screening and lake monitoring for hydropower and infrastructure owners, lenders and development programmes, not a public warning product. [E] The need is concrete: the 2023 South Lhonak outburst in Sikkim destroyed the 1,200 MW Teesta-III dam ([Sattar et al., 2025](https://doi.org/10.1126/science.ads2659)), and Nepal's Trishuli plants were hit in 2025 and 2026.

### 19.1 Customer segments

| Segment | Problem | Project Bajra offer | Evidence of need |
| --- | --- | --- | --- |
| Hydropower developers, lenders and insurers | Glacier-fed projects face outburst and cascade hazards that feasibility studies may treat once and never revisit | Site-specific exposure screening; recurring satellite monitoring of upstream lakes, including lakes in Tibet | Sun Koshi 1981, Namche 1985, Teesta-III 2023, Trishuli 2025 and 2026 |
| Government and development programmes | Lake inventories age quickly; lowering projects need before-and-after evidence | Inventory refresh, change monitoring, independent evaluation of lake lowering | GLOF Sanjeevani is lowering four lakes from 2026 |
| Road, bridge and municipal planners | Siting new assets in valley floors | Exposure maps on published scenarios, with field-checked assets | [A] To be tested by RQ4 (exposure growth) |
| Investors and companies reporting climate risk | Physical-risk disclosure under frameworks such as IFRS S2 needs defensible hazard information | Documented, reproducible exposure evidence with stated uncertainty | IFRS S2, issued by the ISSB in 2023 |
| Education and training | Students and agency staff need hands-on cryosphere remote-sensing skills | Courses built on the open pipeline and teaching datasets | [A] Demand to be tested with partner universities and agencies |

### 19.2 Licensing constraints that shape the business

| Input | Licence position | Commercial consequence |
| --- | --- | --- |
| Google Earth Engine | Noncommercial quota tiers; commercial use needs a paid licence | Run commercial work on open STAC data, or buy a licence |
| Mapbox GL JS and tiles | Proprietary terms; 50,000 free web map loads a month, then billed | Budget per customer deployment |
| Copernicus Sentinel data, Copernicus DEM | Free, including commercial use, with attribution | No barrier |
| Landsat | US public domain | No barrier |
| Glacial Lake Observatory, GHSL | CC BY 4.0 | Usable with attribution |
| OpenStreetMap | ODbL share-alike for derived databases | Derived asset databases must stay open |
| ICIMOD 2026 Rasuwa synthesis | CC BY-NC-ND 4.0 | Cite it; do not repackage it commercially |
| FABDEM | Listed as non-commercial in mirrors | Use the Copernicus DEM commercially, or license FABDEM |
| Community survey data | Governed by participants' consent | Never sold or reused commercially |

### 19.3 Guardrails

- [R] Never market Project Bajra as an early warning system or sell site-specific "outburst probabilities".
- [R] Every commercial report states its data classes, scenario sources, uncertainty and limitations, and carries a disclaimer reviewed by a lawyer; consider professional indemnity insurance before consulting work.
- [R] Keep the science library and research datasets open; sell monitoring services, integration and expertise.
- [R] Check that the Project Bajra name is free to use as a trademark in Nepal and the main export markets before branding spend.

## 20. Requirements challenged and key risks

[R] Eight parts of the brief should change before building. None weakens the vision; each protects scientific credibility or the schedule.

### 20.1 Requirements to change

| Brief says | Problem | Proposed change |
| --- | --- | --- |
| AI-based susceptibility as a core product feature (Module C) | Positives are scarce and partly circular; honest spatial validation may show near-chance skill (section 9) | Run it as a gated research experiment. The Risk page shows cited expert assessments first; a model appears only after it passes its gate. |
| "Environmental trigger monitoring" (Module D) | No ground truth for triggers; coarse reanalysis; easy to read as a forecast | Rename it "Environmental conditions" and show baseline anomalies only |
| Flood depth and velocity layers | Needs validated hydraulic outputs; common 2D models also ignore dam erosion and sediment | Show published extents first and request the authors' files. Own 2D modelling waits for phase 2 and a supervising hydrologist. |
| Seismic information as a trigger input | The 2015 Gorkha earthquake caused no significant moraine-dam failures (GAPHAZ, 2017) | Show earthquake catalogue context only; no model feature |
| Optional U-Net and Sentinel-1 water detection in the first build | No evidence yet that a Random Forest falls short; radar needs slope correction in steep terrain | Both become phase 2 options, triggered by the Module A gate |
| Five ML modules, six app sections and an original dataset in one cycle | More than three to four part-time students can validate in about ten months | Build the MVP in section 21; the rest follows the gates |
| Field observations at lakes | High-altitude risk for undergraduates; not needed for the research questions | Downstream fieldwork first; lake visits only with trained support |
| A lake-only framing of hazard | The deadliest recent event (Rasuwa, 2026) began without a lake | State the scope in the product and treat cascades as a later research track |

### 20.2 Key project risks

| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
| Ethics approval arrives late and pushes the survey past the pre-monsoon window | Medium | High | Submit in December 2026; the MVP does not depend on survey data; fall back to the October–November 2027 window |
| Annotation takes longer than planned | High | Medium | Start in January; prioritise hard cases; accept 400 lake-dates as a floor |
| Published flood scenarios cannot be obtained as GIS files | Medium | Medium | Digitise from figures with stated positional error; label any own screening "experimental" |
| Earth Engine quota or terms change | Medium | Medium | STAC fallback in the `SceneSource` interface; cache exports |
| Users read Project Bajra as a warning system | Medium | High | Disclaimers on every page, data-class badges, wording rules, no alert features |
| Boundary depiction on the basemap differs from Nepal's official map | Medium | Medium | [A] Check Mapbox worldview options; overlay the Survey Department's official boundary |
| Module C produces a negative result | High | Low if framed well | Gate defined in advance; negative results published |
| Field safety incident | Low | Very high | Downstream-first plan, safety protocol, insurance, satellite communicator |
| Team turnover or loss of knowledge | Medium | Medium | Decision records, data dictionary, tests, `CLAUDE.md` |
| Licence breach (OSM share-alike, non-commercial sources) | Low | Medium | Licence column in `meta.source`; review before any commercial use |

## 21. Final recommendations

[R] Pilot Tsho Rolpa, anchor the research on an uncertainty-aware lake-history question, build a Random Forest water classifier first, and ship an MVP on 2 July 2027 that shows observations and published scenarios, not predictions.

| Decision | Recommendation | Main reason |
| --- | --- | --- |
| Pilot lake | **Tsho Rolpa**, with Imja Tsho as the validation benchmark and Lower Barun as the phase 2 lake | Largest documented exposure and feasible fieldwork; Imja leads only if fieldwork is dropped (section 5) |
| Most defensible research question | **RQ1:** How accurately can an open, automated Sentinel-2 and Landsat pipeline reconstruct per-scene area histories (1988–2026) of Tsho Rolpa, Imja Tsho and Lower Barun, and which Himalayan confounders drive its errors? | Team-made ground truth, falsifiable hypotheses, and no dependence on rare outburst events |
| First ML model | **Random Forest pixel classifier for lake water** (Module A), with DEM-modelled illumination, tested against fixed NDWI/MNDWI and per-scene Otsu baselines under leave-one-lake-out validation | Explainable, cheap, strong for this task, and everything downstream depends on it |
| First susceptibility model | L2-regularised logistic regression, as the baseline every later model must beat | Transparent and hard to overfit with few positives |
| Timeline | MVP demo 2 July 2027; validated release and paper draft 15 October 2027 (section 16) | Fits one academic cycle with the pre-monsoon field window |

### Minimum viable product

- [R] **Data:** per-scene lake outlines, areas, uncertainty and confidence for Tsho Rolpa, Imja and Lower Barun, 1988–2026, plus about 30 annotation lakes; expert-annotated reference set; published hazard ranks with citations; historical event table.
- [R] **3D Explorer:** Mapbox terrain and satellite basemap, lake selection and fly-to, outlines by date with a timeline, dated Sentinel-2 comparison, rivers, settlements, roads, bridges and hydropower, all with data-class badges.
- [R] **Lake Intelligence:** location, elevation, area history with uncertainty band, change statistics, known events, expert assessments, sources.
- [R] **Downstream Exposure:** published scenario extents for each lake with field-checked assets and exposure counts, each labelled with model and source.
- [R] **Research Lab:** dataset explorer, Module A and B metrics, annotation agreement, documentation and limitations.
- [R] **Overview:** monitored lakes, latest observation dates and change summaries.

### Postponed until their gates or phase 2

- [R] Susceptibility scores in the Risk page (Research Lab only until Module C passes its gate).
- [R] Environmental anomaly badges beyond simple baseline percentiles.
- [R] Own hydraulic modelling, flood depth and velocity layers.
- [R] U-Net, Sentinel-1 water mapping, NISAR deformation work, Corona and Hexagon baselines.
- [R] Regional scaling beyond the three basins; user accounts, alerts and notifications of any kind.

### Next 30 days

- [ ] Review this report and confirm the pilot lake and MVP scope
- [ ] Submit the ethics application for the survey and interviews
- [ ] Register a noncommercial Earth Engine project and create a restricted Mapbox public token
- [ ] Request the 2019 Tsho Rolpa UAV and bathymetry data, and GIS files for the published Tsho Rolpa, Imja and Lower Barun scenarios
- [ ] Contact DHM and ICIMOD scientists about expert review of annotations
- [ ] Draft annotation guideline v0.1 and pilot it on 20 lake-dates
- [ ] Save the master instructions as `CLAUDE.md` in the repository and scaffold it per section 15

## References

Sources were checked between 2 and 3 December 2026. Preprints and in-press items are marked; news and agency pages support only the claims tagged [P] or the operational facts they report.

### Peer-reviewed literature

- Benn, D.I., Bolch, T., Hands, K., et al. (2012). Response of debris-covered glaciers in the Mount Everest region to recent warming, and implications for outburst flood hazards. *Earth-Science Reviews* 114, 156–174. [doi:10.1016/j.earscirev.2012.03.008](https://doi.org/10.1016/j.earscirev.2012.03.008)
- Breiman, L. (2001). Random forests. *Machine Learning* 45, 5–32. [doi:10.1023/A:1010933404324](https://doi.org/10.1023/A:1010933404324)
- Byers, A.C., Rounce, D.R., Shugar, D.H., et al. (2019). A rockfall-induced glacial lake outburst flood, Upper Barun Valley, Nepal. *Landslides* 16. [doi:10.1007/s10346-018-1079-9](https://doi.org/10.1007/s10346-018-1079-9)
- Carroll, S.R., Garba, I., Figueroa-Rodríguez, O.L., et al. (2020). The CARE Principles for Indigenous Data Governance. *Data Science Journal* 19, 43. [doi:10.5334/dsj-2020-043](https://doi.org/10.5334/dsj-2020-043)
- Chen, F., Zhang, M., Guo, H., et al. (2021). Annual 30 m dataset for glacial lakes in High Mountain Asia from 2008 to 2017. *Earth System Science Data* 13, 741–766. [doi:10.5194/essd-13-741-2021](https://doi.org/10.5194/essd-13-741-2021)
- Chen, T. and Guestrin, C. (2016). XGBoost: a scalable tree boosting system. *Proceedings of KDD 2016*, 785–794. [doi:10.1145/2939672.2939785](https://doi.org/10.1145/2939672.2939785)
- Cook, K.L., Andermann, C., Gimbert, F., Adhikari, B.R. and Hovius, N. (2018). Glacial lake outburst floods as drivers of fluvial erosion in the Himalaya. *Science* 362, 53–57. [doi:10.1126/science.aat4981](https://doi.org/10.1126/science.aat4981)
- Cook, S.J. and Quincey, D.J. (2015). Estimating the volume of Alpine glacial lakes. *Earth Surface Dynamics* 3, 559–575. [doi:10.5194/esurf-3-559-2015](https://doi.org/10.5194/esurf-3-559-2015)
- Emmer, A., Allen, S.K., Carey, M., et al. (2022). Progress and challenges in glacial lake outburst flood research (2017–2021): a research community perspective. *Natural Hazards and Earth System Sciences* 22, 3041–3061. [doi:10.5194/nhess-22-3041-2022](https://doi.org/10.5194/nhess-22-3041-2022)
- Guth, P.L. and Geoffroy, T.M. (2021). LiDAR point cloud and ICESat-2 evaluation of 1 second global digital elevation models: Copernicus wins. *Transactions in GIS* 25. [doi:10.1111/tgis.12825](https://doi.org/10.1111/tgis.12825)
- Haritashya, U.K., Kargel, J.S., Shugar, D.H., et al. (2018). Evolution and controls of large glacial lakes in the Nepal Himalaya. *Remote Sensing* 10(5), 798. [doi:10.3390/rs10050798](https://doi.org/10.3390/rs10050798)
- Harrison, S., Kargel, J.S., Huggel, C., et al. (2018). Climate change and the global pattern of moraine-dammed glacial lake outburst floods. *The Cryosphere* 12, 1195–1209. [doi:10.5194/tc-12-1195-2018](https://doi.org/10.5194/tc-12-1195-2018)
- Hawker, L., Uhe, P., Paulo, L., et al. (2022). A 30 m global map of elevation with forests and buildings removed. *Environmental Research Letters* 17, 024016. [doi:10.1088/1748-9326/ac4d4f](https://doi.org/10.1088/1748-9326/ac4d4f)
- Hemming, V., Burgman, M.A., Hanea, A.M., McBride, M.F. and Wintle, B.C. (2018). A practical guide to structured expert elicitation using the IDEA protocol. *Methods in Ecology and Evolution* 9, 169–180. [doi:10.1111/2041-210X.12857](https://doi.org/10.1111/2041-210X.12857)
- Huggel, C., Kääb, A., Haeberli, W., Teysseire, P. and Paul, F. (2002). Remote sensing based assessment of hazards from glacier lake outbursts: a case study in the Swiss Alps. *Canadian Geotechnical Journal* 39, 316–330. [doi:10.1139/t01-099](https://doi.org/10.1139/t01-099)
- Kargel, J.S., Leonard, G.J., Shugar, D.H., et al. (2016). Geomorphic and geologic controls of geohazards induced by Nepal's 2015 Gorkha earthquake. *Science* 351, aac8353 (cited via GAPHAZ, 2017). [doi:10.1126/science.aac8353](https://doi.org/10.1126/science.aac8353)
- Kayastha, R.B. and Maskey, S. (2024). Glacial lake outburst flood (GLOF) modeling of Tsho Rolpa glacial lake, Nepal. *Proceedings of IAHS* 387, 59–63. [doi:10.5194/piahs-387-59-2024](https://doi.org/10.5194/piahs-387-59-2024)
- Khadka, N., Pandey, V.P., Watson, C.S., et al. (2026). The 2024 cascading glacial lake outburst flood in the Thame Valley of Everest region, Nepal: process, impacts and implications. *Natural Hazards and Earth System Sciences* 26, 4131–4152. [doi:10.5194/nhess-26-4131-2026](https://doi.org/10.5194/nhess-26-4131-2026)
- Lala, J.M., Rounce, D.R. and McKinney, D.C. (2018). Modeling the glacial lake outburst flood process chain in the Nepal Himalaya: reassessing Imja Tsho's hazard. *Hydrology and Earth System Sciences* 22, 3721–3737. [doi:10.5194/hess-22-3721-2018](https://doi.org/10.5194/hess-22-3721-2018)
- Liu, F.T., Ting, K.M. and Zhou, Z.-H. (2008). Isolation forest. *Proceedings of the 8th IEEE International Conference on Data Mining*, 413–422. [doi:10.1109/ICDM.2008.17](https://doi.org/10.1109/ICDM.2008.17)
- Lundberg, S.M. and Lee, S.-I. (2017). A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems* 30. [arXiv:1705.07874](https://arxiv.org/abs/1705.07874)
- Lützow, N., Veh, G. and Korup, O. (2023). A global database of historic glacier lake outburst floods. *Earth System Science Data* 15, 2983–2998. [doi:10.5194/essd-15-2983-2023](https://doi.org/10.5194/essd-15-2983-2023)
- Maurer, J.M., Schaefer, J.M., Rupper, S. and Corley, A. (2019). Acceleration of ice loss across the Himalayas over the past 40 years. *Science Advances* 5, eaav7266. [doi:10.1126/sciadv.aav7266](https://doi.org/10.1126/sciadv.aav7266)
- McFeeters, S.K. (1996). The use of the Normalized Difference Water Index (NDWI) in the delineation of open water features. *International Journal of Remote Sensing* 17, 1425–1432. [doi:10.1080/01431169608948714](https://doi.org/10.1080/01431169608948714)
- Mergili, M., Fischer, J.-T., Krenn, J. and Pudasaini, S.P. (2017). r.avaflow v1, an advanced open-source computational framework for the propagation and interaction of two-phase mass flows. *Geoscientific Model Development* 10, 553–569. [doi:10.5194/gmd-10-553-2017](https://doi.org/10.5194/gmd-10-553-2017)
- Meyer, H. and Pebesma, E. (2021). Predicting into unknown space? Estimating the area of applicability of spatial prediction models. *Methods in Ecology and Evolution* 12, 1620–1633. [doi:10.1111/2041-210X.13650](https://doi.org/10.1111/2041-210X.13650)
- Nobre, A.D., Cuartas, L.A., Hodnett, M., et al. (2011). Height Above the Nearest Drainage: a hydrologically relevant new terrain model. *Journal of Hydrology* 404, 13–29. [doi:10.1016/j.jhydrol.2011.03.051](https://doi.org/10.1016/j.jhydrol.2011.03.051)
- Ploton, P., Mortier, F., Réjou-Méchain, M., et al. (2020). Spatial validation reveals poor predictive performance of large-scale ecological mapping models. *Nature Communications* 11, 4540. [doi:10.1038/s41467-020-18321-y](https://doi.org/10.1038/s41467-020-18321-y)
- Rawlins, L.D., Watson, C.S., Bhambri, R., Khadka, N. and Chand, M.B. (2026). Glacial Lake Observatory (GLO): annual dataset of glacial lakes in Nepal and transboundary catchments (2017–2024). *Earth System Science Data* 18, 5143–5165. [doi:10.5194/essd-18-5143-2026](https://doi.org/10.5194/essd-18-5143-2026); data [doi:10.5281/zenodo.17802333](https://doi.org/10.5281/zenodo.17802333)
- Roberts, D.R., Bahn, V., Ciuti, S., et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography* 40, 913–929. [doi:10.1111/ecog.02881](https://doi.org/10.1111/ecog.02881)
- Rounce, D.R., McKinney, D.C., Lala, J.M., Byers, A.C. and Watson, C.S. (2016). A new remote hazard and risk assessment framework for glacial lakes in the Nepal Himalaya. *Hydrology and Earth System Sciences* 20, 3455–3475. [doi:10.5194/hess-20-3455-2016](https://doi.org/10.5194/hess-20-3455-2016)
- Rounce, D.R., Watson, C.S. and McKinney, D.C. (2017). Identification of hazard and risk for glacial lakes in the Nepal Himalaya using satellite imagery from 2000–2015. *Remote Sensing* 9(7), 654. [doi:10.3390/rs9070654](https://doi.org/10.3390/rs9070654)
- Saito, T. and Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLOS ONE* 10, e0118432. [doi:10.1371/journal.pone.0118432](https://doi.org/10.1371/journal.pone.0118432)
- Sattar, A., Haritashya, U.K., Kargel, J.S., Leonard, G.J., Shugar, D.H. and Chase, D.V. (2021). Modeling lake outburst and downstream hazard assessment of the Lower Barun Glacial Lake, Nepal Himalaya. *Journal of Hydrology* 598, 126208. [doi:10.1016/j.jhydrol.2021.126208](https://doi.org/10.1016/j.jhydrol.2021.126208)
- Sattar, A., et al. (2025). The Sikkim flood of October 2023: drivers, causes, and impacts of a multihazard cascade. *Science*. [doi:10.1126/science.ads2659](https://doi.org/10.1126/science.ads2659)
- Sen, P.K. (1968). Estimates of the regression coefficient based on Kendall's tau. *Journal of the American Statistical Association* 63, 1379–1389. [doi:10.1080/01621459.1968.10480934](https://doi.org/10.1080/01621459.1968.10480934)
- Sherry, J. and Curtis, A. (2017). At the intersection of disaster risk and religion (a Tsho Rolpa case study). *Environmental Hazards* 16(4), 314–329. [doi:10.1080/17477891.2017.1298983](https://doi.org/10.1080/17477891.2017.1298983)
- Shrestha, B.B., Nakagawa, H., Kawaike, K. and Zhang, H. (2012). Glacial and sediment hazards in the Rolwaling valley, Nepal. *International Journal of Erosion Control Engineering* 5(2), 123–133. [doi:10.13101/ijece.5.123](https://doi.org/10.13101/ijece.5.123)
- Shrestha, F., Steiner, J.F., et al. (2023). A comprehensive and version-controlled database of glacial lake outburst floods in High Mountain Asia. *Earth System Science Data* 15, 3941–3961. [doi:10.5194/essd-15-3941-2023](https://doi.org/10.5194/essd-15-3941-2023)
- Shugar, D.H., et al. (2020). Rapid worldwide growth of glacial lakes since 1990. *Nature Climate Change* 10, 939–945. [doi:10.1038/s41558-020-0855-4](https://doi.org/10.1038/s41558-020-0855-4)
- Somos-Valenzuela, M.A., McKinney, D.C., Rounce, D.R. and Byers, A.C. (2014). Changes in Imja Tsho in the Mount Everest region of Nepal. *The Cryosphere* 8, 1661–1671. [doi:10.5194/tc-8-1661-2014](https://doi.org/10.5194/tc-8-1661-2014)
- Somos-Valenzuela, M.A., McKinney, D.C., Byers, A.C., Rounce, D.R., Portocarrero, C. and Lamsal, D. (2015). Assessing downstream flood impacts due to a potential GLOF from Imja Tsho in Nepal. *Hydrology and Earth System Sciences* 19, 1401–1412. [doi:10.5194/hess-19-1401-2015](https://doi.org/10.5194/hess-19-1401-2015)
- Taylor, C., Robinson, T.R., Dunning, S., Carr, J.R. and Westoby, M. (2023). Glacial lake outburst floods threaten millions globally. *Nature Communications* 14, 487. [doi:10.1038/s41467-023-36033-x](https://doi.org/10.1038/s41467-023-36033-x)
- Veh, G., Korup, O., Specht, S., Roessner, S. and Walz, A. (2019). Unchanged frequency of moraine-dammed glacial lake outburst floods in the Himalaya. *Nature Climate Change* 9, 379–383. [doi:10.1038/s41558-019-0437-5](https://doi.org/10.1038/s41558-019-0437-5)
- Vollrath, A., Mullissa, A. and Reiche, J. (2020). Angular-based radiometric slope correction for Sentinel-1 on Google Earth Engine. *Remote Sensing* 12(11), 1867. [doi:10.3390/rs12111867](https://doi.org/10.3390/rs12111867)
- Vuichard, D. and Zimmermann, M. (1987). The 1985 catastrophic drainage of a moraine-dammed lake, Khumbu Himal, Nepal: cause and consequences. *Mountain Research and Development* 7(2), 91–110. [doi:10.2307/3673305](https://doi.org/10.2307/3673305)
- Walder, J.S. and O'Connor, J.E. (1997). Methods for predicting peak discharge of floods caused by failure of natural and constructed earthen dams. *Water Resources Research* 33, 2337–2348. [doi:10.1029/97WR01616](https://doi.org/10.1029/97WR01616)
- Wang, X., et al. (2020). Glacial lake inventory of High Mountain Asia in 1990 and 2018 derived from Landsat images. *Earth System Science Data* 12, 2169–2182. [doi:10.5194/essd-12-2169-2020](https://doi.org/10.5194/essd-12-2169-2020)
- Wilkinson, M.D., Dumontier, M., Aalbersberg, I.J., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data* 3, 160018. [doi:10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
- Xu, H. (2006). Modification of normalised difference water index (NDWI) to enhance open water features in remotely sensed imagery. *International Journal of Remote Sensing* 27, 3025–3033. [doi:10.1080/01431160600589179](https://doi.org/10.1080/01431160600589179)
- Zhang, T., Wang, W., An, B. and Wei, L. (2023). Enhanced glacial lake activity threatens numerous communities and infrastructure in the Third Pole. *Nature Communications* 14. [doi:10.1038/s41467-023-44123-z](https://doi.org/10.1038/s41467-023-44123-z)
- Zheng, G., Allen, S.K., Bao, A., et al. (2021). Increasing risk of glacial lake outburst floods from future Third Pole deglaciation. *Nature Climate Change* 11, 411–417. [doi:10.1038/s41558-021-01028-3](https://doi.org/10.1038/s41558-021-01028-3)
- Hazard assessment of a pair of glacial lakes in Nepal Himalaya: unfolding combined outbursts of Upper and Lower Barun (2023). *Geomatics, Natural Hazards and Risk*. [PreventionWeb record](https://preventionweb.net/quick/83774)

### Preprints and in-press work [P]

- Kahn, M., Arjel, M., Adhikari, N., Sherpa, M. and Pope, J. (2026). Which site, and when: a free-satellite-data test of Himalayan glacial lake bursts, landslides, and ice floods. [arXiv:2608.12422](https://arxiv.org/abs/2608.12422)
- Zhang et al. (2026, in press). Transboundary outburst floods from giant supraglacial lakes over the Himalayan China–Nepal border. *Advances in Climate Change Research*.
- Repeated supraglacial lake drainage from the Purepu Glacier system (2026). [EGUsphere preprint egusphere-2026-4065](https://egusphere.copernicus.org/preprints/2026/egusphere-2026-4065/)

### Reports and guidance

- GAPHAZ (2017). *Assessment of Glacier and Permafrost Hazards in Mountain Regions: Technical Guidance Document.* Prepared by Allen, S., Frey, H., Huggel, C., et al. IACS and IPA, Zurich and Lima, 72 pp. [PDF](https://geoclimalp.irpi.cnr.it/wp-content/uploads/2020/08/gaphaz.pdf)
- ICIMOD (2011). *Glacial Lakes and Glacial Lake Outburst Floods in Nepal.* ICIMOD, Kathmandu. [PDF](https://documents1.worldbank.org/curated/en/150061467986261271/pdf/98829-WP-Box393178B-PUBLIC-Glacial-lakes-and-glacial-late-outburst-floods-in-Nepal.pdf)
- Bajracharya, S.R., et al. (2020). *Inventory of Glacial Lakes and Identification of Potentially Dangerous Glacial Lakes in the Koshi, Gandaki, and Karnali River Basins of Nepal, the Tibet Autonomous Region of China, and India.* ICIMOD and UNDP. [PDF](https://nepal.un.org/sites/default/files/2020-10/Inventory_Glacial_Lakes_2020_Full2.pdf)
- ICIMOD (2019). Reassessing Tsho Rolpa glacial lake. [Web page](https://icimod.org/reassessing-tsho-rolpa-glacial-lake/)
- ICIMOD (2021). The Melamchi flood disaster: cascading hazard and the need for multihazard risk management. [Record](https://lib.icimod.org/record/35284)
- ICIMOD (2026). Understanding the Gyirong–Rasuwa disaster of 26 August 2026: a preliminary synthesis. [doi:10.53055/ICIMOD.1150](https://lib.icimod.org/records/qdvc1-tc123) (CC BY-NC-ND 4.0)
- IPCC (2022). Annex II: Glossary. In *Climate Change 2022: Impacts, Adaptation and Vulnerability* (Working Group II, Sixth Assessment Report). Cambridge University Press.
- UNDRR (2017). Sendai Framework terminology: [hazard](https://www.undrr.org/terminology/hazard), [exposure](https://www.undrr.org/terminology/exposure), [vulnerability](https://www.undrr.org/terminology/vulnerability).
- Nepal, Individual Privacy Act, 2075 (2018). [ADB legal portal](https://lpr.adb.org/resource/privacy-act-2075-2018-nepal)

### Datasets and technical documentation

- Shean, D. (2017). High Mountain Asia 8-meter DEMs derived from along-track optical imagery, Version 1. NSIDC. [doi:10.5067/GSACB044M4PK](https://nsidc.org/data/hma_dem8m_at)
- Copernicus DEM collection description. [Copernicus Data Space](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)
- Google Earth Engine noncommercial tiers. [Developer guide](https://developers.google.com/earth-engine/guides/noncommercial_tiers)
- NISAR L-band data now publicly available. [ASF notice](https://asf.alaska.edu/notices/nisar-l-band-data-now-publicly-available/)
- Mapbox: [3D terrain example](https://docs.mapbox.com/mapbox-gl-js/example/add-terrain/), [v3 migration guide](https://docs.mapbox.com/mapbox-gl-js/guides/migrate/), [access tokens](https://docs.mapbox.com/accounts/guides/tokens/), [pricing](https://www.mapbox.com/pricing/)
- react-map-gl v8. [Upgrade guide](https://visgl.github.io/react-map-gl/docs/upgrade-guide)

### News, agency and programme pages

- Copernicus EMS (2026). Flood in Nepal, activation EMSR927. [Page](https://mapping.emergency.copernicus.eu/news/flood-in-nepal-emsr927/)
- ICIMOD (2026). Kyirong–Rasuwa flood 2026 resource page. [Page](https://www.icimod.org/kyirong-rasuwa-flood-2026-nepal-china-border/)
- Ratopati (2026). Rasuwa flood death toll reaches 1,377; 5,130 still missing. [Article](https://english.ratopati.com/story/78638)
- Kathmandu Post (2026). Nepal is draining four glacial lakes. Scientists say it is not enough. [Article](https://kathmandupost.com/climate-environment/2026/09/06/nepal-is-draining-four-glacial-lakes-scientists-say-it-is-not-enough)
- Kathmandu Post (2018). Lack of telecom network drops Tsho Rolpa lake level updates. [Article](https://kathmandupost.com/miscellaneous/2018/07/31/lack-of-telecom-network-drops-tsho-rolpa-lake-level-updates)
- Nepali Times (2025). Rasuwa flood likely a GLOF. [Article](https://nepalitimes.com/news/rasuwa-flood-likely-a-glof)
- Nepali Times. Hydropower on thin ice. [Article](https://nepalitimes.com/hydropower-on-thin-ice)
- Green Climate Fund (2026). Strengthening resilience to glacier risks in Nepal and beyond. [Statement](https://www.greenclimate.fund/about/news-and-updates/strengthening-resilience-glacier-risks-nepal-and-beyond)
- Climate Home News (2025). Nepal and China agree to cooperate on glacial lake flooding. [Article](https://climatechangenews.com/2025/08/27/nepal-and-china-agree-to-cooperate-on-glacial-lake-flooding-as-warming-hikes-threat/)
- EGU21-4163 (2021). Imja lake lowering and early warning. [Abstract](https://meetingorganizer.copernicus.org/EGU21/EGU21-4163.html)
- UNDRR. Impact-based early warning module in Nepal's BIPAD portal. [Case study](https://www.undrr.org/resource/case-study/impact-based-early-warning-module-nepals-bipad-portal)

## Appendix A. Research notes not in the report body

These notes keep the further findings gathered during the Phase 1 research (2–3 December 2026) that did not fit the report body. Each item names its source. Items marked **[P]** come from news, agency pages, preprints or search summaries; check them against the primary source before reuse.

### A1. The 26 August 2026 Gyirong–Rasuwa disaster

- ICIMOD's preliminary synthesis (13 October 2026, DOI 10.53055/ICIMOD.1150, CC BY-NC-ND 4.0) calls the event "a cascading cryospheric geohazard rather than a conventional glacial lake outburst flood (GLOF)", started by "a catastrophic rock-and-ice collapse in the Langtang region". The precise mechanism is still under investigation.
- [P] ICIMOD's resource page (its Q&A section) says a slab of rock and glacier ice broke from the north face of Langtang Lirung (7,227 m) shortly after 08:37. Debris fell about 1,200 m into the Lhende Khola valley and climbed the valley walls to about 400 m. The front moved at tens of metres per second over the first 20–25 km.
- [P] The same page reports a USGS seismic magnitude of Ms 5.2 and a GFZ estimate of Mw 5.7, with a landslide-type signature, and a second, smaller collapse about three hours later. Satellite radar reportedly showed up to 30 cm of movement in the 3–4 weeks before failure. One analysis (IRDR Young Scientists) suggests failure began on 25 August; this is unresolved.
- [P] On warnings, the page says "the flood came from the mountain, not the sky, which is exactly why rainfall-based flood warning did not trigger". A summarised part of the page reports DHM SMS alerts to about 679,000 people at about 09:15–09:16, after the surge had entered the Bhote Koshi.
- [P] The Trishuli at Galchhi rose as much as 9 m within 30 minutes, and at Malekhu about 7 m (WMO, citing ICIMOD).
- [P] A barrier lake formed on the Tibet side, holding about 1.5–2 million m³, with about 3 million m³ more expected over three days (China's Ministry of Water Resources, reported by Al Jazeera, 27–28 August 2026).

Reported toll as NDRRMA figures rose [P]:

| As of | Dead | Missing | Source |
| --- | --- | --- | --- |
| 27 Aug 2026, 18:20 | 359 bodies recovered; 73 injured | "Significant numbers", including foreign tourists | WMO, citing NDRRMA |
| 31 Aug 2026, 09:00 | 903 | 4,202 (an approximate figure) | Onlinekhabar, citing NDRRMA |
| 4 Sep 2026, 12:30 | 1,287 | About 5,083, including unidentified bodies; 583 foreign nationals | Kathmandu Post, citing NDRRMA and authorities |
| 10 Sep 2026, 11:00 | 1,377 | 5,130; 13,656 rescued | Ratopati, citing NDRRMA |
| 20 Sep 2026, 19:00 | 1,451 | 5,786, including 636 foreign nationals | Search summary only; page not opened |
| About 75 days after | 1,464 | 5,285 | Search summary only; page not opened |

### A2. The 8 July 2025 Rasuwa flood (Purepu glacier)

- [P] Nepali Times (8 July 2025): the Timure gauge rose 3.5 m at 03:10; Syabrubesi rose 3.65 m at 03:30, then 5.37 m before the station stopped reporting. Early reports gave 9 dead and 20 missing, with 150 people rescued by helicopter.
- [P] The same report lists damage at the Rasuwagadhi, Trishuli III, Trishuli and Benighat plants and the Trishuli substation, knocking out about 230 MW (about 8% of supply), and more than 100 trucks and electric vehicles swept away at Timure dry port. Stimson (22 July 2025 update, search summary) gives at least 11 dead, 17 missing and nearly 250 MW affected across seven plants.
- [P] EGUsphere preprint egusphere-2026-4065: the Purepu supraglacial lake also drained on 12–15 July 2023; it had grown to about 0.70–0.72 km² before both events; DEM-based volume loss was 0.87 million m³ in 2023 and 3.55 million m³ in 2025; residual water persisted into 2026.
- [P] Zhang et al. (in press, Advances in Climate Change Research): lake area 0.68 ± 0.03 km², volume about 9.09 million m³, about 7.22 million m³ released within about 35 hours.
- [P] Li et al. (EGU26-11346): lake area about 0.6 km² from Gaofen-7 data; the estimated outburst volume does not match downstream hydrographs, which the authors attribute to sediment entrainment.

### A3. The 16 August 2024 Thame flood (Khadka et al., 2026)

- The upper Ngole lake (4,890 m) formed in the late 2000s and reached 0.11 km² before its outburst. The lower lake, Ngole Pokhari (4,718 m), grew 20% between 1989 and 2024.
- The combined release was about 7.7 × 10⁵ m³ (the preprint version gave about 6 ± 0.65 × 10⁵ m³), with an initial peak above 800 m³/s.
- The flood reached Thame village (3,800 m, about 5 km from Namche, with a 930 kW hydropower plant) within 22 minutes; effects were traced more than 50 km downstream. Losses reached USD 6.18 million in Khumbu Pasang Lhamu Rural Municipality alone.
- Two trigger scenarios were modelled: a hydrological tipping point, or a displacement wave from glacier calving or a rock avalanche into the upper lake.
- Zhang et al. (2023c, as cited by Khadka et al.) had rated the upper lake high hazard; other regional and local assessments missed the lakes because of their small size.

### A4. Melamchi, 15 June 2021

- ICIMOD (2021): the disaster "cannot be attributed to a single factor". Intense upstream rainfall set off cascading hazards. Satellite comparison shows moraine disintegration on the lake's north side, and the lake is absent from post-event imagery. Pre-monsoon snowfall linked to cyclones Yaas and Tauktae added to headwater conditions.
- [P] A 2023 study (Talchabhadel, Kumar et al.) argues that a sequence of non-extreme events, not one extreme event, drove the devastation.

### A5. ICIMOD inventories in more detail

- ICIMOD (2011) mapped 1,466 glacial lakes in Nepal, against 2,323 in the 2001 inventory, a difference driven mainly by method. It reviewed 21 potentially critical lakes: 6 in Category I, 4 in Category II and 11 in Category III. Its Category I table lists Tsho Rolpa, Lower Barun and Imja Tsho first; Tsho Rolpa, Imja Tsho and Thulagi were chosen for field investigation.
- ICIMOD (2011) counts at least 24 GLOFs affecting Nepal: 14 originating in Nepal (including a prehistoric Seti Khola event about 450 years ago and six undated events found geomorphologically) and 10 from Tibet between 1935 and 1995.
- Event details in ICIMOD (2011): Nare (1977) released 4–5 × 10⁵ m³ with a peak of about 800 m³/s and cost 2–3 lives. Dig Tsho (1985) released 6–10 million m³ in about four hours (average about 500 m³/s, peak up to 2,000 m³/s) and destroyed the Namche Small Hydel 11 km below the breach.
- Tibetan outbursts in ICIMOD (2011): Tara-Cho 1935 (piping); Longda 1964; Gelhaipuco 1964 (glacier surge; a highway and 12 trucks); Zhangzangbo 1964 (piping); Ayaco 1968–1970; Zhangzangbo 1981 (avalanche; Sun Koshi hydropower diversion weir, two bridges and Arniko Highway sections, about USD 3 million); Jinco 1982 (glacier surge); Zanaco 1995.
- Bajracharya et al. (2020) mapped 3,624 lakes of at least 0.003 km² from 2015 Landsat OLI imagery (some from 2014 and 2016), 1,410 of them at least 0.02 km². They removed 1,358 erosional or valley-type lakes from the danger analysis and drew longitudinal profiles for 52 lakes.
- Of the 47 potentially dangerous lakes, 42 are in the Koshi, 3 in the Gandaki and 2 in the Karnali basin; 25 are in Tibet, 21 in Nepal and 1 in India. Ranks: 31 Rank I, 12 Rank II, 4 Rank III. Nepal's list keeps 13 lakes from 2011 and adds 8.
- Rank I entries in Bajracharya et al. (2020):
  - Lower Barun (GL087092E27798N): "Possibility of lake expansion; calving source glacier; chances of landslides and ice avalanches at the wall to the right of the lake; one lake and two small lakes in the upper catchment."
  - Imja Tsho (GL086925E27898N): "Lake water lowered by 4 m in 2016; lake expansion reduced; ice underneath end moraine; merging of supraglacial pond." The report's text elsewhere says 3.4 m.
  - Tsho Rolpa (GL086476E27861N): "Lake water lowered in 2000; expanding rapidly with the retreat of calving source glacier; steep moraine; side moraine is thin and in danger; hanging lake in tributary glacier."
- The 2020 report's UNDP foreword: Nepal has experienced 26 GLOFs since 1977, 14 originating in Nepal; exposed elements are valued at USD 35.5 million at Imja and USD 415.35 million at Thulagi; the next phase targets Thulagi (Dona), Lower Barun, Lumding Tsho and Chamlang North (Hongu II).
- Other figures quoted in the 2020 report: about 1.6 million people live within 3 km downstream of moraine-dammed lakes in Nepal (Ghimire, 2004); Koshi basin lakes rose from 1,160 (1977) to 2,168 (2010); Trakarding glacier retreated 66 m a year in 1957–2000 and Imja glacier 74 m a year in 2001–2006; inventories should be repeated at least every five years.

### A6. Lake-specific figures

#### Imja Tsho

- Area (Haritashya et al., 2018): seven ponds totalling 0.03 km² (1956); 0.07 km² (1964); 0.19 km² (1975); 0.40 km² (1984); 0.60 km² (1992); 1.06 km² (May 2009); 1.28 km² plus 0.12 km² for Amphulapche Lake (October 2014); 1.30–1.33 km² (2017). Average growth about 0.03 km² a year over 1975–2017.
- Bathymetry as reported by different surveys: 28 million m³ (1992); 35.8 ± 0.7 million m³ with 90.5 m maximum depth (2002); 35.5 million m³ with 96.5 m (2009); 61.7 ± 3.7 million m³ with 116.3 ± 5.2 m (2012); 78.4 million m³ with 150 m (2014). Survey methods differ, so these are not a single consistent series.
- Potential breach volume rose from 21 million m³ (2002) to 34.1 ± 1.08 million m³ (2012); the glacier was receding about 52 m a year, with ice over 200 m thick at its centre (Somos-Valenzuela et al., 2014).
- The 2016 lowering "reduced the drainable volume by about 10%" (Haritashya et al., 2018).
- Somos-Valenzuela et al. (2015), using a two-dimensional debris-flow model: lowering of about 3 m gives "only minor flood impact reduction" at Dingboche; 10 m gives a significant reduction; 20 m "almost eliminates all flood impact at Dingboche"; impacts at Phakding are significant.
- Lala et al. (2018) chained RAMMS (avalanche) and BASEMENT (wave, erosion and flood); neither modelled case flooded outside the river channel at downstream villages.

#### Tsho Rolpa

- Area 0.23 km² (1959) to 1.65 km² (2021); linear projections of 2.33 km² in 30 years and 2.53 km² in 40 years (Kayastha and Maskey, 2024).
- ICIMOD (2019): about 1.6 km², with 3.3% growth over 2010–2015; elevation 4,560 m; Trakarding glacier retreating 60 m a year in 2009–2019. The 7–21 May 2019 expedition recommended bathymetric surveys at least every two years, monitoring of end-moraine displacement and a hydro-meteorological station. It visited Naa, Beding, Gongar Khola and Singati directly downstream, and put about 6,000 households at risk.
- Kayastha and Maskey (2024) combined a Froehlich (1995) peak estimate, an NWS-BREACH hydrograph and 2D HEC-RAS on the 2015 ALOS PALSAR RTC DEM. A 20 m breach peaks at 8,198 m³/s after 4 h 10 min, a 40 m breach at 26,662 m³/s after 4 h 30 min, and a 20 m breach 40 years on at 10,662 m³/s. Flood heights reach 11.4 m at 20 km and 14.7 m at 185 km downstream (Sun Koshi, Udayapur). [P] Their summary cites more than 7 hours of lead time for the 40-year scenario.
- Shrestha et al. (2012): empirical peak discharge of 7,759–90,296 m³/s; serious damage could reach 100 km or more downstream; listed failure causes include overflow and erosion from falling ice or boulders, seepage, ice-core melting and earthquakes.
- [P] Not verified at source: 1.537 km², 85.94 million m³, maximum depth 135 m and mean depth 55 m (Wikipedia infobox, citing Shrestha and Nakagawa, 2014).
- [P] Nepali Times: the Rolwaling Khola joins the Tama Koshi just above the 456 MW Upper Tamakoshi powerhouse (operating since 2021), which a 2023 rockfall damaged before it returned to service; researchers say about 11.5 m more lowering would be needed. The Kathmandu Post reports project engineers' confidence that the design can withstand a worst-case Tsho Rolpa flood; that is a developer claim, not an independent finding.
- [P] Warning-system history: WRI says the late-1990s system stopped working in 2002; a UNDP-linked account says Netherlands-supported sirens lapsed during the conflict; an advanced sensor system went in after the 2015 earthquake; by 2018 high communication charges and no mobile internet had stopped lake-level updates (Kathmandu Post); Dialogue Earth reports the systems "were damaged long ago".
- The May 2019 UAV DEM and bathymetry dataset is catalogued by the UK NERC Environmental Data Service, DOI 10.5285/8e483692-3b65-41d2-a7fd-5a3cd589a71c; its licence is not yet confirmed.

#### Lower Barun

- Haritashya et al. (2018): area 0.04 km² (1975) to 1.8 km² (2017), averaging 0.04 km² a year; up 34% over 2000–2017 and by 0.19 km² in the last three years, 50% faster than the long-term average.
- October 2015 bathymetry: 112.3 million m³ with 205 m maximum depth, "27% deeper and 27% larger volumetrically than Imja Lake"; elevation 4,550 m. Lower Barun Glacier shows terminal acceleration linked to calving, and the authors "recommend near-term hazard mitigating intervention".
- For comparison, Thulagi held 36.1 million m³ with 76 m maximum depth (October 2017); its growth "almost ceased after 2000", and it "might be the least hazardous (but not completely safe) of the three lakes" (Haritashya et al., 2018).
- Combined Upper and Lower Barun outburst (Geomatics, Natural Hazards and Risk, 2023): a flood from Upper Barun alone would not travel beyond about 50 km; the combined flow could exceed 85 km, inundating 60 buildings, motorable bridges and Arun hydropower infrastructure.
- [P] Other modelled peaks not checked at source: 5,768 m³/s for a 20 m breach (Gurung et al., 2021, Jalawaayu); 2,600–7,900 m³/s for Lower Barun and 1,400–5,400 m³/s for Thulagi (a 2019 AGU abstract using NWS-BREACH and HEC-RAS; authorship unconfirmed).
- [P] A 2025 preprint cites Sattar et al. (2021) for avalanche-driven overtopping pulses lasting 20–21 seconds.
- [P] HESS discussion paper hess-2023-260 (21 Nepal lakes): Tsho Rolpa, Lower Barun and Thulagi bear the most serious GLOF impacts on buildings and roads and influence existing hydropower facilities.

### A7. Mitigation programmes and policy

- GLOF Sanjeevani: a GCF grant of USD 36.16 million (approved July 2025) plus about USD 13.8 million from government and partners, about USD 50 million in total, with about 2.3 million beneficiaries. Target lakes: Lumding Tsho and Hongu-2 (Solukhumbu), Lower Barun (Sankhuwasabha) and Thulagi/Dona (Manang).
- Implementation began in March 2026, with USD 9 million disbursed to UNDP by September 2026. No construction is planned in 2026 while consultants, environmental assessment, design refinement and depth studies proceed. The planned lowering is "somewhere around what was done at Tsho Rolpa and Imja". DHM aimed to finish a risk assessment of all glacial lakes within 2026 (Kathmandu Post, 6 September 2026; GCF, 4 September 2026).
- Scientists quoted by the Kathmandu Post (2026): Alton Byers ("This idea of a three-metre reduction ... is not sufficient"); Nitesh Khadka (lowering by "two or four metres achieves very little"); Jeffrey Kargel (the hazard and risk assessments "are out of date"); Rijan Kayastha ("Lowering a lake is not the same as removing the risk").
- Imja project (UNDP/GEF Community-Based Flood and Glacial Lake Outburst Risk Reduction Project, about USD 7.2 million, started 2013): the Nepal Army was contracted in March 2015; about 40 army personnel and more than 100 local high-altitude workers dug the channel; lowering finished in late 2016 (EGU21-4163 gives 23 November 2016).
- [P] CGTN (October 2026) describes a new national flood-forecasting and early-warning initiative of about USD 7.54 million covering mid-May to mid-October.

### A8. Nepal–China data-sharing timeline [P]

| When | What |
| --- | --- |
| Late August 2026 | After the Rasuwa disaster, the two foreign ministers agreed to expand real-time hydrological data sharing; China shared monitoring data on the new barrier lake |
| May 2026 | Kathmandu meeting; Chinese representatives said they lacked a mandate to sign an agreement |
| April 2026 | Nepal asked China to halt a safety wall on the Bhote Koshi |
| August 2025 | Lhasa meeting agreed cross-border GLOF information sharing for Sindhupalchok District |
| 2019 | Agreement on the Boundary Management System covers shared rivers, with no GLOF mechanism |
| 2014 | A Third Pole research agreement covered river flow and flood-forecasting information |

### A9. Further global and regional findings

- Shugar et al. (2020) mapped lakes in 254,795 satellite images; glacial lakes hold about 0.43 mm of sea-level equivalent.
- Veh et al. (2019) "more than double the known GLOF count" for the Himalaya and identify the southern Himalaya as a hotspot. [P] A related PNAS paper by Veh and colleagues estimates a regional 100-year flood peak of about 15,600 m³/s (press release).
- Taylor et al. (2023) analysed 1,089 glacial lake basins and populations within 50 km; more than half of the exposed population lives in India, Pakistan, Peru and China. The lead author notes the approach overstates hazard because "most lake failures are not complete".
- [P] Maurer et al. (2019): ice-loss acceleration of about 2.4 times in the southern Himalaya and 1.2 times in the north (from a repository summary).
- Shrestha et al. (2023) link 6,906 deaths to GLOFs in High Mountain Asia, 906 of them attributable to 24 individual events, three times a previous assessment. Sources: 83 journal articles, 16 book chapters, 16 technical reports, 9 news articles and 3 social-media posts.
- Lützow et al. (2023) built their database from 769 sources across nine glaciated regions; 26% of events are in north-west North America and 19% in Iceland; it more than doubles the earlier global catalogue of Carrivick and Tweed (2016).
- [P] Zhang et al. (2023, Nature Communications): proglacial lakes drove 2018–2022 lake change, and GLOF frequency has risen since 1980. Press materials cite about 190,000 people, 55,808 buildings, 105 hydropower projects, 5,005 km of roads and 4,038 bridges exposed across the Third Pole; these numbers were not checked in the paper.
- Emmer et al. (2022) analysed 594 GLOF studies from 2017–2021 with researchers from 17 countries, and recommend trigger-focused hazard assessment and back-calculation of past events.
- [P] Sattar et al. (2025): a slope failure of about 14.7 million m³ of frozen sediment into South Lhonak Lake released about 50 million m³ of water, which eroded about 270 million m³ of sediment; 55 dead and 74 missing; the 1,200 MW Teesta-III dam destroyed; about 25,900 buildings damaged (figures from press summaries of the paper).
- GAPHAZ (2017): moraine dams can be up to 100 m high, and some moraine-dammed lakes hold up to 100 million m³ with depths over 200 m (citing Cook and Quincey, 2015). The 2013 Kedarnath disaster followed the overtopping and breach of a small lake at the Chorabari glacier margin after days of extreme rain.

### A10. Machine learning and lake-mapping literature

- [P] Kahn et al. (2026, arXiv 2608.12422) used 589 dated outbursts from the HMA GLOF database, several thousand landslides, radar deformation and satellite-derived antecedent weather, with spatial cross-validation that withholds whole map tiles and matches each event against "similar but unfailed sites".
- [P] Their terrain susceptibility scores look "near 0.9" naively but fall to 0.76, 0.71 and 0.54 against matched sites; the burst signal reaches 0.89 in Nepal alone. Timing from antecedent weather scores ROC 0.73 (large bursts), 0.83 (landslides) and 0.82 (small floods).
- [P] Five deep-learning models did not beat a gradient-boosted baseline; for lake hazards a three-rule decision tree on ruggedness and monsoon rainfall reproduced the baseline. The authors call their watchlist "a prioritisation aid, not a prediction".
- Glacial Lake Observatory methods (Rawlins et al., 2026): DeepLabV3 with a ResNet-50 backbone, trained in ArcGIS Pro, with separate Sentinel-1 and Sentinel-2 models. Training labels came from manually digitised 2020 outlines (Zhang et al., 2024a, and Kumar et al., 2025, as cited).
- GLO inputs: Sentinel-2 Level-1C imagery from May to November with Cloud Score+ masking at 0.6; Sentinel-1 VV mosaics for 1 July to 30 August with terrain normalisation and radar shadow and layover masks; analysis area 59,602 km² within 10 km of RGI 7.0 glaciers.
- GLO outputs: 18,129 Sentinel-1 outlines (2,967 lakes) and 22,294 Sentinel-2 outlines (4,150 lakes); about 61% of lakes in the Koshi basin; F1 0.80–0.92; lakes classed glacier-fed or not through an AW3D30 flow network.
- [P] From summarised parts of the GLO paper: U-Net and SAM-LoRA were tested and not used; Sentinel-2 reaches F1 of at least 0.85 above about 0.028 km² and Sentinel-1 above about 0.084 km²; inter-annotator F1 was 0.95; the error model has the form error % = 4.88 × A^−0.463 (sign of the exponent to verify).
- [P] Leads not yet reviewed: a Bayesian-informed deep-learning GLOF study for the Hindu Kush–Karakoram–Himalaya; a WOA-SVC hybrid model for GLOF debris-flow susceptibility; a Hugging Face "Glacial-Lakes" repository reporting a SwinV2-CNN U-Net as its best model.

### A11. Platform and data-access facts

- Google Earth Engine noncommercial tiers (from 27 April 2026): Community 150 EECU-hours a month; Contributor 1,000 (billing account required, no charge); Partner 100,000 by application, for climate mitigation, adaptation or conservation work. Status must be re-verified yearly; splitting Partner applications across projects counts as "quota farming"; a project that runs out continues in a restricted mode until the monthly reset.
- Mapbox: the pricing page lists up to 50,000 monthly web map loads free, then USD 5.00 per 1,000 for 50,001–100,000 loads; since GL JS v2, each Map initialisation is one load. A signup page lists 5,000 for an unclear tier; confirm on the live page.
- Mapbox tokens: public (`pk`), secret (`sk`) and temporary (`tk`, up to one hour). A URL-restricted token returns 403 from other origins, and the default public token cannot be restricted.
- react-map-gl 8.1.1 was the latest version listed on jsDelivr when checked; v8 supports Mapbox GL JS's official types.
- Sentinel-1D launched on 4 November 2025 on Ariane 6 to replace Sentinel-1A, flying with Sentinel-1C (launched December 2024).
- NISAR: 25 pre-calibration sample products on 23 January 2026; beta products in February 2026; provisional L-band products on 20 July 2026 for data acquired from 17 June 2026; the full first-year record is expected by the end of 2026. Access: ASF Vertex, Earthdata Search, ASF SearchAPI and the `asf_search` package.
- Copernicus DEM: TanDEM-X acquisitions 2011–2015 with older DEMs filling gaps; a surface model; free licence with attribution; under 6 m absolute vertical accuracy (90%).
- HMA 8 m DEMs: 28 January 2002 to 24 November 2016, from GeoEye-1, QuickBird-2 and WorldView-1, -2 and -3; 1,852 granules made with the NASA Ames Stereo Pipeline; a mosaic product has DOI 10.5067/KXOVQ9L172S2.
- FABDEM's licence is listed inconsistently (CC BY-NC-SA 4.0 in the Earth Engine community catalogue; a non-commercial government licence on a mirror); commercial users are told to contact Fathom.
- GHSL GHS-BUILT-S R2023A: 1975–2030 in five-year epochs at 100 m, with a 2018 epoch from Sentinel-2; CC BY 4.0.

### A12. Governance and fieldwork

- [P] Nepal's Individual Privacy Act 2075 (2018) sits alongside the Individual Privacy Regulation 2077 (2020). Secondary sources say it requires consent without defining it, has a research exception for information given voluntarily with consent (Section 23(2)), and has no dedicated data-protection authority. Confirm against the official text and with counsel.
- [P] Drone rules: CAAN requirements plus the Ministry of Home Affairs Drone Operation Procedure (2019). Guides describe District Administration Office approval for drones under 2 kg and park-authority permission in protected areas; a September 2025 Kathmandu Post report describes conflicting directives.
- Social research on Tsho Rolpa: Sherry and Curtis (2017) studied a Rolwaling Sherpa community (53 interviews, per an abstract summary); Sherry, Curtis, Mendham and Toman (2018, Global Environmental Change 52, 190–200) extend the work to place attachment in the same valley.

## Appendix B. Open verification items

| Item | Status | Next step |
| --- | --- | --- |
| Dahal and Hagelman (2011), Tsho Rolpa risk perception | Not found in searches; not cited | Check Environmental Hazards volume 10, or the authors' profiles |
| Sattar et al. (2021), Lower Barun peak discharge and arrival times | Full text not accessed (publisher redirect; ICIMOD copy over 10 MB) | Download the ICIMOD PDF manually |
| Tsho Rolpa volume from the 2009 and 2019 surveys | Not confirmed at source | Request DHM or ICIMOD survey reports and the NERC dataset |
| Licence of the 2019 Tsho Rolpa NERC dataset | Not confirmed | Open the NERC EDS record |
| FABDEM licence | Conflicting listings | Check the official download page |
| Final toll and mechanism of the 2026 Rasuwa disaster | No final NDRRMA figure found; mechanism under investigation | Track NDRRMA releases and the ICIMOD synthesis |
| Zhang et al. (2023) exposure figures | Press figures only | Read the paper |
| Mapbox free tier (50,000 against 5,000) | Pages conflict | Check the live pricing page |
| Earth Engine commercial pricing | Not found | Check Google Cloud pricing |
| Global Energy Monitor hydropower tracker licence | Not found | Check the tracker's terms |
| Imja lowering depth (3.4 m against 4 m) | ICIMOD 2020 table and text differ | Use 3.4 m, as in the text and UNDP sources |
| Rolwaling inside the Gaurishankar Conservation Area; research permits | Assumed | Confirm with NTNC and DNPWC |
| Road access along the Tama Koshi corridor | Assumed | Confirm before field planning |
| HESS discussion paper hess-2023-260 | Final publication status unknown | Check HESS |
| Upper Tamakoshi exposure to a Tsho Rolpa outburst | Only a news report and a developer claim | Request the project's GLOF study |

## Appendix C. How the research was done

- Searches and page reads ran on 2–3 December 2026. Peer-reviewed papers were preferred; news and agency pages were used only for recent events and operational status, and are tagged [P].
- Full text was extracted from three PDFs: GAPHAZ (2017), ICIMOD (2011) and Bajracharya et al. (2020).
- Some publisher pages (Nature, Elsevier) blocked automated reading; for those papers the abstract came from an indexing service (IDEAS/RePEc, ADS) or the publisher's open landing page.
- No satellite imagery was processed and no new measurements were made. Every figure in this file comes from a cited source.
