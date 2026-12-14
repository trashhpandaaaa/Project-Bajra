# Source data

Downloaded source files go in `data/raw/`, which Git ignores. This file records what was downloaded, from where, under which licence, and the checksums that let anyone verify a fresh download. Each dataset has its own folder named after its version.

| Dataset | Version | Licence | Folder | Downloaded |
| --- | --- | --- | --- | --- |
| Glacial Lake Observatory (GLO) | v1.02 | CC BY 4.0 | `data/raw/glo-v1.02/` | 14 December 2026 |
| HMA GLOF database | v1.3.0 | Conflicting: CC0 1.0 or CC BY 4.0 (see below) | `data/raw/hmaglofdb-v1.3.0/` | 14 December 2026 |

## Glacial Lake Observatory (GLO), v1.02

- **Record:** Zenodo [10.5281/zenodo.19370146](https://doi.org/10.5281/zenodo.19370146), published 1 April 2026. It is the latest version under the concept DOI [10.5281/zenodo.17802333](https://doi.org/10.5281/zenodo.17802333), which RR cites.
- **Licence:** CC BY 4.0.
- **Citation the dataset asks for:** Rawlins, L., Watson, C. S., Bhambri, R., Khadka, N., & Chand, M. B. (2025). Datasets supporting - Glacial Lake Observatory (GLO): A dataset of glacial lakes in Nepal and transboundary catchments (2017–2024) [Data set]. Zenodo. <https://doi.org/10.5281/zenodo.17802333>. Cite the data paper too: Rawlins et al. (2026), *Earth System Science Data* 18, 5143–5165.

| File | Contents | Features | MD5 |
| --- | --- | --- | --- |
| `S2_20172024_NTB_GLOID_v1.02.gpkg` | Annual Sentinel-2 lake outlines, 2017–2024 | 22,294 outlines of 4,150 lakes | `3646ea7aa3c9c61b0cd84a2c7e586692` |
| `S2_20172024_NTB_GLOID_UniqueLakes_v1.02.gpkg` | Sentinel-2 unique lakes: annual outlines dissolved into the maximum extent | 4,150 | `24e0e2c4285adec641a9b3725255433a` |
| `S2_20172024_NTB_GLOID_UniqueLakes_centroid_v1.02.gpkg` | Centroids of the Sentinel-2 unique lakes | 4,150 | `7f5aa37e49ce8d9eff02b9410d6785ff` |
| `S1_20172024_NTB_GLOID_v1.02.gpkg` | Annual Sentinel-1 lake outlines, 2017–2024 | 18,129 outlines of 2,966 lakes | `92a6c5ac9f50f1f41a65ad9f784e49ae` |
| `S1_20172024_NTB_GLOID_UniqueLakesv1.02.gpkg` | Sentinel-1 unique lakes | 2,967 | `684d090af3bbb701052492e27d0d7fa2` |
| `README.md` | The dataset's own description of fields, methods and accuracy | | `0936ab19750e02f2c1bbf98c9947e4b2` |

Not downloaded: the two trained DeepLabV3 models (`GLO_DLv3_HMA_Sentinel_1.zip` and `GLO_DLv3_HMA_Sentinel_2.zip`, about 159 MB each) and the script that runs them (`GLO_lakes_classification_v1.0.py`). The course does not use them.

Notes for the project:

- **GLO has no ICIMOD ID field.** Each lake is keyed by `GLO_ID`, which encodes its centre as `GLO_lon_lat`. A GLO lake is matched to an ICIMOD lake by location (outline overlap), not by ID. The Iteration 0 task that says "matched by ICIMOD lake ID" has been reworded to match.
- **Coordinate systems.** Polygons are in ESRI:102025 (Asia North Albers Equal Area Conic), and centroids in EPSG:4326.
- **Annual or maximum area.** `AREA` with `AREA_YEAR` in the annual files is one year's area. `AREA_DISSOLVED` in the unique-lake files is the maximum extent over 2017–2024, not an annual area.
- **The three pilot-area lakes.** These are the nearest unique-lake centroids to the coordinates in each lake's ICIMOD ID. Confirm each by overlaying outlines when the lake list is fixed.

  | Lake | ICIMOD ID | Nearest GLO_ID |
  | --- | --- | --- |
  | Tsho Rolpa | GL086476E27861N | `GLO_86.47904_27.85858` |
  | Imja Tsho | GL086925E27898N | `GLO_86.92845_27.89838` |
  | Lower Barun | GL087092E27798N | `GLO_87.08864_27.79792` |

## HMA GLOF database, v1.3.0

- **Record:** Zenodo [10.5281/zenodo.18257243](https://doi.org/10.5281/zenodo.18257243), published 15 January 2026. This is the GitHub release `fidelsteiner/HMAGLOFDB` v1.3.0. It is the latest version under the concept DOI [10.5281/zenodo.7271187](https://doi.org/10.5281/zenodo.7271187), which RR cites.
- **Licence: conflicting.** The Zenodo record and the `LICENSE` file give CC0 1.0. The repository's `README.md` says CC BY 4.0. Until the authors clarify, follow the stricter one: attribute, and cite Shrestha et al. (2023), *Earth System Science Data* 15, 3941–3961, [doi:10.5194/essd-15-3941-2023](https://doi.org/10.5194/essd-15-3941-2023).
- **Download:** `HMAGLOFDB-v1.3.0.zip`, MD5 `b6af9657ed28d793b058789835dd4ac8`, unpacked into `extracted/`.
- **Contents:**
  - `Database/GLOFs/HMAGLOFDB.csv`: 768 events. It is encoded in Windows-1252, not UTF-8.
  - `HMAGLOFDB_removed.csv`: events dropped for lack of evidence.
  - `HMAGLOFDB_Metadata.yml`: field definitions.
  - An R analysis script, which was not run.
- **Quality control:** the README says the database is quality-controlled up to 31 December 2025, and that later events still need checking.

Notes for the project. Each row is cited by its `GF_ID`.

- **Tsho Rolpa and Imja Tsho (PREREGISTRATION §7).** No event is recorded at either lake. The nearest is Chokarma Tsho (GF_ID 594, GL086922E27899N), a separate moraine-dammed lake about 1.5 km north-west of Imja Tsho. Its event is undated and attributed to moraine collapse. The sources are ICIMOD reports from 2001 to 2011 and Nie et al. (2018).
- **Langmale (D-09).** GF_ID 491: 20 April 2017, GL087138E27812N (Byers et al., 2019).
- **Thame, 16 August 2024 (D-09).** GF_ID 733 records this event under another name and with different figures from RR's.

  | | HMA (GF_ID 733) | RR (§2, L122; Appendix A3, L1069) |
  | --- | --- | --- |
  | Lake | "Tomutse Lake" (GL086573E27827N) | Upper Ngole lake, then lower Ngole Pokhari (cascade) |
  | Elevation | 4,800 m | 4,890 m (upper); 4,718 m (lower) |
  | Lake area | 45,000 m² | 0.11 km² before the outburst (upper) |
  | Volume released | 340,000 m³ | About 0.77 million m³ (combined) |

  The lake list must state which lake or lakes the event outlines cover.
- **Purepu (D-09).** GF_ID 759 records the 8 July 2025 drainage: a supraglacial lake on Purepu glacier, 638,000 m², with "(this study)" as its reference. There is no entry for the July 2023 drainage. That date still rests only on the preprint RR cites (RR Appendix A2, L1063).

## Not downloaded yet

- **Randolph Glacier Inventory 7.0** (NSIDC, doi:10.5067/f6jmovy5navz). NSIDC needs a NASA Earthdata login, which a team member must create.
- **ICIMOD 2020 lake outlines.** Whether they can be downloaded is still to be confirmed (Iteration 0).

## Re-downloading

Each file comes from `https://zenodo.org/api/records/<record>/files/<file name>/content`. The record is 19370146 for GLO, and 18257243 for the HMA database, whose file name is `fidelsteiner%2FHMAGLOFDB-v1.3.0.zip`. Check each file's MD5 against the tables above. Put each dataset in a new folder named after its version, and record any new version here before using it.
