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
- **The three pilot-area lakes.** These are the nearest unique-lake centroids to the coordinates in each lake's ICIMOD ID. The [draft lake list](../research/lakes/README.md) carries these matches, and AN confirms each by overlaying outlines before the sign-off.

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

- **Tsho Rolpa and Imja Tsho (PREREGISTRATION §7).** No event is recorded at either lake. The nearest is Chokarma Tsho (GF_ID 594, GL086922E27899N), which HMA names as a separate moraine-dammed lake. Its event is undated and attributed to moraine collapse. HMA's two locations for it disagree: its lake point is about 1.5 km north-west of Imja Tsho, with no GLO lake within 600 m, but its ICIMOD ID is 315 m from Imja Tsho's own ID (GL086925E27898N). The lake list asks AN to settle which lake it is. The sources are ICIMOD reports from 2001 to 2011 and Nie et al. (2018).
- **Langmale (D-09).** GF_ID 491: 20 April 2017, GL087138E27812N (Byers et al., 2019).
- **Thame, 16 August 2024 (D-09).** GF_ID 733 records this event under another name and with different figures from RR's.

  | | HMA (GF_ID 733) | RR (§2, L122; Appendix A3, L1069) |
  | --- | --- | --- |
  | Lake | "Tomutse Lake" (GL086573E27827N) | Upper Ngole lake, then lower Ngole Pokhari (cascade) |
  | Elevation | 4,800 m | 4,890 m (upper); 4,718 m (lower) |
  | Lake area | 45,000 m² | 0.11 km² before the outburst (upper) |
  | Volume released | 340,000 m³ | About 0.77 million m³ (combined) |

  The [draft lake list](../research/lakes/README.md) carries three GLO candidates for the two Ngole lakes, and AN settles which lake or lakes the event covers before the sign-off.
- **Purepu (D-09).** GF_ID 759 records the 8 July 2025 drainage: a supraglacial lake on Purepu glacier, 638,000 m², with "(this study)" as its reference. There is no entry for the July 2023 drainage. That date still rests only on the preprint RR cites (RR Appendix A2, L1063).

## Reference tables in the repository

Small tables typed from publications live in `data/reference/` and are committed, unlike `data/raw/`.

### `published_lake_areas.csv`

Published areas of Tsho Rolpa and Imja Tsho, for the comparison in Iteration 4. There are 18 rows. Each row is one value as one publication gives it, with the page or section, the sentence it comes from (`excerpt`), and any reference the sentence cites (`cites`). Every excerpt was checked against the downloaded publication.

| Publication | Values | Licence |
| --- | --- | --- |
| ICIMOD (2011), *Glacial Lakes and Glacial Lake Outburst Floods in Nepal* | Tsho Rolpa, 1957–59 to 2009 (7 values) | Reproduction for educational or non-profit purposes with acknowledgement. No commercial use without ICIMOD's and the GFDRR Secretariat's written permission |
| Kayastha and Maskey (2024), *Proc. IAHS* 387, 59–63 | Tsho Rolpa, 2021 | CC BY 4.0 |
| Haritashya et al. (2018), *Remote Sensing* 10(5), 798 | Imja Tsho, 1956 to 2017 (9 values); Amphulapche Lake, October 2014 | CC BY 4.0 in the article (the web page's metadata says 3.0) |

Notes:

- **Why Tsho Rolpa's series comes mostly from ICIMOD (2011).** Kayastha and Maskey give three values in their text: 0.23 km² (dated 1958 in Section 2 and 1959 in Section 4), 1.55 km² for 1999, both taken from earlier reports, and 1.65 km² for 2021 (also in their Table 1). The rest of their 1959–2021 series is only drawn, in their Figure 2, from ICIMOD's data up to 2011 and Google Earth images after that. The CSV takes the values up to 2009 from ICIMOD (2011) itself, and only the 2021 value from Kayastha and Maskey. No value was read off a figure.
- **Information class.** Most values are `remote_sensing_derived`. Values from field surveys are `observed`. Rows whose class depends on a method the sentence does not name say "class to confirm" in `notes`.
- **Disagreements are kept, not resolved.** Imja Tsho has two 2017 values in the same article (1.30 km² in Section 4.1, 1.33 km² in the abstract), and Kayastha and Maskey date Tsho Rolpa's 0.23 km² to both 1958 and 1959. Each value is a separate row, with the disagreement in `notes`.

## Not downloaded yet

- **Randolph Glacier Inventory 7.0** (NSIDC, doi:10.5067/f6jmovy5navz). NSIDC needs a NASA Earthdata login, which a team member must create.
- **ICIMOD 2020 lake outlines.** Two records in ICIMOD's Regional Database System, both published 10 September 2020 under CC BY 4.0 (checked 14 December 2026):
  - glacial lakes in the Koshi, Gandaki and Karnali basins, mapped from Landsat images of 2015–2016: [doi:10.26066/RDS.1971946](https://doi.org/10.26066/RDS.1971946);
  - potentially dangerous glacial lakes, with each lake's size, type, altitude and hazard rank: [doi:10.26066/RDS.1971950](https://doi.org/10.26066/RDS.1971950).

  Each record page has a DOWNLOAD button that runs in the browser. The catalogue's public attachments are only preview maps, so the data files could not be fetched from here, and whether the button asks for contact details is unknown. A team member downloads both through the button, then records here the format, MD5, field list and number of lakes, and whether the outlines carry ICIMOD's lake IDs. Until then the fallback stands: GLO outlines matched to ICIMOD's lakes by location.

## Re-downloading

Each file comes from `https://zenodo.org/api/records/<record>/files/<file name>/content`. The record is 19370146 for GLO, and 18257243 for the HMA database, whose file name is `fidelsteiner%2FHMAGLOFDB-v1.3.0.zip`. Check each file's MD5 against the tables above. Put each dataset in a new folder named after its version, and record any new version here before using it.
