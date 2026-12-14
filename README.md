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

The two specs cite RR and PP by line number. Do not add or remove lines in those two files without updating the citations.

### Not yet in the repository

The specs refer to three documents that do not exist here yet:

- `MASTER_BRIEF.md`: the master development instruction
- `DATA_POLICY.md`: binding rules on information classes and provenance
- `DECISIONS.md`: where disagreements between RR, PP and the master brief are resolved

Iteration 0 of the roadmap adds all three to `docs/`.

## Code layout

Code folders will be created when development starts, following section 15 of the research report: `apps/api`, `apps/web`, `packages/glofcore`, `pipelines`, `notebooks`, `data`, `research` and `infra`. The roadmap proposes one addition for the course build: `apps/dashboard`, for the Streamlit app (Iteration 1).

