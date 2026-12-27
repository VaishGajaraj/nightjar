"""Was the radar gap planned, or are pictures missing from the archive? Ask ESA's own plan files.

Every other count here reads the archive: what Sentinel-1 took. ESA also publishes what it told
each satellite to take. For one window of days this lays both over the same world grid and asks,
place by place: how much had no planned pass, how much has no picture, and are they the same squares?

    python gapwatch/scripts/plan_check.py --cache gapwatch/local/plan_check --outlines gapwatch/local/ne_10m_admin_0_countries.geojson \\
        --zones gapwatch/data/sea_zones.csv --out gapwatch/ledger/plans/past_plans.csv \\
        --lost gapwatch/local/plans_past/Sentinel-1B_MP_20220114T160000_20220203T180000.kml \\
        --window 2022-01-15:2022-02-02:A:gapwatch/local/plans_past/Sentinel-1B_MP_20220114T160000_20220203T180000.kml \\
        --window 2023-01-28:2023-02-15:A:gapwatch/local/plans_past/S1A_MP_USER_20230127T160000_20230216T180000.kml \\
        --window 2026-02-11:2026-03-01:A:gapwatch/local/plans_past/s1a_mp_user_20260210t171627_20260302t194000.kml

A window is first day : last day : whose pictures to count : one plan file. The first window lays
the orders of the satellite that had just failed (B) over the pictures of the one left (A). `--lost`
names that plan again: how much of the land and sea without a picture had B been due to look at?
Writes shares per country or named sea box, never a place.

Written on 26 December 2026 before any of these files was counted (the same day, so not a
registered plan):
- "The gap was planned" holds for a place if at least 90% of the squares with no picture also had
  no planned pass. If more than 10% of them were planned, pictures are missing from the archive.
- Plan and archive agree on a place if the two shares are within 5 points. Over 10 is a disagreement.
- The failed satellite explains the world's gap if its last plan covered at least 80% of the land
  that Sentinel-1A's 2023 plan left out. Under 60% speaks against it.
  Changed after the first run: the same test is also made on land without a picture in January 2022.
- For North Korea the 2026 plan of the same satellite, in the same weeks of the year, is set beside
  the 2023 plan. No result was predicted.
Added after the first run, so it is a finding to test elsewhere, not a test passed: a Sentinel-1
satellite flies the same track again after 12 days. Of the squares due a pass in the window's first
week, how many were due the same track 12 days later? That shows a plan that skips turns.
Only these windows can be tested: ESA's own site no longer lists Sentinel-1A plans from before
February 2026, and the one 2023 file was found through a web search. One 19-day window is not three years.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
sys.path.insert(0, str(HERE.parents[1] / "common" / "src"))

from gapwatch import plans  # noqa: E402


def neighbour(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# Guam and Micronesia are one square each on this land grid, so only the sea box around Guam is used.
PLACES = ("PRK", "CHN", "SDN", "TCD", "LBY", "SSD", "RUS", "UKR", "KOR", "JPN")
OTHER_CODE = {"SSD": "SDS"}  # Natural Earth's own code for South Sudan
REPEAT_DAYS = 12


def seen(shapes, tree, n: int) -> np.ndarray:
    """True for every square whose centre lies inside at least one of these outlines."""

    import shapely
    out = np.zeros(n, bool)
    if len(shapes):
        shapes = np.array(shapes, dtype=object)
        bad = ~shapely.is_valid(shapes)
        shapes[bad] = shapely.make_valid(shapes[bad])
        for i in range(0, len(shapes), 2000):
            out[tree.query(shapes[i:i + 2000], predicate="intersects")[1]] = True
    return out


def turns(items: list[dict], tree, n: int, first: date, last: date) -> tuple[np.ndarray, np.ndarray]:
    """Two marks per square: due a pass on a day whose next turn, 12 days on, still falls in the
    window; and for at least one of those passes, due the same track again at that next turn."""

    import shapely
    from shapely.geometry import shape
    due, again, on = np.zeros(n, bool), np.zeros(n, bool), {}
    for item in items:
        outline = shapely.make_valid(shape(item["geometry"]))
        on.setdefault((item["pass"][2], item["day"]), set()).update(tree.query(outline, predicate="intersects").tolist())
    for (track, day), squares in on.items():
        if day <= last - timedelta(days=REPEAT_DAYS) and squares:
            due[list(squares)] = True
            for shift in (-1, 0, 1):  # a pass near midnight can change day
                next_turn = squares & on.get((track, day + timedelta(days=REPEAT_DAYS + shift)), set())
                again[list(next_turn)] = True
    return due, again


def compare(planned, taken, lost, mine, weight, due=None, repeated=None) -> dict:
    """Shares for one place. `planned`, `taken` and `lost` say, for each square, whether it was in the
    plan, in the archive, and in the failed satellite's last plan. `due` and `repeated`: in the plan's
    first week, and in it again on the same track 12 days later."""

    def share(mask, among):
        total = weight[among].sum()
        return round(float(weight[among & mask].sum() / total), 3) if total else ""
    return {"squares": int(mine.sum()), "no_planned_pass": share(~planned, mine), "no_picture": share(~taken, mine),
            "same_answer": share(planned == taken, mine), "no_picture_and_not_planned": share(~planned, mine & ~taken),
            "planned_but_no_picture": share(~taken, mine & planned),
            "no_picture_but_on_lost_plan": "" if lost is None else share(lost, mine & ~taken),
            "first_week_planned_again_12_days_on": "" if due is None else share(repeated, mine & due)}


def main(argv=None) -> int:
    import shapely
    from shapely.geometry import shape
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--cache", type=Path, required=True, help="git-ignored folder for the grid")
    p.add_argument("--outlines", type=Path, required=True)
    p.add_argument("--zones", type=Path, required=True)
    p.add_argument("--window", action="append", required=True, help="first day:last day:satellite letter:plan file")
    p.add_argument("--lost", type=Path, help="plan file of the satellite that failed")
    p.add_argument("--places", default=",".join(PLACES))
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args(argv)
    recount, sea = neighbour("world_recount"), neighbour("sea_ledger")
    g = recount.grid(a.cache, a.outlines)
    n, weight, land = len(g["x"]), np.cos(np.radians(g["y"])), g["iso"] != ""
    tree = shapely.STRtree(shapely.points(g["x"], g["y"]))
    masks = {"WORLD": land, **{c: g["iso"] == OTHER_CODE.get(c, c) for c in a.places.split(",")}}
    for z in sea.load_zones(a.zones):
        masks[z["id"]] = (~land & (g["x"] > z["west"]) & (g["x"] < z["east"]) & (g["y"] > z["south"]) & (g["y"] < z["north"]))
    lost = None
    if a.lost:
        lost = seen([shape(d["geometry"]) for d in plans.combine(plans.read_plans([a.lost]))], tree, n)
    rows = []
    for text in a.window:
        first, last, letter, path = text.split(":", 3)
        first, last = date.fromisoformat(first), date.fromisoformat(last)
        plan = plans.read_plan(Path(path).read_bytes(), name=path)
        if plans.holes([plan], first, last):
            raise SystemExit(f"{path} does not cover {first} to {last}")
        items = plans.in_window(plans.combine([plan]), first, last)
        planned = seen([shape(d["geometry"]) for d in items], tree, n)
        due, repeated = turns(items, tree, n, first, last)
        archive, day = {}, first
        while day <= last:
            archive.update(recount.scenes(day, day))
            day += timedelta(days=1)
        own = [s[3] for s in archive.values() if s[0] == letter.lower()]
        print(f"{first} to {last}: {len(items)} datatakes planned for {plan.satellite}, {len(own)} of {len(archive)} scenes are by S1{letter}", file=sys.stderr)
        taken = seen(own, tree, n)
        for place, mine in masks.items():
            rows.append({"plan_of": plan.satellite, "pictures_by": f"S1{letter}", "from": first, "to": last, "place": place,
                         **compare(planned, taken, lost, mine, weight, due, repeated)})
    with a.out.open("w", newline="", encoding="utf-8") as handle:
        out = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
