"""Test a radar forecast against what the satellites then did.

ESA publishes where its free Sentinel-1 satellites plan to look. `gapwatch plan` turns the plans
into a forecast: which land gets no pass. Once part of the forecast window is over, this script
asks two questions of the live archive (Microsoft Planetary Computer), country by country:

1. Of the land the forecast said would get no pass in the whole window, how much already has one?
   That part of the forecast is already wrong.
2. Of the land the plan said would be looked at by now, how much was not?

    python gapwatch/scripts/forecast_test.py --plans local/plans_17dec --from 2026-12-17 --to 2027-01-03 \\
        --until 2026-12-25 --outlines local/ne_110m_admin_0_countries.geojson --out forecast_test.csv

Put only the plan files that were out when the forecast was made in the plans folder: a later file
would let the forecast see the future. Writes counts per country, never a place on the map.
"""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import date, timedelta
from pathlib import Path

from shapely.geometry import shape
from shapely.strtree import STRtree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common" / "src"))

from gapwatch import boundaries, catalogue, coverage, plans  # noqa: E402

WORLD = (-180, -90, 180, 90)
# Outlines of the same land under a second code in Natural Earth's file, and Antarctica.
SKIP = {"ATA", "SDS", "SAH", "PSX"}


def tally(forecast: list[int], planned: list[int], seen: list[int]) -> dict:
    """Counts of squares: passes forecast in the whole window, planned up to the test day, and
    found in the archive up to the test day, one number per square in each list."""

    dark = [i for i, n in enumerate(forecast) if n == 0]
    due = [i for i, n in enumerate(planned) if n > 0]
    n = len(forecast)
    return {"squares": n, "forecast_no_pass": len(dark), "of_those_already_seen": sum(seen[i] > 0 for i in dark),
            "planned_by_test_day": len(due), "of_those_not_seen": sum(seen[i] == 0 for i in due),
            "share_no_pass_planned": round(1 - len(due) / n, 3), "share_no_pass_archive": round(sum(s == 0 for s in seen) / n, 3)}


def main(argv=None, *, transport=catalogue.default_transport) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--plans", type=Path, required=True)
    p.add_argument("--from", dest="first", type=date.fromisoformat, required=True)
    p.add_argument("--to", dest="last", type=date.fromisoformat, required=True, help="last day of the forecast")
    p.add_argument("--until", type=date.fromisoformat, required=True, help="last day to test, already past")
    p.add_argument("--outlines", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args(argv)
    if a.until >= date.today():
        raise SystemExit("--until must be a day that is over, or scenes still arriving would read as missing")
    read = plans.read_plans(sorted(a.plans.glob("*.kml")))
    late = [x.satellite for x in read if x.published_from.date() > a.first]
    if late or not read:
        raise SystemExit(f"plans missing, or published after the window opened: {', '.join(late) or 'none found'}")
    taken = plans.combine(read)
    whole, so_far = plans.in_window(taken, a.first, a.last), plans.in_window(taken, a.first, a.until)
    archive, day = [], a.first
    while day <= a.until:
        archive += catalogue.search(catalogue.RADAR, WORLD, day, day, transport=transport)[0]
        day += timedelta(days=1)
    # each country only against the footprints that touch it, or every square asks the whole world
    lists = [(items, STRtree([shape(i["geometry"]) for i in items])) for items in (whole, so_far, archive)]
    rows = []
    for iso3, geometry in sorted(boundaries.load_countries(a.outlines).items()):
        cells = [] if iso3 in SKIP else boundaries.grid_cells(geometry, 0.25)
        if cells:
            near = [[items[i] for i in tree.query(geometry.buffer(0.5))] for items, tree in lists]
            rows.append({"iso3": iso3, **tally(*(coverage.looks_per_cell(items, cells) for items in near))})
            print(rows[-1], file=sys.stderr)
    with a.out.open("w", newline="", encoding="utf-8") as handle:
        out = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    print(f"{len(archive)} scenes, {len(rows)} countries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
