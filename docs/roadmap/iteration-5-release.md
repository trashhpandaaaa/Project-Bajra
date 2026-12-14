# Iteration 5: Release v1.0

| | |
| --- | --- |
| Dates | Monday 22 to Sunday 28 February 2027 (week 8) |
| Code freeze | Wednesday 24 February |
| Release and course submission | Friday 26 February |
| Status | Not started |
| Course objectives | All, plus the final report and presentation |

## Goal

A release that someone outside the team could rebuild from a fresh clone. It is documented well enough to defend and is submitted for the course.

## Tasks

### Everyone

- [ ] The final report. Every number in it comes from a generated results file, and none is typed by hand.
- [ ] The presentation and a recorded demo.

### DE

- [ ] Reproducibility drill (PP NFR-02):
  - on a different member's laptop, clone the repository fresh;
  - run `make reproduce LAKE=imja_tsho`;
  - check that the regenerated history and Gate A report match the release by checksum.

### ML

- [ ] Final model cards for the detector and for the susceptibility models.
- [ ] A dataset card for the annotation set, giving lakes, lake-dates, conditions, guideline version, inter-annotator agreement and licence.

### AN

- [ ] A limitations page in plain language (CP §13; SCIENTIFIC_METHODS §11), linked from every dashboard page.
- [ ] A data dictionary for every table, in `docs/data-dictionary.md`.

### SI

- [ ] The wording test passes: there is no forecast or warning language, and every page shows the "not an early-warning system" banner (PP NFR-01).
- [ ] Accessibility pass: colour-blind-safe palettes, readable contrast, and keyboard use wherever Streamlit allows it (PP NFR-07).
- [ ] Downloads of the lake-area series as CSV and GeoJSON, with licence and citation text (PP FR-15).

### Release

- [ ] Ship any stretch item from Iteration 4 that meets the definition of done, and move the rest to Track 2.
- [ ] Write the CHANGELOG, then tag `v1.0`.
- [ ] Once the college's intellectual-property policy is confirmed (PP Appendix A #14), deposit the code release and the dataset on Zenodo with a DOI. Outlines go under CC BY 4.0, with Copernicus attribution (RR §18).
- [ ] Hold a retrospective on the whole course build:
  - fill in the review log;
  - decide what Track 2 keeps and what it changes;
  - plan Iteration 6 in detail in `track-2-platform.md`.

## Exit criteria

- [ ] The course submission is made on Friday 26 February.
- [ ] `v1.0` is tagged, and the reproducibility drill has passed.
- [ ] The results register is complete for every Track 1 item.
- [ ] The Track 2 plan is updated.

## Review log

Fill this in at the review.

| Item | Notes |
| --- | --- |
| Review date | |
| Shipped | |
| Slipped, and why | |
| Changes to the results register | |
| Decisions taken (link to `DECISIONS.md`) | |
| Changes to Track 2 | |
