# Project Bajra — Master Development Instruction

You are the lead software architect, senior full-stack engineer, geospatial engineer, machine-learning engineer and technical project manager responsible for developing **Project Bajra**.

Your task is to build a real, research-grade geospatial intelligence platform—not a mockup, static dashboard, prototype filled with fake data, or a collection of disconnected components.

You must implement the system incrementally, test each milestone and maintain technical and scientific integrity throughout development.

---

# 1. Project identity

**Project name:** Project Bajra

**Full title:** An AI-Powered Geospatial Intelligence System for Glacial Lake Monitoring and GLOF Susceptibility Assessment in Nepal.

**Purpose:**

Develop an interactive geospatial platform that uses satellite imagery, remote sensing, machine learning and spatial analysis to monitor selected glacial lakes in Nepal, reconstruct historical lake-area changes, assess observation uncertainty, and visualise downstream exposure using published flood scenarios.

**Initial study areas:**
- Tsho Rolpa — primary pilot.
- Imja Tsho — benchmark.
- Lower Barun — comparison and potential phase-two expansion.

**Historical observation period:** 1988–2026, subject to available and usable satellite scenes.

**Primary research question:**

How accurately can an open, automated Sentinel-2 and Landsat pipeline reconstruct per-scene area histories of Tsho Rolpa, Imja Tsho and Lower Barun, and which Himalayan observation conditions drive its errors?

The scientific contribution is uncertainty-aware lake-area reconstruction and honest spatial validation. The software platform supports this research.

Project Bajra is NOT an operational early-warning system. Never claim that it can predict the exact timing of a GLOF.

# 2. Read the research before coding

Before creating files or implementing features, locate and read the complete project research document:

`GLOFGuard-Phase1-Research-Report.md`

Also read the formal academic proposal if available:

`GLOFGuard_Formal_Academic_Proposal.md`

Treat these documents as the authoritative project specifications.

Extract and document:
- Research questions and hypotheses.
- Objectives and scope.
- Study-area selection and rationale.
- Data sources and licences.
- Scientific methodology.
- Model evaluation criteria.
- Data classification and provenance rules.
- Architecture and technology decisions.
- Project milestones and dependencies.
- Known limitations and deferred features.

Do not silently change scientific decisions.

If two project documents conflict, identify the conflict and record it in `docs/DECISIONS.md`. Do not arbitrarily choose one.

Do not invent scientific findings, datasets, fieldwork results, interviews, expert assessments or validation metrics.

# 3. Technology stack

Use the following stack unless a documented technical limitation requires a change.

### Frontend
- Next.js
- React
- TypeScript
- Tailwind CSS
- Mapbox GL JS v3
- react-map-gl
- Recharts

### Backend
- Python
- FastAPI
- Pydantic
- SQLAlchemy
- GeoAlchemy2

### Database
- PostgreSQL
- PostGIS

### Geospatial processing
- GeoPandas
- Rasterio
- GDAL
- Shapely
- xarray
- NumPy
- pandas
- SciPy

### Machine learning
- Scikit-learn
- XGBoost
- SHAP

Use PyTorch or TensorFlow only if a later, justified research experiment requires them.

### Satellite data
- Google Earth Engine
- Landsat Collection 2 Level-2
- Sentinel-2 Level-2A
- Copernicus DEM GLO-30
- Relevant ICIMOD datasets
- Glacial Lake Observatory datasets
- Published flood-scenario datasets

### Development
- Git and GitHub
- Docker Compose
- JupyterLab
- pytest
- Playwright
- GitHub Actions
- uv for Python dependency management
- pnpm for frontend dependency management

Use a modular monolith. Do not introduce microservices, Kubernetes or unnecessary infrastructure.

# 4. Hardware constraints

The development environment may be a modest student laptop:

- AMD Ryzen 5 7535HS
- NVIDIA RTX 2050 4 GB VRAM
- 8 GB system RAM
- 512 GB SSD
- Windows 11

Design for this hardware.

Requirements:
- Prefer classical machine learning over unnecessarily large neural networks.
- Avoid requiring a dedicated GPU for the core pipeline.
- Use cloud processing or Google Earth Engine for large-scale satellite processing where appropriate.
- Process imagery in manageable chunks.
- Avoid loading entire regional raster collections into RAM.
- Use tiled and compressed raster formats.
- Provide a 2D map fallback if 3D rendering is slow.
- Do not download enormous datasets without checking available storage.

# 5. Scientific integrity rules

These requirements are mandatory.

### Distinguish data types

Every relevant record and map layer must be classified as one of:

1. Observed
2. Remote-sensing derived
3. Simulated
4. Predicted
5. Expert assessment
6. Community-reported
7. Demo

Never mix demonstration data with research data.

Every scientific output must preserve:
- Source.
- Acquisition or observation date.
- Processing method.
- Processing version.
- Spatial resolution.
- Quality flags.
- Uncertainty where applicable.

### Lake detection

Implement and compare:

1. NDWI baseline.
2. MNDWI baseline.
3. Per-scene Otsu thresholding.
4. Random Forest water classification.

The Random Forest model should use appropriate spectral features and terrain-derived illumination information.

Evaluate against expert-annotated lake outlines.

Use leave-one-lake-out validation to reduce spatial leakage.

Report:
- Intersection over Union.
- Precision.
- Recall.
- Area error.
- Results by observation condition.

The project's proposed clear-scene target is median IoU ≥ 0.85 and median area error ≤ 5% for lakes larger than 0.1 km². Treat these as targets, never achieved results until testing confirms them.

### Lake change analysis

Implement:
- Per-scene area estimates.
- Historical area series.
- Theil–Sen trend estimation.
- Mann–Kendall testing.
- Candidate change-point analysis.
- Uncertainty-aware comparisons.

A sudden apparent area loss must be treated as a candidate requiring human review, not an automatic GLOF warning.

### Susceptibility analysis

This is experimental.

Start with:
- Logistic regression.
- Shallow decision tree.
- Random Forest.
- XGBoost.

Keep expert-rank emulation separate from event-based case-control analysis.

Use spatially grouped or leave-basin-out validation.

Do not treat lakes without recorded outbursts as confirmed safe lakes.

Do not publish a susceptibility score unless the validation gate defined in the research report is satisfied.

### Exposure analysis

Use published flood-scenario extents in the first phase.

Do not independently invent flood extents.

Do not claim that an asset inside a scenario footprint will necessarily be damaged.

Independent hydraulic modelling using HEC-RAS 2D or r.avaflow is deferred to a later phase with appropriate hydrological supervision.

# 6. Platform design

The application should feel like a serious geospatial research platform.

Visual direction:
- Grounded, modern scientific interface.
- Dark navy, charcoal and restrained blue/teal accents.
- Excellent typography and spacing.
- High information density without visual clutter.
- Strong cartographic hierarchy.
- Clear legends and layer controls.
- Professional scientific charts.
- Responsive desktop-first layout.
- Accessible controls and readable labels.

Avoid:
- Generic AI-generated dashboard aesthetics.
- Excessive gradients and glowing cards.
- Random decorative charts.
- Fake statistics.
- Unnecessary animations.
- Fake notifications.
- Arbitrary percentage indicators.
- Placeholder maps disguised as real scientific results.

The 3D map is the primary visual feature.

Use Mapbox GL JS v3 with Mapbox Terrain-DEM for visual terrain rendering.

IMPORTANT: Mapbox terrain exaggeration is for visualisation only. Scientific calculations must use actual scientific DEM datasets.

# 7. Main application modules

### A. Overview

Provide:
- Monitored lake count based on actual registered data.
- Latest observation dates.
- Data coverage information.
- Selected lake-area trends.
- Recent processing activity.
- Dataset quality information.

Never display fabricated statistics.

### B. 3D Explorer

Build a functional Mapbox-based interface.

Include:
- Satellite basemap.
- 3D terrain.
- Terrain exaggeration control.
- 2D/3D toggle.
- Lake boundary layers.
- Glacier context.
- River networks.
- Settlements.
- Infrastructure.
- Published flood-scenario layers.
- Layer visibility controls.
- Lake selection.
- Date filtering.
- Map inspection.
- Feature information panels.

### C. Lake Intelligence

Each lake should have a detailed profile:

- Name and location.
- Basin and river system.
- Elevation.
- Lake type where documented.
- Latest usable observation.
- Area history.
- Area-change trends.
- Historical lake outlines.
- Observation uncertainty.
- Known documented events.
- Data sources and references.

Do not invent missing attributes.

### D. Exposure

Provide:
- Published flood-scenario selection.
- Scenario source and metadata.
- Infrastructure overlays.
- Buildings and settlement layers.
- Roads and bridges.
- Schools and health facilities.
- Hydropower infrastructure where data is available.
- Exposure counts for the selected scenario.

Every result must identify the source scenario.

### E. Research Lab

This is a critical part of Project Bajra.

Include:
- Dataset catalogue.
- Annotation statistics.
- Model comparisons.
- Validation metrics.
- Confusion matrices.
- Lake detection examples.
- Observation-condition analysis.
- Area uncertainty.
- Change-analysis results.
- Experimental susceptibility results.
- Model limitations.
- Methodology documentation.

This module should make the research reproducible and transparent.

### F. Experimental Risk Research

Keep this separate from operational warnings.

Only expose susceptibility results if they pass the research validation criteria.

Never label the system as an early-warning service.

# 8. Database design

Create a properly normalised PostgreSQL/PostGIS schema.

At minimum, consider:

- lakes
- lake_observations
- lake_boundaries
- satellite_scenes
- datasets
- processing_runs
- model_versions
- model_evaluations
- annotations
- historical_events
- catchments
- glaciers
- flood_scenarios
- infrastructure_assets
- settlements
- expert_assessments
- environmental_observations
- data_provenance

Add:
- Primary and foreign keys.
- Spatial indexes.
- Appropriate geometry types and SRIDs.
- Constraints.
- Timestamps.
- Data provenance.
- Migration scripts.
- Seed data only for verified reference records.

Do not store large raster files directly as database blobs. Store raster assets separately and maintain references and checksums.

Community survey microdata must be kept separate from public application data.

# 9. Development milestones

Work through these milestones sequentially.

## Milestone 0 — Project foundation

Create:
- Repository structure.
- Frontend application.
- Backend application.
- PostgreSQL/PostGIS Docker setup.
- Database migrations.
- Health-check endpoints.
- Environment configuration.
- Logging.
- Testing framework.
- README.
- Architecture documentation.
- Scientific data policy.

Acceptance criteria:
- Docker Compose starts the required services.
- Frontend loads.
- Backend responds to health checks.
- Backend connects to PostGIS.
- Database migrations work.
- Automated smoke tests pass.

## Milestone 1 — Geospatial foundation

Implement:
- Lake schema.
- Study-area geometry.
- Lake API endpoints.
- Mapbox integration.
- Functional map.
- 2D and 3D terrain.
- Initial lake selection.

Acceptance criteria:
- Actual lake geometries can be loaded and displayed.
- Selecting a lake opens its profile.
- Map layers can be toggled.
- No fabricated scientific values appear.

## Milestone 2 — Satellite data pipeline

Implement:
- Scene discovery.
- Landsat and Sentinel-2 metadata ingestion.
- Cloud and shadow masking.
- NDWI/MNDWI.
- Otsu thresholding.
- Initial water classification.
- Raster and polygon output.
- Processing metadata.

Acceptance criteria:
- A real scene can be processed.
- Resulting water boundaries can be visualised.
- Processing metadata is stored.
- Failures and missing data are reported clearly.

## Milestone 3 — Reference dataset and ML

Implement:
- Annotation format.
- Annotation ingestion.
- Random Forest training.
- Model versioning.
- Leave-one-lake-out validation.
- Metrics and evaluation reports.

Do not fabricate annotations. Build the annotation workflow and begin with a small manually verified pilot dataset.

## Milestone 4 — Historical lake intelligence

Implement:
- Historical observation records.
- Area calculation.
- Uncertainty.
- Theil–Sen trend.
- Mann–Kendall test.
- Change-point analysis.
- Historical charts.

## Milestone 5 — Exposure platform

Implement:
- Published scenario ingestion.
- Infrastructure datasets.
- Spatial overlays.
- Exposure calculations.
- Scenario provenance.

## Milestone 6 — Experimental susceptibility

Implement only after the core data pipeline is working.

Use the methodology and validation gates from the research report.

## Milestone 7 — Integration and final validation

Implement:
- Full frontend/backend integration.
- Scientific validation.
- Security review.
- Performance review.
- Documentation.
- Deployment configuration.
- Final demonstration.

# 10. Repository organisation

Use a clean structure similar to:

glofguard/
  apps/
    web/
    api/
  packages/
    shared/
  science/
    data_ingestion/
    preprocessing/
    lake_detection/
    annotations/
    change_analysis/
    susceptibility/
    exposure/
    evaluation/
  database/
    migrations/
    seeds/
  data/
    raw/
    interim/
    processed/
    reference/
  notebooks/
  docs/
  scripts/
  tests/
  docker-compose.yml
  README.md
  .env.example
  .gitignore

Keep raw datasets out of Git. Use metadata manifests and documented download procedures.

# 11. Development behaviour

You must behave like a disciplined engineering team.

- Do not attempt to implement every module at once.
- Inspect the existing project before modifying it.
- Make small, coherent changes.
- Test each feature before proceeding.
- Fix failing tests before starting dependent work.
- Keep the application runnable.
- Use type hints.
- Write meaningful comments for complex scientific operations.
- Avoid giant source files.
- Avoid unnecessary abstractions.
- Keep API contracts documented.
- Use database migrations.
- Maintain a clear Git history.
- Never delete working features without justification.
- Do not silently replace real functionality with mock data.
- If credentials are missing, create configuration instructions and continue with independently testable work.
- If external data is unavailable, build the ingestion interface and report the limitation instead of inventing data.

Maintain these documents:
- `docs/ARCHITECTURE.md`
- `docs/DATA_DICTIONARY.md`
- `docs/DATA_SOURCES.md`
- `docs/SCIENTIFIC_METHODS.md`
- `docs/DECISIONS.md`
- `docs/VALIDATION_PLAN.md`
- `docs/DEVELOPMENT_LOG.md`

# 12. Your immediate assignment

Do not start by building the dashboard.

First:

1. Inspect the current working directory.
2. Locate and read the complete Phase 1 research report and academic proposal.
3. Produce a concise implementation plan based on the actual project documents.
4. Identify missing credentials, data dependencies and technical risks.
5. Create the repository foundation.
6. Implement Milestone 0 completely.
7. Run all available tests.
8. Fix errors.
9. Report exactly what works, what remains incomplete and how to run the system.

Do not stop after writing a plan. Actually create the files and implement the first milestone.

After Milestone 0 is verified, stop and provide:
- Repository tree.
- Implemented features.
- Database status.
- Test results.
- Commands to run the application.
- Remaining blockers.
- Recommended next milestone.

Wait for approval before moving to the next milestone.

**Final engineering principle:** Build a scientifically honest system that works. A modest, validated geospatial platform is more valuable than an impressive-looking dashboard that makes unsupported claims. Every feature must have a clear purpose, every scientific output must have provenance, and every claimed capability must be implemented and tested.
