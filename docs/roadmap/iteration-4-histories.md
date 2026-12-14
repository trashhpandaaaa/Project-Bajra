# Iteration 4: Histories, change and Gate C

| | |
| --- | --- |
| Dates | Monday 8 to Sunday 21 February 2027 (weeks 6–7) |
| Gate C and demo | Friday 19 February |
| Status | Not started |
| Master-brief milestones | M4 Historical lake intelligence; M6 Experimental susceptibility |
| Course objectives | SO3, SO4, SO5 |

## Goal

By the end of this iteration the project has:

- per-scene area histories of Tsho Rolpa and Imja Tsho from 1988 to 2026, each area with its uncertainty, confidence score and condition flags;
- trends and change points, tested against published area series and documented drainage events;
- the Gate C decision.

If Gate A needed its contingency, the contingency takes the first three days of this iteration, and the stretch items are dropped.

## Settle first

- **QA thresholds:** the confidence below which an observation goes to review (SCIENTIFIC_METHODS §5.9).
- **Epochs:** how they are defined, and the formula for propagating uncertainty (SCIENTIFIC_METHODS §6.2).
- **Autocorrelation:** the correction for the Mann–Kendall test, either a variance correction or a block bootstrap (SCIENTIFIC_METHODS §6.3).
- **PELT settings** (SCIENTIFIC_METHODS §6.4):
  - the cost function;
  - how the penalty is chosen on lakes without events;
  - the minimum segment length;
  - which series it runs on.
- **Sudden-loss rule:** what "combined uncertainty" and "high confidence" mean (SCIENTIFIC_METHODS §6.5).

## Tasks

### DE and ML

- [ ] Run the frozen detector over every usable scene from 1988 to 2026 for:
  - Tsho Rolpa and Imja Tsho;
  - the event lakes;
  - the no-event lakes used for the false-flag rate.

  Runs pick up only new scenes, so repeating them is safe.
- [ ] QA rules give each observation its first status. Low-confidence observations go to `needs_review` (SCIENTIFIC_METHODS §5.9).
- [ ] A review page in the dashboard:
  - a reviewer accepts or rejects each queued observation;
  - the status and the reviewer code are stored;
  - only reviewed observations can be published.
- [ ] Comparison with the GLO outlines for 2017–2024 (D-17).

### AN

- [ ] Reference observations: the clearest high-confidence scene each year between mid-September and mid-November (RR §6; PP §3.4). Every other usable scene is kept as a flagged observation.
- [ ] Change between epochs, with propagated uncertainty.
- [ ] Trend tests on the reference observations (PP §3.5.2):
  - the Theil–Sen slope with its 95% interval;
  - the Mann–Kendall test, with the autocorrelation check;
  - the full series as a sensitivity analysis.
- [ ] Change points with PELT.
- [ ] The sudden-loss rule (SCIENTIFIC_METHODS §6.5):
  - a fall in area between two consecutive high-confidence observations that is larger than their combined uncertainty is flagged;
  - a flag goes to manual review and never becomes an alert.
- [ ] Agreement with published areas, relative to combined uncertainty (VALIDATION_PLAN §4.1):
  - Tsho Rolpa 1959–2021 (Kayastha and Maskey, 2024);
  - Imja Tsho 1956–2017 (Haritashya et al., 2018).
- [ ] H2 (VALIDATION_PLAN §4.3; D-09):
  - recall of each documented drainage in the first clear scene after it;
  - false flags per ten lake-years on lakes with no reported event.
- [ ] The 2000 Tsho Rolpa and 2016 Imja lowerings, reported as D-09 decides.

### SI

- [ ] SHAP values (TreeSHAP for the tree models) and each model's area of applicability (SCIENTIFIC_METHODS §7.8).
- [ ] Metrics for each model:
  - PR curves, and PR-AUC with intervals from 1,000 bootstrap resamples;
  - precision and recall in the top k lakes;
  - Brier score and calibration.
- [ ] Gate C: compare the results with `prereg-v1`, and record the decision in the results register. If no model passes, write up the negative result for the Research Lab.

### SI and ML: dashboard

- [ ] Lake Profile:
  - the area history with its uncertainty band;
  - reference and flagged observations drawn differently;
  - trend and change-point results;
  - known events.
- [ ] Map page: outlines by date, with a timeline slider.
- [ ] Research Lab:
  - evidence for Gate A and Gate C;
  - errors by condition and by sensor;
  - confusion matrices and PR curves;
  - SHAP plots;
  - limitations.

## Stretch items

Start these only if Gate A was decided on time and the core tasks above are on schedule. Each one meets the definition of done or waits for Track 2.

- [ ] **Showcase UI:** a before/after image swipe (1988 Landsat against 2026 Sentinel-2), and a 3D terrain view for display only. No measurement reads its terrain (PP NFR-03).
- [ ] **Living monitor:** a `bajra update` command, run weekly by GitHub Actions under an Earth Engine service account. It puts new scenes into the review queue and never publishes on its own.
- [ ] **Startup readiness:** a `SceneSource` for an open STAC catalogue of Sentinel-2 imagery that passes the same golden tests as the Earth Engine source.

## Exit criteria

- [ ] Per-scene histories from 1988 to 2026 exist for Tsho Rolpa and Imja Tsho, and only reviewed observations are published (CP SO3).
- [ ] Trend, change-point, published-area and H2 results are in the results register (CP SO4).
- [ ] Gate C is decided and recorded, whether positive or negative (CP SO5).
- [ ] Every value the dashboard shows has an information class and provenance.

The project documents plan Gate C for 30 July 2027 (RR §16). Track 1 decides it earlier, and for the expert-emulation design only. The event-based design (H3b) stays in Track 2.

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
