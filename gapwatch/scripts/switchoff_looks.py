"""When a fishing boat's tracker went quiet, was free radar looking?

    python gapwatch/scripts/switchoff_looks.py --regions gapwatch/data/fishing_regions.csv \
        --belt "Pacific tuna belt" --local gapwatch/local --out gapwatch/ledger/fishing

Takes the 55,368 times in 2017 to 2019 when a published study judged that a fishing boat had
probably switched its tracker (AIS) off, and checks each against every picture from Europe's
free radar (Sentinel-1). Three questions per event, strictest first:

- `on_path`: did a picture taken during the gap cover the spot where the boat would have been, on a
  straight line at a steady speed from where it vanished to where it came back?
- `within_60_miles`: did any picture taken during the gap come within 54 nautical miles (0.9 degrees)
  of that line? This allows for a boat that didn't go straight.
- `start_seen_that_year`: was the spot where it vanished pictured even once that calendar year?

`switchoffs.csv` has one row per region. `switchoff_rates.csv` has the belt's events per 1,000 hours
of tracking, by flag and gear, so a big fleet doesn't look worse only because it is big. A switch-off is
a judgement by the study's method, not proof, and it is not a crime by itself. Totals only: no boats
or positions are written.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common" / "src"))

import numpy as np  # noqa: E402
import shapely  # noqa: E402

import fishing_dark  # noqa: E402
from gapwatch import boundaries, catalogue  # noqa: E402
from hcommon import fishing, ledger_io  # noqa: E402

YEARS = (2017, 2018, 2019)
NEAR = 0.9  # degrees
OFFSHORE_NM = 50  # the study left out everything nearer land than this
MIN_HOURS = 20_000  # tracked hours a fleet needs before its rate is written down


def looks(events: list[dict], items: list[dict], west: float = 0.0) -> dict[str, np.ndarray]:
    """For each event, the three answers above."""

    outlines = np.array([fishing_dark.unwrap(i["geometry"], west) for i in items], dtype=object)
    when = np.array([datetime.fromisoformat(i["time"].replace("Z", "+00:00")).timestamp() for i in items])
    years = np.array([i["time"][:4] for i in items])
    a, b = np.array([e["from"] for e in events], float), np.array([e["to"] for e in events], float)
    # A boat that crossed Greenwich during the gap: carry on past 360 rather than go round the world.
    b[:, 0] += 360 * np.round((a[:, 0] - b[:, 0]) / 360)
    start, end = np.array([e["start"] for e in events]), np.array([e["end"] for e in events])
    out = {k: np.zeros(len(events), bool) for k in ("on_path", "within_60_miles", "start_seen_that_year")}
    if not items:
        return out
    tree = shapely.STRtree(outlines)
    lines = shapely.linestrings(np.stack([a, b], axis=1))
    event, scene = tree.query(shapely.buffer(lines, NEAR), predicate="intersects")
    during = (when[scene] >= start[event]) & (when[scene] <= end[event])
    event, scene = event[during], scene[during]
    out["within_60_miles"][event] = True
    part = ((when[scene] - start[event]) / np.maximum(end[event] - start[event], 1))[:, None]
    spot = a[event] + part * (b[event] - a[event])
    out["on_path"][event[shapely.contains_xy(outlines[scene], spot[:, 0], spot[:, 1])]] = True
    event, scene = tree.query(shapely.points(a), predicate="intersects")
    year = np.array([datetime.fromtimestamp(s, timezone.utc).strftime("%Y") for s in start])
    out["start_seen_that_year"][event[years[scene] == year[event]]] = True
    return out


def rates(events: list[dict], efforts, grid, miles) -> list[dict]:
    hours, count, boats = defaultdict(float), defaultdict(int), defaultdict(set)
    for row in efforts:
        if miles[grid.index(row["lon"], row["lat"])] > OFFSHORE_NM:
            for flag in (row["flag"], "all"):
                hours[(row["gear"], flag)] += row["tracked"]
    for e in events:
        gear = fishing.TUNA_GEARS.get(e["gear"])
        if gear:
            for flag in (e["flag"], "all"):
                count[(gear, flag)] += 1
                boats[(gear, flag)].add(e["boat"])
    return [{"gear": g, "flag": f, "tracked_hours": round(h), "switch_offs": count[(g, f)], "boats_with_one": len(boats[(g, f)]),
             "per_1000_hours": round(1000 * count[(g, f)] / h, 2)} for (g, f), h in hours.items() if h >= MIN_HOURS and g != "pole and line"]


def main(argv=None, *, transport=None, countries=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--regions", type=Path, required=True, help="CSV: name, west, south, east, north, why")
    parser.add_argument("--belt", required=True, help="the region to work out rates by flag for")
    parser.add_argument("--local", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    with args.regions.open(encoding="utf-8") as handle:
        regions = list(csv.DictReader(line for line in handle if not line.startswith("#")))
    path = fishing.switch_off_zip(args.local)
    world = sum(1 for _ in fishing.switch_offs(path, (0, -90, 360, 90)))
    table, belt_events, belt_box = [], None, None
    for region in regions:
        box = tuple(float(region[k]) for k in ("west", "south", "east", "north"))
        events = list(fishing.switch_offs(path, box))
        if box[2] > 360:  # a box over Greenwich: put its eastern half after 360, like the pictures' second copy
            for e in events:
                if e["from"][0] < box[0]:
                    e["from"] = (e["from"][0] + 360, e["from"][1])
        items = [i for year in YEARS for i in fishing_dark.pictures(box, year, "planetary", transport=transport)]
        seen = looks(events, items, box[0])
        table.append({"region": region["name"], "switch_offs": len(events), "share_of_world": round(len(events) / world, 4),
                      "median_hours": round(float(np.median([e["hours"] for e in events])), 1), "radar_pictures": len(items),
                      **{k: round(float(v.mean()), 4) for k, v in seen.items()}})
        print(table[-1], flush=True)
        if region["name"] == args.belt:
            belt_events, belt_box = events, box
    ledger_io.write_table(table, args.out / "switchoffs.csv", list(table[0]))
    if belt_events is not None:
        grid = fishing_dark.Grid(belt_box)
        countries = countries or boundaries.load_countries(args.local / boundaries.cache_name("10m"), resolution="10m")
        _, miles = grid.waters(countries)
        effort = (row for year in YEARS for row in fishing.effort(fishing.effort_zip(year, args.local), belt_box))
        fleet = rates(belt_events, effort, grid, miles)
        ledger_io.write_table(fleet, args.out / "switchoff_rates.csv", list(fleet[0]), sort_key=lambda r: (r["gear"], r["flag"]))
    ledger_io.atomic_write_json(args.out / "switchoffs_provenance.json", ledger_io.provenance(
        tool="gapwatch/scripts/switchoff_looks.py", settings={"years": list(YEARS), "near_degrees": NEAR, "offshore_nm": OFFSHORE_NM,
                                                              "regions": str(args.regions), "belt": args.belt},
        sources=[{"name": "AIS disabling events, Welch and others 2022 (Global Fishing Watch)", "url": "https://doi.org/10.5281/zenodo.6984506"},
                 {"name": "Global Fishing Watch apparent fishing effort, version 3.0", "url": "https://doi.org/10.5281/zenodo.14982712",
                  "licence": "CC BY-NC 4.0"},
                 {"name": "Sentinel-1 picture outlines", "url": catalogue.STAC_SEARCH_URL}]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
