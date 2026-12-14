# Project Bajra

Machine learning for uncertainty-aware glacial lake mapping and GLOF susceptibility analysis in Nepal. Pilot lake: Tsho Rolpa. Benchmark lake: Imja Tsho.

Project Bajra is not an early-warning system and does not forecast outbursts; outburst warning in Nepal is the responsibility of the Department of Hydrology and Meteorology (DHM).

The project was called GLOFGuard until December 2026. Older documents and links may still use that name.

## Status

Pre-development (Milestone 0). Nothing has been implemented or validated yet. Every performance figure in these documents is a target, not a result.

The build plan is in the [roadmap](docs/roadmap/README.md). Iteration 0 (setup and decisions) runs from 15 December 2026 to 3 January 2027, the 8-week course build from 4 January to 28 February 2027, and the platform from March to October 2027.

## Documents

| File | What it is |
| --- | --- |
| [docs/reports/phase1-research-report.md](docs/reports/phase1-research-report.md) | Phase 1 research and technical feasibility report, 2 December 2026. Cited in the specs as RR. |
| [docs/proposals/academic-proposal.md](docs/proposals/academic-proposal.md) | Formal academic project proposal, draft for supervisor review. Cited in the specs as PP. |
| [docs/proposals/dsml-course-proposal.docx](docs/proposals/dsml-course-proposal.docx) | Data Science and Machine Learning course proposal: 8-week build, 4 students, desk-based with no lake visits. Its working copy is a [Claude Doc](https://claude.ai/artifact/8wXcPKSiEVDPL4LpfCTXNT); edit there first. |
| [docs/SCIENTIFIC_METHODS.md](docs/SCIENTIFIC_METHODS.md) | Methods for Modules A–E, compiled from RR, PP and the master brief. |
| [docs/VALIDATION_PLAN.md](docs/VALIDATION_PLAN.md) | Research hypotheses, validation designs, gates and acceptance criteria. |
| [docs/roadmap/README.md](docs/roadmap/README.md) | The build planned as iterations: the 8-week course build (Track 1) and the platform (Track 2), with tasks, exit criteria and review logs. |
| [docs/MASTER_BRIEF.md](docs/MASTER_BRIEF.md) | Master development instruction for the build. Cited in the specs as MB. Its prose says "Project Bajra" where the original said "GLOFGuard" (the file names it mentions are unchanged); nothing else was edited. |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Decisions D-01 to D-21, which settle disagreements between RR, PP, the master brief and the course proposal. Draft for team sign-off on Wednesday 30 December 2026. |
| [docs/DATA_POLICY.md](docs/DATA_POLICY.md) | Binding rules on information classes, provenance, licences and wording. Draft for the same sign-off. |
| [docs/PREREGISTRATION.md](docs/PREREGISTRATION.md) | Gate rules, hypotheses and tests, fixed before any test data is seen. Tagged `prereg-v1` once signed off. |
| [research/protocols/annotation-guideline-v0.1.md](research/protocols/annotation-guideline-v0.1.md) | How to outline lakes for the reference set. Piloted in Iteration 1. |
| [data/README.md](data/README.md) | Record of downloaded source data: versions, licences and checksums. The files themselves are not in Git. |
| [research/lakes/README.md](research/lakes/README.md) | Draft lake list: the test, event and excluded lakes, and training candidates picked from GLO by a fixed rule. Draft for the same sign-off. |
| [data/reference/published_lake_areas.csv](data/reference/published_lake_areas.csv) | Published areas of Tsho Rolpa and Imja Tsho, each with its source and the sentence it comes from (described in [data/README.md](data/README.md)). |

The specs and the Iteration 0 documents cite RR, PP and the master brief by line number. Do not add or remove lines in those three files without updating the citations.

## Code layout

Code folders will be created when development starts, following section 15 of the research report: `apps/api`, `apps/web`, `packages/glofcore`, `pipelines`, `notebooks`, `data`, `research` and `infra`. The roadmap proposes one addition for the course build: `apps/dashboard`, for the Streamlit app (Iteration 1).

