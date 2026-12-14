# Annotation guideline v0.1: lake outlines

| | |
| --- | --- |
| Version | 0.1, a draft for the week 1 pilot |
| Status | Draft. The pilot on 20 lake-dates finishes by Wednesday 6 January 2027, and v1.0 follows by Friday 8 January 2027 |
| Owner | AN (annotation and analysis lead) |
| Applies to | Every reference outline in the Track 1 reference set |
| Sources | [SCIENTIFIC_METHODS](../../docs/SCIENTIFIC_METHODS.md) §10.3; [VALIDATION_PLAN](../../docs/VALIDATION_PLAN.md) §7.1; RR §13 (the annotation record); CP §8.2; [PREREGISTRATION](../../docs/PREREGISTRATION.md) §3.3; [DECISIONS](../../docs/DECISIONS.md) D-21 |

## 1. Purpose

The reference outlines are the yardstick for the lake detector. Gate A, H1a and H1b are all scored against them (PREREGISTRATION §4–6). Their inter-annotator agreement is the "Practical ceiling on demonstrable accuracy" (PP Table 3.6, L638).

An outline shows what the image shows, and nothing more. "Do not fabricate annotations." (MB §9, L479)

## 2. Ground rules

1. **Work alone.** Draw each lake-date without seeing the other annotator's outline (CP §8.2; RR §10.6, L429).
2. **Never look at model output.** While you annotate, do not load any detector or baseline outline, probability map or threshold mask (PP §3.3.2, L508).
3. **Do not load other outlines either.** Keep GLO, ICIMOD and RGI layers off screen while drawing. They are used to choose lakes and build the areas of interest. Seeing them would bias our comparison with GLO (D-17).
4. **Draw on the composites of §4 only, never on NDWI or MNDWI images.** The baselines threshold those indices. Outlines traced on them would favour the baselines in H1a.
5. **Draw what this image shows.** You may look at other dates of the same lake to understand the scene, but the outline must follow this date's shoreline.
6. **Do not guess.** If you cannot see the shoreline, mark the lake-date unusable (§7) or lower your confidence (§6). Never draw a shoreline you cannot see.
7. **Record the guideline version** in every outline (SM §10.3).

## 3. What counts as the lake (D-21)

This guideline maps lakes, not only open water.

1. **The lake surface.** The lake is its whole surface on the image date:
   - open water;
   - floating ice;
   - lake ice, with any snow lying on it;
   - turbid water.

   Draw the outer shoreline of all of it. A frozen lake has not shrunk. The condition flags (§5) record the ice.
2. **The shoreline.** Trace the boundary between lake and land through the middle of the mixed pixels. Where a pixel looks half water and half land, the line goes through it.
3. **Glacier fronts.** Where the lake meets a glacier, the boundary is the ice front visible on the image. Floating ice and icebergs in front of it are part of the lake. If you cannot place the front, lower your confidence.
4. **Islands.** Cut out land or rock inside the lake as a hole if it is at least the minimum mapping unit (rule 7). Floating ice is not an island.
5. **Connected water.** A pond joined to the lake by visible water or continuous lake ice on this image is part of the lake. A pond separated from it by land is not.
6. **Separate lakes.** A water body with its own entry in the lake list is a separate lake, even when it is close. For example, Haritashya et al. (2018) report Amphulapche Lake separately from Imja Tsho (VP §4.1), so keep it separate.
7. **Minimum mapping unit** (proposed; SM §5.10 leaves it open). The minimum is the documented minimum lake size (RR §1.6, L111):
   - 0.003 km² on Sentinel-2, about 30 pixels of 10 m;
   - 0.01 km² on Landsat, about 11 pixels of 30 m.

   Holes and connected ponds smaller than the minimum are ignored. A lake smaller than the minimum on that date is not drawn (§7).

## 4. Imagery and display

- **Chips.** DE supplies each lake-date as an image chip extending 1 km beyond the lake's largest known outline (CP §8.2). The chip is named by lake and scene, and is checked against its recorded checksum before use.
- **Composites.** Use two standard band combinations, and switch between them while you draw:

  | Sensor | True colour (R-G-B) | False colour (R-G-B) |
  | --- | --- | --- |
  | Sentinel-2 | B4-B3-B2 | B11-B8-B4 |
  | Landsat 8 and 9 | B4-B3-B2 | B6-B5-B4 |
  | Landsat 5 and 7 | B3-B2-B1 | B5-B4-B3 |

  In the false-colour composite:
  - open water is very dark;
  - snow and ice look cyan, because they are bright in the red and near-infrared bands and dark in shortwave infrared;
  - turbid water is dark, but less so than clear water;
  - shadow is dark in every band, which is why it can pass for water.
- **Stretch.** Start from QGIS's default cumulative count cut (2–98%) and adjust it if the shoreline is hard to see. Record any unusual stretch in the notes.
- **Zoom.** Draw at a scale where one image pixel covers at least 5 screen pixels (proposed).
- **Context layers allowed:**
  - a hillshade from the Copernicus DEM, for context only (it predates recent lake growth, so do not trace it);
  - other dates of the same lake, for context only.
- **Coordinate system.** Draw in the chip's own coordinate system (UTM). The ingest command converts outlines to EPSG:4326 (RR §13, L574).

## 5. Condition flags

Set every flag that applies. A lake-date with no flag is "clear". These five conditions are the reporting strata (PP §3.8, L628; VP §3.4).

| Flag | Set it when (proposed thresholds, to be tested in the pilot) | When drawing |
| --- | --- | --- |
| `shadow` | Terrain or cloud shadow covers about 10% or more of the lake or of its shoreline | Trace the shoreline where the false-colour composite shows it. Lower your confidence where it does not. Record the kind of shadow in `shadow_kind` |
| `ice` | Lake ice, floating ice or snow on ice covers about 10% or more of the lake surface | Include the ice in the lake (§3, rule 1) |
| `turbid` | Sediment-laden water (milky, brown or grey-green in true colour) covers about 10% or more of the lake | Include it. Turbid water can look like wet ground, so check the false-colour composite |
| `cloud_edge` | Cloud or haze touches the lake or its shoreline but hides less than about 10% of the shoreline | Join the visible ends of the shoreline across the hidden stretch with the shortest smooth line, and lower your confidence |

PP records cloud shadow and terrain shadow separately, because "they have different causes and need different handling" (PP §3.4, L536). The `shadow_kind` field does the same for outlines.

## 6. Confidence

Give every usable outline one confidence level:

- **high:** the whole shoreline is clearly visible;
- **medium:** parts of the shoreline are uncertain, but you are fairly sure of the outline;
- **low:** much of the shoreline is a judgement.

## 7. When not to draw

Mark the lake-date unusable, with a reason, when:

| Reason code | When |
| --- | --- |
| `cloud` | Cloud hides more than about 10% of the shoreline |
| `not_visible` | You cannot find the shoreline over more than about 10% of its length, for example in deep shadow, or where snow covers the lake and its shore alike |
| `l7_gaps` | Landsat 7 scan-line gaps (after May 2003) cross the lake (CP §8.3) |
| `image_fault` | The image is corrupt or misregistered, or shows the wrong place |
| `too_small` | The lake is smaller than the minimum mapping unit (§3, rule 7) |

Save an unusable lake-date anyway, with no geometry, so that the sampling plan can replace it.

## 8. Files and attributes

- **File.** Save one GeoPackage per annotator per lake-date, named `<lake_id>_<scene_id>_<annotator_code>.gpkg`. The scene ID is copied exactly from the chip's file name.
- **Layer.** The GeoPackage holds one layer, `outline`, with a single MultiPolygon feature. An unusable lake-date has a feature with no geometry.
- **Storage.** Training-lake and test-lake files are kept in separate folders (PREREGISTRATION §2.3). DE sets up the storage location in Iteration 1, together with the `bajra annotations ingest` command, which validates every file.

The fields follow the annotation record in RR §13 (L533) and add what the analyses need:

| Field | Type | Values |
| --- | --- | --- |
| `lake_id` | text | The `lake_id` column of the [lake list](../lakes/lake-list.csv) |
| `scene_id` | text | From the chip's file name |
| `annotator_code` | text | A1 to A4, never a name (DATA_POLICY §12) |
| `guideline_version` | text | `0.1` |
| `usable` | boolean | |
| `unusable_reason` | text | One of the codes in §7, or empty |
| `shadow`, `ice`, `turbid`, `cloud_edge` | boolean | §5 |
| `shadow_kind` | text | `terrain`, `cloud`, `both`, or empty |
| `confidence` | text | `high`, `medium` or `low` |
| `adjudicated` | boolean | `false`. Only the joint outline of §9 sets it to `true` |
| `drawn_on` | date | |
| `minutes` | integer | Time spent on the outline, used to plan the sprint |
| `notes` | text | Anything unusual |

## 9. Workflow

1. **Assignment.** AN assigns each lake-date to two annotators and randomly marks one of them as primary. The assignment sheet records both annotators and the primary (PREREGISTRATION §3.3).
2. **Drawing.** Each annotator draws alone, fills in the fields, runs the self-check (§10) and saves the file.
3. **Comparison.** When both files are in, AN computes their IoU and compares their flags.
4. **Adjudication.** If the IoU is below the adjudication threshold, or the flags differ:
   - the two annotators meet and agree a joint outline and flags;
   - a third member decides if they cannot agree;
   - the joint outline is saved with `adjudicated` set to `true`, and both original outlines are kept.

   The threshold is set after the pilot, in preregistration amendment v1.1.
5. **No later edits.** Never edit a submitted outline after seeing the other annotator's. Corrections go into the joint outline.

## 10. Self-check before saving

- [ ] The polygon is valid (QGIS "Check validity"), has no self-intersections and covers one lake.
- [ ] The only holes are islands at least as large as the minimum mapping unit.
- [ ] Every field is filled in, and `guideline_version` is `0.1`.
- [ ] The QGIS project holds no model output and no GLO, ICIMOD or RGI layer.

## 11. The week 1 pilot

- **Sample.** 20 lake-dates, with two annotators each (RR §21, L931). They all come from training lakes and mix sensors, with about four lake-dates per condition (proposed).
- **Measures:**
  - IoU for each lake-date;
  - agreement on each flag;
  - minutes per outline;
  - a list of the cases these rules did not settle.
- **Outputs, by Friday 8 January 2027:**
  - guideline v1.0;
  - a proposed adjudication threshold, for amendment v1.1;
  - an estimate of the hours needed for about 150 lake-dates (CP SO1).
- **Reuse.** A pilot outline enters the reference set only if it also meets v1.0. Otherwise it is redrawn (proposed).
- **Review.** Optionally, a DHM or ICIMOD glaciologist reviews v1.0 (RR §21, L930).

## 12. Questions for the pilot

1. Are the 10% cut-offs for flags and for unusable lake-dates workable, and do annotators apply them alike?
2. Is the Landsat minimum mapping unit workable, and is the zoom rule right?
3. Can annotators place glacier fronts consistently?
4. Should ice-flagged lake-dates also get a second outline of the open water only? That would let the detector be scored against open water as well as against the lake. Decide from how long it takes.
5. How long does one outline take, by sensor and condition?

## 13. Change log

| Version | Date | Changes |
| --- | --- | --- |
| 0.1 | Monday 14 December 2026 | First draft for the pilot |
