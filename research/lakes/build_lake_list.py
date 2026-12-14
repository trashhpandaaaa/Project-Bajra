"""Build the draft lake list (research/lakes/lake-list.csv) from GLO v1.02.

The rule is documented in research/lakes/README.md. Standard library only.

Usage, from the repository root:
    python -I research/lakes/build_lake_list.py data/raw/glo-v1.02 research/lakes/lake-list.csv

Event-lake coordinates come from the HMA GLOF database v1.3.0 (GF_IDs 491, 594, 733, 759),
copied here so that the script needs only GLO.
"""
import collections
import csv
import hashlib
import math
import sqlite3
import statistics
import sys

GLO_DIR, OUT = sys.argv[1], sys.argv[2]
UNIQUE = "S2_20172024_NTB_GLOID_UniqueLakes_v1.02"
ANNUAL = "S2_20172024_NTB_GLOID_v1.02"

# Training-pool rule (README, "Training candidates").
EXCLUSION_KM = 5.0      # distance from any test, event or excluded lake
MIN_YEARS = 6           # of GLO's 8 annual outlines, 2017-2024
MIN_ELEVATION_M = 3500  # ELEVATION_MEDIAN
MIN_AREA_KM2 = 0.01     # maximum extent; Landsat minimum mapping unit (D-21)
LARGE_KM2 = 0.1         # Gate A pools lakes larger than this (PREREGISTRATION)

# HMA GLOF database v1.3.0 lake points (Lat_lake, Lon_lake).
HMA_LANGMALE = (27.814, 87.141)          # GF_ID 491
HMA_CHOKARMA = (27.905695, 86.912203)    # GF_ID 594
HMA_THAME = (27.826109, 86.570105)       # GF_ID 733, "Tomutse Lake"
HMA_PUREPU = (28.399286, 85.648152)      # GF_ID 759


def open_table(name):
    return sqlite3.connect(f"file:{GLO_DIR}/{name}.gpkg?mode=ro", uri=True), f'"{name.lower()}"'


con, table = open_table(UNIQUE)
lakes = {r[0]: r for r in con.execute(
    f"select GLO_ID, LATITUDE, LONGITUDE, ELEVATION_MEDIAN, AREA_DISSOLVED, CONNECTIVITY, BASIN, COUNTRY from {table}")}
con, table = open_table(ANNUAL)
annual = collections.defaultdict(dict)
for g, year, area in con.execute(f"select GLO_ID, AREA_YEAR, AREA from {table}"):
    annual[g][int(year)] = area


def km(la1, lo1, la2, lo2):
    """Great-circle distance in km."""
    p1, p2 = math.radians(la1), math.radians(la2)
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lo2 - lo1) / 2) ** 2
    return 2 * 6371.0088 * math.asin(math.sqrt(h))


def dist(point, g):
    return km(*point, lakes[g][1], lakes[g][2])


def nearest(point):
    g = min(lakes, key=lambda k: dist(point, k))
    return g, dist(point, g) * 1000


def id_point(icimod):
    """Coordinates encoded in an ICIMOD lake ID: GL086476E27861N -> (27.861, 86.476)."""
    assert len(icimod) == 15 and icimod[:2] == "GL" and icimod[8] == "E" and icimod[14] == "N", icimod
    return int(icimod[9:14]) / 1000, int(icimod[2:8]) / 1000


def share_2024(g):
    """2024 area as a share of the median 2017-2023 area."""
    return annual[g][2024] / statistics.median(a for y, a in annual[g].items() if y < 2024)


def row(lake_id, name, role, status, icimod, g, match, notes, stratum=""):
    la, lo, el, area, connectivity, basin, country = lakes[g][1:8]
    return dict(lake_id=lake_id or g, lake_name=name, role=role, status=status, icimod_id=icimod, glo_id=g, glo_match=match,
                basin=basin, country=country, latitude=f"{la:.5f}", longitude=f"{lo:.5f}",
                elevation_median_m=round(el), glo_max_area_km2=f"{area:.4f}", glo_years_detected=len(annual[g]),
                connectivity=connectivity, stratum=stratum,
                glo_annual_area_km2="; ".join(f"{y}: {annual[g][y]:.4f}" for y in sorted(annual[g])), notes=notes)


def point_row(lake_id, name, role, status, icimod, point, match, notes):
    return dict(lake_id=lake_id, lake_name=name, role=role, status=status, icimod_id=icimod, glo_id="", glo_match=match,
                basin="", country="Nepal", latitude=f"{point[0]:.5f}", longitude=f"{point[1]:.5f}",
                elevation_median_m="", glo_max_area_km2="", glo_years_detected=0, connectivity="", stratum="",
                glo_annual_area_km2="", notes=notes)


fixed = []

# Test lakes and Lower Barun: the GLO lake nearest the ICIMOD ID's coordinates.
for lake_id, name, role, status, icimod, notes in [
    ("tsho_rolpa", "Tsho Rolpa", "test", "fixed", "GL086476E27861N",
     "Test lake (CP §9.4; PREREGISTRATION §2.3). Its labels are used only for testing."),
    ("imja_tsho", "Imja Tsho", "test", "fixed", "GL086925E27898N",
     "Test lake (CP §9.4; PREREGISTRATION §2.3). Its labels are used only for testing."),
    ("lower_barun", "Lower Barun", "excluded", "proposed", "GL087092E27798N", "Track 2 lake, not a training lake (D-03)."),
]:
    g, m = nearest(id_point(icimod))
    fixed.append(row(lake_id, name, role, status, icimod, g,
                     f"nearest GLO centroid to the ICIMOD ID's coordinates ({m:.0f} m); confirm by overlay", notes))
IMJA_GLO = fixed[1]["glo_id"]

# Event lakes (D-09; neither training nor test lakes, D-10).
g, m = nearest(HMA_LANGMALE)
first_year = min(annual[g])
fixed.append(row("langmale", "Langmale", "event", "proposed", "GL087138E27812N", g,
                 f"nearest GLO centroid to HMA GF_ID 491's lake point ({m:.0f} m); confirm on imagery",
                 f"Drained 20 April 2017 (HMA GF_ID 491). GLO maps the lake only from {first_year}."))

thame_id = id_point("GL086573E27827N")
for lake_id, name, g, notes in [
    ("ngole_upper", "Ngole, upper lake (candidate)", "GLO_86.56368_27.83346",
     "RR: the upper lake (4,890 m) reached 0.11 km² before the 16 August 2024 outburst (RR Appendix A3, L1069), "
     "which matches this lake's GLO maximum extent."),
    ("ngole_lower", "Ngole Pokhari, lower lake (candidate)", "GLO_86.57281_27.82796",
     "RR: the lower lake, Ngole Pokhari, is at 4,718 m (RR Appendix A3, L1069)."),
    ("tomutse_hma", "Tomutse Lake per HMA (candidate)", "GLO_86.56969_27.82631",
     "The GLO lake nearest HMA GF_ID 733's lake point."),
]:
    fixed.append(row(lake_id, name, "event", "proposed; which lake is which is unconfirmed", "", g,
                     f"{dist(thame_id, g) * 1000:.0f} m from the coordinates in HMA's GL_ID GL086573E27827N; "
                     f"{dist(HMA_THAME, g) * 1000:.0f} m from HMA's lake point; confirm against imagery and the event papers",
                     f"{notes} GLO's 2024 area is {share_2024(g):.0%} of its median 2017-2023 area. "
                     "HMA records the Thame event (GF_ID 733) as 'Tomutse Lake'. GLO's 2024 outline comes from "
                     "a 1 May to 30 November window that spans the outburst."))

g, m = nearest(HMA_CHOKARMA)
id_gap = km(*id_point("GL086922E27899N"), *id_point("GL086925E27898N")) * 1000
fixed.append(point_row("chokarma_tsho", "Chokarma Tsho", "excluded", "proposed", "GL086922E27899N", HMA_CHOKARMA,
                       f"no GLO lake within {m // 100 * 100:.0f} m of HMA GF_ID 594's lake point (shown); "
                       f"HMA's GL_ID is {id_gap:.0f} m from Imja Tsho's own ICIMOD ID instead",
                       "Undated moraine-collapse outburst (HMA GF_ID 594). Both of HMA's locations fall inside "
                       "Imja Tsho's exclusion zone."))

g = "GLO_86.91386_27.89399"
fixed.append(row("amphulapche", "Amphulapche Lake (likely)", "excluded", "proposed", "", g,
                 f"{dist((lakes[IMJA_GLO][1], lakes[IMJA_GLO][2]), g):.1f} km west-south-west of Imja Tsho's GLO centroid; "
                 "its maximum extent matches the 0.12 km² Haritashya et al. (2018) give for October 2014; confirm on imagery",
                 "Inside Imja Tsho's exclusion zone."))

near_purepu = max((lakes[k][4] for k in lakes if dist(HMA_PUREPU, k) <= 2), default=0)
fixed.append(point_row("purepu", "Purepu supraglacial lake", "event", "conditional on D-09", "", HMA_PUREPU,
                       f"not mapped in GLO: the largest GLO lake within 2 km of HMA GF_ID 759's lake point (shown) "
                       f"is {near_purepu:.3f} km²",
                       "Ephemeral supraglacial lake; drained 8 July 2025 (HMA GF_ID 759, 638,000 m²). The July 2023 "
                       "drainage rests on the preprint RR cites (RR Appendix A2, L1063)."))

# Training candidates.
anchors = [(float(r["latitude"]), float(r["longitude"])) for r in fixed]
pool = [g for g, (_, la, lo, el, area, _, _, country) in lakes.items()
        if country == "Nepal" and el is not None and el >= MIN_ELEVATION_M and len(annual[g]) >= MIN_YEARS
        and area >= MIN_AREA_KM2 and min(km(la, lo, *p) for p in anchors) > EXCLUSION_KM]
split = statistics.median(lakes[g][3] for g in pool)
strata = collections.defaultdict(list)
for g in pool:
    size = "large" if lakes[g][4] > LARGE_KM2 else "small"
    band = "upper" if lakes[g][3] >= split else "lower"
    feed = "glacier-fed" if lakes[g][5] == "Glacier-fed" else "not glacier-fed"
    strata[f"{size} / {band} / {feed}"].append(g)

training = []
for s in sorted(strata):
    ordered = sorted(strata[s], key=lambda k: hashlib.sha256(k.encode()).hexdigest())
    first = ordered[0]
    second = next((k for k in ordered[1:] if lakes[k][6] != lakes[first][6]), ordered[1] if len(ordered) > 1 else None)
    reserve = next((k for k in ordered if k not in (first, second)), None)
    for g, status in ((first, "candidate"), (second, "candidate"), (reserve, "reserve")):
        if g:
            training.append(row("", "", "training", status, "", g,
                                "GLO lake; add the ICIMOD ID once matched by outline overlap", "", s))

with open(OUT, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(fixed[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(fixed + training)

print(f"pool: {len(pool)} lakes; elevation split (pool median): {split:.0f} m; "
      f"rows: {len(fixed)} fixed, {len(training)} training")
for s in sorted(strata):
    print(f"  {s:34} {len(strata[s]):4} lakes  {dict(collections.Counter(lakes[k][6] for k in strata[s]))}")
