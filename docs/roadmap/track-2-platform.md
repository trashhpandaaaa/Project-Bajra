# Track 2: Platform (Iterations 6–12)

| | |
| --- | --- |
| Dates | Monday 1 March to Friday 15 October 2027 (a guide only) |
| MVP demo | Friday 2 July 2027 (RR §16; PP §7.2) |
| Final demo and paper draft | Friday 15 October 2027 (RR §16; PP §7.2) |
| Status | Not started; planned in detail at the v1.0 retrospective |

Track 2 grows the Track 1 science core into the platform described in RR §12–15, PP Chapter 4 and the master brief. The platform has:

- a FastAPI service;
- a Next.js web app with a Mapbox 3D explorer;
- a PostGIS database;
- Docker Compose to run them together.

`glofcore`, the pipelines and the table schema carry over unchanged, and the Streamlit app stays on as the internal review console.

These iterations are deliberately planned in less detail than Track 1. Each one gets its own file, written in detail at the review of the iteration before it. The dates assume the team continues after the course. If it does not, the order of the iterations still holds and the dates move.

From Iteration 6, the master brief's process rules apply (MB §11–12; VALIDATION_PLAN §9):

- test each feature before moving on;
- fix failing tests before starting work that depends on them;
- once Milestone 0 is verified, stop, report, and wait for approval before starting the next milestone.

## Iteration 6: Platform foundation

**Dates:** 1–21 March 2027. **Master-brief milestone:** M0.

- Docker Compose with PostGIS, the API and the web app (RR §12, §15).
- Alembic migrations for the RR §13 schema, with a read-only database role for the API and a writer role for the pipelines (RR §13).
- A loader that moves the Track 1 GeoParquet tables into PostGIS unchanged.
- Health-check endpoints, logging, and settings read from environment variables.
- An OpenAPI schema with generated TypeScript types, API contract tests, a Playwright smoke test, and CI for all of it.

**Exit**, following the MB M0 acceptance criteria:

- Docker Compose starts the services.
- The frontend loads.
- The backend answers health checks and connects to PostGIS.
- Migrations work.
- Automated smoke tests pass.

Then stop for approval.

## Iteration 7: 3D Explorer

**Dates:** 22 March – 18 April 2027. **Master-brief milestone:** M1.

- Mapbox GL JS v3 with the Standard Satellite style and Terrain-DEM v1, through react-map-gl. Keep one map instance alive, because each map load is billed (RR §14.1).
- The ten interactions in RR §14.3.
- A layer panel showing each layer's information-class badge and source (PP FR-12).
- A 2D mode for weak graphics hardware, and reduced-motion support.
- A restricted public token for the production domains and a separate token for development (RR §14.6; PP NFR-05).
- The Survey Department's official boundary drawn over the basemap (PP Appendix A #17).

**Exit**, following MB M1:

- Real lake geometries load and display.
- Selecting a lake opens its profile.
- Layers can be toggled.
- No fabricated scientific values appear.
- The explorer is usable on a laptop with integrated graphics (PP NFR-04).

## Iteration 8: Lake Intelligence and Research Lab

**Dates:** 19 April – 16 May 2027. **Master-brief milestone:** M4 (platform views).

- Overview, Lake Profile and Research Lab views, served through the API (PP §4.1).
- A provenance link on every displayed value (PP FR-14), and downloads (PP FR-15).
- An API test that rejects any response mixing information classes (PP NFR-01).
- A target of Lake Profile responses within 2 seconds on the demonstration server (PP NFR-04).

**Exit:** a pipeline run appears in the interface with its provenance visible (RR §16, phase 6 exit criterion).

## Iteration 9: Exposure

**Dates:** 17 May – 13 June 2027. **Master-brief milestone:** M5.

- Published flood-scenario extents for Tsho Rolpa and Imja Tsho (RR §9; SCIENTIFIC_METHODS §9.1). Use the authors' GIS files where they can be obtained; otherwise digitise the extents from figures, with the positional error stated.
- Assets from OpenStreetMap (ODbL) and GHSL, and exposure counts inside each scenario footprint by epoch, for RQ4. Settle the deferred items SM 13 and VP 4 first.
- A "Simulated scenario, not a forecast" banner on every scenario view (PP FR-10).
- A field inventory of infrastructure only if fieldwork is ever approved (D-02).

**Exit:** exposure tables and map layers, each naming its model, scenario and source.

## Iteration 10: MVP hardening

**Dates:** 14 June – 2 July 2027. **Master-brief milestone:** part of M7.

- Security review: database roles, token restrictions, and secrets held only in environment variables (PP NFR-05).
- Performance review (PP NFR-04).
- An automated accessibility audit with a manual keyboard test (PP NFR-07).
- A clean-machine setup test on Windows, macOS and Linux (PP NFR-09).
- Deployment on one small virtual machine (RR §17).

**Exit:** all "Must" functional requirements pass their acceptance tests (PP §4.2), and the **MVP demo is held on Friday 2 July 2027**.

## Iteration 11: Living monitor

**Dates:** 5 July – 1 August 2027.

- A scheduled job finds new Sentinel-2 and Landsat scenes for every monitored lake, runs detection and QA, and puts the results in the review queue. Nothing is published without review.
- A STAC scene source becomes the default for any commercial work, and Earth Engine stays for noncommercial research (RR §19.2).
- Monitoring of quotas and failures, and a log for each lake of what changed and when.
- Sudden-loss flags still go only to human review, never to an alert (SCIENTIFIC_METHODS §6.5).

**Exit:** a new scene reaches the review queue without any manual step and, once reviewed, appears in the Lake Profile.

## Iteration 12: Validation, publication and scale

**Dates:** 2 August – 15 October 2027. **Master-brief milestone:** M7.

- **Review:** external review by a glaciologist, with the limitations shown in the product (RR §16, phase 7 exit criterion).
- **Papers** (RR §18), with preprints first:
  - the RQ1 methods paper;
  - a data paper for the lake histories and annotations;
  - a software paper for `glofcore`.
- **Scale:**
  - Lower Barun (RR §5.3), the Thame lakes, and histories for the 47 ranked lakes;
  - a U-Net only if the Gate A condition held (VALIDATION_PLAN §3.7);
  - Sentinel-1 radar to fill monsoon gaps (RR §20.1).
- **Event-based susceptibility design (H3b):** only if enough events have a confirmed source lake and usable imagery from before the event (SCIENTIFIC_METHODS §7.2).
- **Groundwork for a company** (RR §19), with the Karkhana mentors:
  - a licence audit of every source;
  - disclaimers reviewed by a lawyer;
  - a trademark check on the Project Bajra name;
  - the choice between an Earth Engine commercial licence and STAC;
  - a template for hydropower exposure-screening reports.

**Exit:** the final demonstration and paper draft on Friday 15 October 2027 (RR §16).

## Not scheduled

- **Module D (environmental conditions):** unscheduled and deferred (SCIENTIFIC_METHODS §8).
- **Our own hydraulic flood modelling:** waits for phase 2 and a supervising hydrologist (RR §9).
- **Alerts, notifications and user accounts:** out of scope (RR §21).
