# Iteration 0: Setup and decisions

| | |
| --- | --- |
| Dates | Tuesday 15 December 2026 to Sunday 3 January 2027 |
| Sign-off meeting | Wednesday 30 December 2026 |
| Status | In progress. Drafts are ready for the team to review (14 December 2026) |
| Track | 1 (course build) |

## Goal

By Monday 4 January, every decision, account and protocol that week 1 depends on is in place, so that all four members can start coding that day. No code is written in this iteration. The master brief asks that implementation wait until the research and architecture have been reviewed, and this iteration is where that review ends.

The iteration falls over the holidays, so members can do most tasks separately. Only the sign-off needs everyone together.

## Where things stand (14 December 2026)

The drafts are on the branch `iteration-0-drafts`. No box below is ticked until the team has reviewed the work.

| Task | State | Still to do, and by whom |
| --- | --- | --- |
| `DECISIONS.md` | Drafted: D-01 to D-21, all "Proposed", and the items deferred to Track 2 | Everyone reads it before the sign-off. The supervisor agrees D-01 |
| `MASTER_BRIEF.md` | Saved word for word, with the project's new name. All 109 MB citations in the specs fall inside the section they name | Nothing |
| `DATA_POLICY.md` | Drafted. Licences recorded for GLO, the HMA database, ICIMOD's 2020 datasets and the published areas | Everyone reads it |
| `PREREGISTRATION.md` | Drafted, not tagged | ML records the lake list's commit, then tags `prereg-v1` after the sign-off |
| Earth Engine | Not started | Each member registers and runs a test query |
| Tools | Not started | Each member installs Git, uv, Python 3.12, VS Code and QGIS LTR |
| GitHub access and branch protection | Not started | SI |
| Shared drive for chips | Not started | DE |
| Lake list | Drafted in [research/lakes/](../../research/lakes/README.md): the test, event and excluded lakes, 16 training candidates and 8 reserves | AN checks the candidates on imagery, keeps at least 10, and settles the Thame and Chokarma Tsho questions (its README lists the steps) |
| GLO, HMA GLOF database | Downloaded and recorded in [data/README.md](../../data/README.md) | Nothing |
| RGI 7.0 | Not downloaded: NSIDC needs a NASA Earthdata login | DE creates a login and downloads it |
| ICIMOD 2020 outlines | Two records found, both CC BY 4.0. Their DOWNLOAD button runs in the browser, so the files could not be fetched automatically | SI downloads both through the button and records them in `data/README.md` |
| Published area series | Typed into [data/reference/published_lake_areas.csv](../../data/reference/published_lake_areas.csv): 18 values, each checked against its source | AN reviews the rows marked "class to confirm" |
| Annotation guideline v0.1 | Drafted | Optional: ask a DHM or ICIMOD glaciologist to review it |
| Team agreement | Not started | At the sign-off meeting |

## Sign-off meeting (Wednesday 30 December 2026)

Proposed agenda:

1. **Decisions.** Go through D-01 to D-21 in `DECISIONS.md`. For each one, accept or change it, then record who agreed and the date.
2. **Data policy.** Accept `DATA_POLICY.md` or list the changes.
3. **Lake list.** AN presents the checked list. The team accepts it, and the commit that holds it is recorded in `PREREGISTRATION.md` §3.1.
4. **Preregistration.** Accept `PREREGISTRATION.md`.
5. **Exit criteria.** Check each one below. Anything missing gets an owner and a date before Monday 4 January.
6. **Team agreement.** Demo time, pull-request rules, where blockers are raised, and each member's weekly hours.
7. **Merge and tag.** Open a pull request from `iteration-0-drafts` to `main`, review it and merge it. Then ML tags the merge commit `prereg-v1` and pushes the tag, so that the tag sits on `main`.

## Tasks

### Decisions (everyone; AN keeps the list)

- [ ] Create `docs/DECISIONS.md`. For each decision, record the question, the options and where each comes from, the choice, who agreed and the date.
- [ ] Settle decisions D-01 to D-18 (see "Decisions to settle" below), and D-19 to D-21, which came up while drafting the preregistration and the guideline ([DECISIONS.md](../DECISIONS.md)). D-01 also needs the supervisor's agreement.
- [ ] Record the items under "Deferred to Track 2" as deferred, so they are not lost.

### Missing documents

- [ ] Save the master brief word for word as `docs/MASTER_BRIEF.md`. The specs cite it by line number, so keep its original line breaks. Spot-check a few citations: lines 406–516 (MB §9) should hold milestones M0–M7, and lines 605–614 (MB §12) the rule to stop after Milestone 0 and wait for approval.
- [ ] (SI) Draft `docs/DATA_POLICY.md`, covering:
  - the seven information classes (SCIENTIFIC_METHODS §3);
  - the provenance fields every result must carry;
  - the licence of each source (RR §19.2);
  - the risk vocabulary (RR "Risk vocabulary"; SCIENTIFIC_METHODS §1.5);
  - wording rules, with allowed and banned phrases;
  - the rule that demo data never mix with other classes.
- [ ] (ML) Write `docs/PREREGISTRATION.md`. For each of Gate A, H1a, H1b, H2, Gate C and H3a, give:
  - the test lakes or folds;
  - the metric and threshold;
  - the statistical test, significance level and number of bootstrap replicates;
  - what happens if the gate is missed;
  - the script that will compute the result.
- [ ] Commit `PREREGISTRATION.md`, tag the commit `prereg-v1` and push the tag. Optional: register the document on OSF for a public timestamp.

### Accounts and tools

- [ ] (each member) Register a noncommercial Earth Engine Cloud project, or join a shared one, and run a test query from your own laptop. Confirm that the project qualifies as noncommercial (PP Appendix A #13).
- [ ] (each member) Install Git, uv, Python 3.12, VS Code and the long-term-release version of QGIS.
- [ ] (SI) Give all four members access to the GitHub repository. Protect `main` so that changes arrive only through pull requests with one review. Add "CI must pass" once CI exists in Iteration 1.
- [ ] (DE) Set up a shared drive for cached image chips. Files there are checked against their recorded checksums before use.

### Lakes and reference data

- [ ] (AN) Choose the lakes: Tsho Rolpa and Imja Tsho, plus at least 10 GLO lakes that cover shaded valleys, frequently frozen lakes, turbid proglacial lakes and small lakes (CP §8.2; PP §3.2).
  - Record each lake's ICIMOD and GLO identifiers, its basin, and its role (test, training or event lake).
  - Fix the test lakes now: CP §9.4 names Tsho Rolpa and Imja Tsho.
- [ ] (DE) Download the GLO outlines (Zenodo, CC BY 4.0), the HMA GLOF database (Zenodo) and RGI 7.0 (NSIDC). Record the licence, version and access date of each.
- [ ] (SI) Confirm whether ICIMOD's 2020 lake outlines can be downloaded. If they cannot, use GLO outlines (CP §8). GLO has no ICIMOD ID field, so match its lakes to ICIMOD's by location, not by ID as CP §8 says ([data/README.md](../../data/README.md)).
- [ ] (AN) Digitise the published area series into CSV, with their sources: Tsho Rolpa 1959–2021 (Kayastha and Maskey, 2024) and Imja Tsho 1956–2017 (Haritashya et al., 2018).

### Annotation protocol

- [ ] (AN) Write annotation guideline v0.1. It covers:
  - what counts as lake water;
  - how to draw ice-covered parts, shadowed shores, turbid water and cloud edges;
  - the smallest area to map (SCIENTIFIC_METHODS §5.10 leaves this open);
  - the condition flags: clear, shadow, ice, turbid, cloud edge;
  - the QGIS project and file naming;
  - the rule that annotators never see model output.
- [ ] (optional) Ask one DHM or ICIMOD glaciologist to review the guideline (RR §21, "Next 30 days").

### Team agreement

- [ ] Agree on:
  - the time of the Friday demo;
  - the pull-request rules;
  - where blockers are raised;
  - the hours each member can give each week.

## Decisions to settle

In the table:

- "CP position" is what the course proposal already says. Adopting it keeps Track 1 consistent with the submitted proposal.
- "Suggestion" is a proposal for the team to accept or change.
- "SM n" and "VP n" mean item n in the appendix lists of discrepancies in SCIENTIFIC_METHODS and VALIDATION_PLAN. Together those two appendices list 26 points, some of them the same point twice.
- "New" marks a point that neither list includes.

| ID | Question | What the documents say | CP position or suggestion | Reference |
| --- | --- | --- | --- | --- |
| D-01 | Scope and milestone order | RR, PP and MB plan a 10-month platform, and MB works through milestones M0–M7 in order. CP plans an 8-week course build. | Track 1 follows CP and starts at MB milestone M2 (the science pipeline); M0 and M1 (the web platform) move to Track 2. Needs the supervisor's agreement (PP §7.3). | New |
| D-02 | Pilot lake, given no fieldwork | RR §5.2: the choice "turns on whether original field data is truly required"; when 10 points of weight are moved, Imja leads 4.35 to 4.15. PP Appendix A #5: without fieldwork, Imja becomes the pilot. | CP keeps Tsho Rolpa as pilot and Imja Tsho as benchmark. Both lakes get the same processing in Track 1, so the label changes how the work is framed, not the work itself. | New |
| D-03 | RQ1 lake set | RR and MB include Lower Barun; PP does not. | CP: Tsho Rolpa and Imja Tsho. Lower Barun moves to Track 2. | SM 2; VP 1 |
| D-04 | Gate A area-error statistic | PP: median absolute error. RR and MB do not say. | CP defines area error as an absolute value (CP §9.5), so the statistic is the median absolute error. | VP 6 |
| D-05 | How fixed test lakes fit with leave-one-lake-out validation | Not specified (VALIDATION_PLAN §3.1). | CP §9.4: leave-one-lake-out with inner folds grouped by lake; Tsho Rolpa and Imja labels used only for testing. Suggestion: choose and tune models on the training lakes only, freeze, then score each test lake once with the frozen model. Decide Gate A on the pooled held-out results of all lakes, and also report the two test lakes on their own. | VALIDATION_PLAN §3.1 |
| D-06 | Lake detection (Task A) models | RR, PP and MB: threshold baselines and a Random Forest, with a U-Net only later. | CP adds XGBoost as a comparison (CP §4.2, SO2; CP Table 5). | New |
| D-07 | NDSI as a feature | RR includes it; PP leaves it out. | CP §8.2 includes it. | SM 3 |
| D-08 | Classifier term of the area uncertainty | RR: "classifier disagreement", not defined. PP: the change in area between probability thresholds 0.4 and 0.6. | CP §9.3: the 0.4–0.6 sweep, added to the half-pixel boundary term. | SM 4 |
| D-09 | Drainage events and positive controls | RR and PP: Langmale 2017, Ngole 2024, and Purepu 2023 and 2025; the 2000 Tsho Rolpa and 2016 Imja lowerings serve as controls (RR) or as a sensitivity test (PP). | CP §9.4: Langmale 2017 and Ngole 2024. Suggestion: add Purepu only if usable scenes exist before and after each event, and report the lowerings as a sensitivity test. | SM 5; VP 7 |
| D-10 | May event lakes also be training lakes? | Not specified. | Suggestion: no. Keeping event lakes out of training keeps the H2 test clean. | New |
| D-11 | Susceptibility label | RR: ICIMOD's ranks, 47 of 3,624 lakes (1.3%). PP: ranked or not, with negatives limited to lakes that ICIMOD screened (about 2% positives). | CP §8.2: 47 positives among 3,624 lakes; prevalence baseline PR-AUC about 0.013 (CP Table 6). | SM 6 |
| D-12 | Susceptibility models and Gate C | RR and PP: prevalence and rule baselines, logistic regression, a shallow decision tree, Random Forest and XGBoost; their Gate C wordings differ. MB leaves out the two baselines. | CP: logistic regression, Random Forest and XGBoost, plus the prevalence baseline. The best model must beat logistic regression and the prevalence baseline with non-overlapping 95% intervals (CP Table 6). | SM 7, 9; VP 8 |
| D-13 | Susceptibility validation folds | RR and MB: leave out one basin at a time. PP: sub-basins or spatial blocks, because 42 of the 47 ranked lakes are in the Koshi basin. | CP §9.4: five folds blocked by river sub-basin, class weights, and 1,000 bootstrap resamples. | SM 8; VP 2 |
| D-14 | Where susceptibility results appear in Track 1 | RR: the Risk page. PP: the Assessments view. MB: a separate experimental research module. | Suggestion: the Research Lab page only, whatever Gate C decides. CP §13 says no lake will be publicly labelled dangerous on the basis of this project alone. | SM 10 |
| D-15 | Significance level, correction for multiple tests, and number of replicates | Not specified (VALIDATION_PLAN §1). | CP uses 1,000 bootstrap resamples and 95% intervals. Suggestion: α = 0.05, two-sided, with a Holm correction across the registered hypothesis tests. | VALIDATION_PLAN §1 |
| D-16 | How an observation's condition is assigned for reporting | Not specified: annotator flag or automatic QA metric (VALIDATION_PLAN §3.4). | Suggestion: the annotators' flags for reference data; QA fractions for every other scene. | VALIDATION_PLAN §3.4 |
| D-17 | Comparison with GLO | Not specified: how per-scene results are matched to GLO's annual outlines, or which metric is used (VALIDATION_PLAN §3.5). | Suggestion: compare each GLO annual outline with that year's reference observation (mid-September to mid-November), and report IoU and area difference with no pass mark. | VALIDATION_PLAN §3.5 |
| D-18 | Licences | RR §18: outlines under CC BY 4.0 with Copernicus attribution; data derived from OpenStreetMap under ODbL. PP Appendix A #14: the college's intellectual-property policy decides. | Suggestion: an OSI-approved code licence (Apache-2.0 or MIT), chosen once the college policy is checked. | PP Appendix A #14 |

### Deferred to Track 2

Record these in `DECISIONS.md` as deferred:

- Module D scheduling (SM 11).
- Published scenario sources (SM 12).
- Exposure epochs, GHSL and the RQ4/H4 period (SM 13; VP 4).
- HAND screening scope (SM 14).
- The survey's research question and the aggregation level of its results (SM 15, 16; VP 10).
- The H3b metric for the event-based design (VP 3).
- The RQ5 outcome (VP 5).
- Phase exit criteria and milestone naming (VP 9).

The risk vocabulary (SM 1) is not deferred. It is settled in `DATA_POLICY.md` in this iteration, because the dashboard's wording depends on it.

## Exit criteria

- [ ] All four members have signed off `docs/DECISIONS.md`, and the supervisor has agreed to D-01.
- [ ] `docs/MASTER_BRIEF.md` and `docs/DATA_POLICY.md` are committed.
- [ ] `docs/PREREGISTRATION.md` is committed and tagged `prereg-v1`.
- [ ] Every member has run an Earth Engine query from their own laptop.
- [ ] The lake list is committed, with identifiers, roles and the fixed test lakes.
- [ ] The reference datasets are downloaded, each with its licence, version and access date recorded.
- [ ] Annotation guideline v0.1 is ready for the week 1 pilot.

## Review log

Fill this in at the review.

| Item | Notes |
| --- | --- |
| Review date | |
| Shipped | |
| Slipped, and why | |
| Changes to the results register | |
| Decisions taken (link to `DECISIONS.md`) | |
| Changes to the next iteration | |
