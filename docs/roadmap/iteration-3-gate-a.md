# Iteration 3: Gate A

| | |
| --- | --- |
| Dates | Monday 1 to Sunday 7 February 2027 (week 5) |
| Model freeze | Wednesday 3 February (tag `model-freeze-a`) |
| Test lakes scored | Thursday 4 February |
| Gate A meeting | Friday 5 February |
| Status | Not started |
| Master-brief milestone | M3 Reference dataset and ML (second half) |
| Course objectives | SO2, SO5 |

## Goal

Decide, by the rule registered in `prereg-v1`, which detector will build the lake histories. Passing and failing are both valid outcomes. What matters is that the decision follows the registered rule and is recorded with its evidence.

## Settle first

- How class probability and clear-sky fraction combine into the confidence score (SCIENTIFIC_METHODS §5.8).

## Tasks

### ML

- [ ] XGBoost, evaluated on the same folds as the Random Forest (D-06).
- [ ] Area uncertainty: the half-pixel boundary term, plus the change in area between probability thresholds 0.4 and 0.6 (CP §9.3; D-08).
- [ ] A confidence score from class probability and the clear-sky fraction of the lake buffer.
- [ ] Choose the detector by the registered rule, using training-lake results only. Then tag `model-freeze-a`.
- [ ] Score Tsho Rolpa and Imja Tsho once with the frozen model, and generate the gate report with a script.
- [ ] Interval coverage (how often the reference area falls inside the stated interval) and the confidence check (whether low-confidence observations have larger errors) (VALIDATION_PLAN §3.3).
- [ ] Model card v1, in `docs/model-cards/`.

### AN

- [ ] H1a: a paired Wilcoxon signed-rank test on per-lake median IoU, Random Forest against Otsu, with a bootstrap interval for the difference (VALIDATION_PLAN §3.8).
- [ ] H1b: a mixed-effects model of absolute area error, with condition as a fixed effect and lake as a random effect (VALIDATION_PLAN §3.8).

### SI

- [ ] Susceptibility models: Random Forest and XGBoost alongside logistic regression (D-12), with class weights and the sub-basin folds (D-13).
- [ ] A gate report page in the Research Lab.

### DE

- [ ] Finish the full chip stacks for Tsho Rolpa, Imja Tsho and the event lakes, so that Iteration 4 can start with inference.

## Gate A meeting

- [ ] Compare the results with `prereg-v1`. The gate (VALIDATION_PLAN §3.6) asks for:
  - median IoU of at least 0.85;
  - median absolute area error of at most 5% (D-04);
  - measured on clear post-monsoon scenes of lakes larger than 0.1 km², under leave-one-lake-out validation.
- [ ] Record the decision in the results register (VALIDATION_PLAN §10), with its evidence: evaluation report, dataset version, model version and code commit.
- [ ] Record whether the condition for trying a U-Net holds: the Random Forest misses the bar on ice or shadow cases, and several hundred annotated chips exist (VALIDATION_PLAN §3.7). This feeds into Track 2.
- [ ] If the gate is missed, run the pre-agreed contingency, limited to three working days (Monday 8 to Wednesday 10 February). See PP Table 7.2 and CP §7.3.
  - Either revise the features or labels and retrain once, or restrict the histories to clear observations.
  - Report the shortfall as a finding.
  - The first gate result stays on record, and any revised model is reported as post hoc.

## Exit criteria

- [ ] Gate A is decided and recorded.
- [ ] The detector is frozen, and model card v1 is published.
- [ ] H1a and H1b results are recorded in the results register.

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
