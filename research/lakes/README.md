# Lake list (draft for the Iteration 0 sign-off)

| | |
| --- | --- |
| Status | Draft, built 14 December 2026. Only the two test lakes are fixed. Every other row is proposed until the team signs it off on Wednesday 30 December 2026 |
| Owner | AN |
| Built from | GLO v1.02 and the HMA GLOF database v1.3.0 ([data/README.md](../../data/README.md)) |

The preregistration takes its training lakes "from the lake list committed in Iteration 0" and records this file's path and commit when it is registered ([PREREGISTRATION §3.1](../../docs/PREREGISTRATION.md)).

## Files

- `lake-list.csv`: one row per lake.
- `build_lake_list.py`: rebuilds the CSV from a GLO v1.02 download, using only Python's standard library. It records how the draft was made. It is not project code, which Iteration 0 does not write. Run it from the repository root:

  ```
  python -I research/lakes/build_lake_list.py data/raw/glo-v1.02 research/lakes/lake-list.csv
  ```

## Roles

| Role | Lakes | Rule | Source |
| --- | --- | --- | --- |
| Test | Tsho Rolpa, Imja Tsho | Fixed. Their labels are used only for testing | CP §9.4; PREREGISTRATION §2.3; D-05 |
| Event | Langmale; the Ngole lakes (three GLO candidates for two lakes); Purepu, only if D-09 keeps it | Neither training nor test lakes | D-09; D-10 |
| Excluded | Lower Barun; Chokarma Tsho; Amphulapche Lake | Lower Barun is kept for Track 2. The other two lie inside Imja Tsho's exclusion zone | D-03; the rule below |
| Training | 16 candidates and 8 reserves | The rule below | CP §8.2 |

## Columns

| Column | Meaning |
| --- | --- |
| `lake_id` | The project's key for the lake, used in file names and in the annotation attributes (guideline §8). Named lakes have a short name such as `tsho_rolpa`, and other lakes their GLO_ID |
| `lake_name` | Common name, if any |
| `role` | `test`, `event`, `excluded` or `training` |
| `status` | `fixed`, `proposed`, `candidate`, `reserve` or `conditional on D-09` |
| `icimod_id` | ICIMOD lake ID. It is empty until the lake is matched to ICIMOD's outlines by overlap, because GLO has no ICIMOD ID field |
| `glo_id`, `glo_match` | The GLO lake and how it was matched. Every match still needs checking on imagery |
| `basin`, `country` | GLO's `BASIN` and `COUNTRY` fields |
| `latitude`, `longitude` | GLO centroid (EPSG:4326). For a lake with no GLO match, HMA's lake point |
| `elevation_median_m` | GLO's `ELEVATION_MEDIAN` |
| `glo_max_area_km2` | GLO's `AREA_DISSOLVED`: the maximum extent over 2017–2024, not one year's area |
| `glo_years_detected` | How many of GLO's eight annual outlines (2017–2024) include the lake |
| `connectivity` | GLO's `CONNECTIVITY`: Glacier-fed or Non Glacier-fed |
| `stratum` | Training lakes only: size / elevation band / connectivity |
| `glo_annual_area_km2` | GLO's `AREA` for each year. Each year's outline comes from a 1 May to 30 November window |
| `notes` | Sources and open questions |

Every area here is `remote_sensing_derived` ([DATA_POLICY.md](../../docs/DATA_POLICY.md)). Areas measured on the ground for these lakes are in [data/reference/published_lake_areas.csv](../../data/reference/published_lake_areas.csv).

## Training candidates

### Pool

A lake enters the pool if it meets all of these conditions in GLO v1.02's Sentinel-2 unique-lake file:

| Condition | Value | Why (all proposed) |
| --- | --- | --- |
| Country | Nepal | The test lakes and the event lakes are in Nepal |
| Median elevation | At least 3,500 m | Leaves out valley water bodies far below the test lakes (4,547 m and 5,005 m in GLO) |
| Years detected | At least 6 of 8 | Leaves out ephemeral ponds, which would give few usable lake-dates |
| Maximum extent | At least 0.01 km² | The Landsat minimum mapping unit (D-21) |
| Distance from every test, event and excluded lake | More than 5 km, centroid to centroid | Keeps lakes that appear in a test or event lake's 1 km chip (CP §8.2), and their immediate neighbours, out of training |

The pool holds 1,061 lakes.

### Strata

CP §8.2 asks for training lakes that cover "shaded, frozen, turbid and small lakes". GLO has no field for any of these, so three fields stand in for them, giving eight strata:

| Condition (CP §8.2) | Stand-in | Split |
| --- | --- | --- |
| Small lakes | Maximum extent | Large: over 0.1 km², the lakes Gate A pools (PREREGISTRATION §3.6). Small: 0.01 to 0.1 km² |
| Frequently frozen | Median elevation | At the pool's median, 4,916 m: upper or lower band |
| Turbid proglacial | Connectivity | Glacier-fed or not glacier-fed |
| Shaded valleys | None in GLO | AN checks each lake on imagery. A hillshade from the Copernicus DEM can stand in from Iteration 1 |

### Picking

Within each stratum, lakes are ordered by the SHA-256 hash of their GLO_ID. The order is fixed, and nobody chooses it. Each stratum then gives:

1. the first lake (candidate);
2. the next lake from a different basin (candidate);
3. the next lake after that (reserve).

| Stratum | Lakes in pool | Candidates | Reserve |
| --- | --- | --- | --- |
| large / lower / glacier-fed | 70 | Gandaki, Karnali | Gandaki |
| large / lower / not glacier-fed | 29 | Karnali, Gandaki | Karnali |
| large / upper / glacier-fed | 69 | Karnali, Koshi | Karnali |
| large / upper / not glacier-fed | 7 | Karnali, Koshi | Karnali |
| small / lower / glacier-fed | 136 | Koshi, Karnali | Karnali |
| small / lower / not glacier-fed | 295 | Koshi, Karnali | Koshi |
| small / upper / glacier-fed | 308 | Koshi, Karnali | Koshi |
| small / upper / not glacier-fed | 147 | Karnali, Koshi | Karnali |

The 16 candidates come from Karnali (8), Koshi (6) and Gandaki (2). CP asks for at least 10 training lakes, and CP SO1 for at least 12 lakes in all. The extra candidates leave room to drop lakes that fail the checks below.

## Before the sign-off (AN)

1. **Check each candidate on imagery.** Open it on recent Sentinel-2 imagery in QGIS. Note which conditions it shows: shade, ice, turbid water. Drop anything that is not a lake. Replace a dropped lake with its stratum's reserve, then with the next lake in the stratum's hash order.
2. **Keep at least 10 training lakes**, and check that each of the four conditions appears in at least one of them. Then change their status from `candidate` to `training`.
3. **Confirm the GLO matches** of the test lakes and Lower Barun by overlaying the GLO outline on imagery.
4. **Settle the Thame lakes.** HMA records the 16 August 2024 event as "Tomutse Lake". RR describes a cascade from the upper Ngole lake into Ngole Pokhari (RR Appendix A3, L1069). Three GLO lakes are candidates:
   - `ngole_upper` matches RR's 0.11 km² for the upper lake;
   - `ngole_lower` lies 108 m from the coordinates in HMA's ICIMOD ID, and its 2024 area is 28% of its median 2017–2023 area;
   - `tomutse_hma` lies 47 m from HMA's lake point.

   GLO's 2024 outlines cannot show which lake drained, because their window (1 May to 30 November 2024) spans the event. Use imagery from before and after the event, and Khadka et al. (2026). Keep the lake or lakes the event covers, and move any other to `excluded`.
5. **Chokarma Tsho.** HMA gives two locations that disagree. Its ICIMOD ID lies 315 m from Imja Tsho's own ID, and its lake point lies 1.5 km north-west, with no GLO lake within 600 m. Both are inside Imja Tsho's exclusion zone, so the training pool is the same either way. Record which lake it is, if imagery shows it.
6. **Amphulapche Lake.** The GLO lake 1.5 km west-south-west of Imja Tsho is probably Amphulapche Lake, whose maximum extent matches the 0.12 km² Haritashya et al. (2018) give. Confirm on imagery.
7. **Add ICIMOD IDs** by outline overlap, once the ICIMOD 2020 outlines are available ([data/README.md](../../data/README.md)).

If a check changes the pool rule, change it in `build_lake_list.py`, rebuild the CSV, and record the change in this file.

## Limits

- The stand-ins are crude. Elevation is a weak proxy for how often a lake freezes, and connectivity a weak proxy for turbidity. AN's checks on imagery are the real test.
- `basin` is GLO's major basin (Koshi, Gandaki, Karnali), not the sub-basins used for the susceptibility folds (D-13).
- GLO covers only 2017–2024. A lake that formed or drained earlier may be missing, or may look different in the Landsat years.
