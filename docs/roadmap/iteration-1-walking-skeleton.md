# Iteration 1: Walking skeleton

| | |
| --- | --- |
| Dates | Monday 4 to Sunday 17 January 2027 (weeks 1–2) |
| Mid-point check | Friday 8 January: one scene becomes a lake outline on one laptop |
| Demo | Friday 15 January |
| Status | Not started |
| Master-brief milestone | M2 Satellite data pipeline (acceptance criteria in VALIDATION_PLAN §9) |
| Course objectives | SO1 (annotation protocol), dashboard |

## Goal

One real Sentinel-2 scene of Tsho Rolpa goes all the way through the system:

1. extraction from Earth Engine;
2. water indices and a threshold baseline;
3. a lake outline, with its geodesic area and uncertainty;
4. a stored observation with provenance;
5. a dashboard page that shows it.

Every later iteration of Track 1 builds on this path and none replaces it.

## Settle first

The specs leave these open. Record them in `docs/DECISIONS.md` on day 1.

- Which band of each sensor serves as Green, NIR and SWIR, including which SWIR band (SCIENTIFIC_METHODS §5.5).
- Which index the per-scene Otsu threshold runs on (SCIENTIFIC_METHODS §5.6).
- What makes a scene "usable" (SCIENTIFIC_METHODS §5.2).
- How Landsat 7 gap pixels enter the area estimate (SCIENTIFIC_METHODS §5.4).
- Which pixel width the half-pixel term uses for Sentinel-2 outlines built from 10 m and 20 m bands (SCIENTIFIC_METHODS §5.8).
- Which projected coordinate system raster work uses for lakes outside UTM zone 45N. Suggestion: the lake's own UTM zone (SCIENTIFIC_METHODS §5.11).

## Tasks

### Everyone (days 1–2)

- [ ] Set up the repository as a subset of RR §15:
  - a uv workspace on Python 3.12;
  - `packages/glofcore`, with modules `io`, `detection`, `change`, `susceptibility`, `provenance` and `qa`;
  - `pipelines`, with the Typer command `bajra` and per-lake YAML configs;
  - `apps/dashboard` for the Streamlit app;
  - `notebooks/`, `data/` (excluded from Git), `research/protocols/` and `docs/adr/`;
  - a Makefile, pre-commit hooks and `.env.example`;
  - `CLAUDE.md`, with short rules for AI-assisted work that point to the master brief, `DATA_POLICY.md` and the specs.
- [ ] CI in `.github/workflows/` that runs ruff, mypy and pytest on every pull request. Then require green CI on `main`.
- [ ] ADR-0001: Track 1 stores results as GeoParquet tables with the RR §13 columns and queries them with DuckDB. Track 2 loads the same tables into PostGIS.
- [ ] ADR-0002: the Streamlit app lives in `apps/dashboard`, a folder RR §15 does not have. In Track 2 it stays on as the internal review console.
- [ ] ADR-0003: imagery comes through a `SceneSource` interface. Earth Engine only extracts imagery. All detection and change code uses NumPy and xarray, so it also runs on imagery from STAC catalogues (SCIENTIFIC_METHODS §5.1).

### DE

- [ ] The `SceneSource` interface and its Earth Engine implementation:
  - Sentinel-2 Level-2A (the harmonised collection), with Cloud Score+;
  - Landsat 5, 7, 8 and 9 Collection 2 Level-2, with the QA band;
  - the Landsat 7 gap fraction recorded for every scene.
- [ ] A scene inventory for every lake, 1988 to 2026, covering every scene within 1 km of the lake (CP §8.2). Record sensor, date, sun elevation and azimuth, and the clear fraction of the area of interest in the `scene` table.
- [ ] Chip export for one lake-date, cached under `data/`, with its checksum recorded in `dataset_version`.
- [ ] Clear failure reporting: quota errors, missing scenes and empty areas are logged and shown, never skipped silently.

### ML

- [ ] NDWI, MNDWI and NDSI for each sensor, using the band map settled above.
- [ ] Two baselines: a fixed index threshold, and a per-scene Otsu threshold inside the lake buffer.
- [ ] From water mask to outline:
  - the outline as a MultiPolygon in EPSG:4326;
  - its geodesic area;
  - the half-pixel boundary uncertainty (SCIENTIFIC_METHODS §5.8, §5.11).
- [ ] Golden tests on small synthetic rasters: a lake of known area, a shadowed slope beside it, and a partly frozen edge. The tests check the area within a stated tolerance and record where the baselines fail.

### SI

- [ ] The results store: GeoParquet tables `source`, `dataset_version`, `lake`, `scene`, `lake_observation`, `annotation` and `model_version`, with the RR §13 columns, including information class, QA status and provenance. Validate the schema on every write.
- [ ] `glofcore.provenance`: a provenance record holding input checksums, parameters, code commit, dataset versions and run time.
- [ ] The dashboard skeleton:
  - a lake picker;
  - the outline drawn over the scene image;
  - area ± uncertainty, with an information-class badge;
  - a provenance panel;
  - a banner on every page: "Project Bajra is not an early-warning system."
- [ ] Write the visual language down once, in `apps/dashboard/README.md`, so that Track 2 can reuse it (RR §14.4):
  - one accent colour for selection;
  - colour-blind-safe palettes;
  - the information-class badges;
  - shades of one hue for time.

### AN

- [ ] By Wednesday 6 January: pilot guideline v0.1 on 20 lake-dates, two annotators each (RR §21).
- [ ] An inter-annotator IoU script in `glofcore.qa`, and a one-page report on the pilot.
- [ ] By Friday 8 January: guideline v1.0. Every outline records which guideline version it was drawn under.
- [ ] The annotation format (a GeoPackage holding lake ID, scene ID, annotator code, guideline version, condition flags and geometry), and a `bajra annotations ingest` command that validates it.
- [ ] A sampling plan for about 150 lake-dates, drawn from the inventories and stratified by sensor, season and condition (CP §8.2; RR §10.1).
- [ ] On Monday 11 January, start the annotation sprint. It continues in Iteration 2.

## Groundwork for the ambitions

These are part of the tasks above. They are listed here so they are not dropped.

- **Living monitor:** `bajra detect` skips any lake, scene and method that already has a row, as the RR §13 unique key requires. Re-running it is therefore always safe.
- **Scientific credibility:** a guard test that fails if any test-lake ID appears in a training set. Write it now, before any training code exists.
- **Startup readiness:** every `source` row has a licence from the first day, and only the `SceneSource` implementation calls Earth Engine.
- **Showcase UI:** the visual language is fixed once and used everywhere.

## Exit criteria

- [ ] `bajra run --lake tsho_rolpa --scene <scene id>` writes an observation row and its outline with provenance, and the dashboard shows it with its information class. This meets MB M2: "A real scene can be processed. Resulting water boundaries can be visualised. Processing metadata is stored."
- [ ] Failures and missing data are reported clearly (MB M2).
- [ ] A scene inventory exists for every lake, and the review log gives its counts by sensor and season.
- [ ] CI is green on `main`, and the golden tests and the guard test pass.
- [ ] Guideline v1.0 is released, and the pilot's inter-annotator IoU is reported.
- [ ] The sampling plan is committed, and the annotation sprint has started.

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
