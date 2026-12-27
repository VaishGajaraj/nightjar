"""Have the big tuna net boats gone quiet on public tracking?

    python gapwatch/scripts/quiet_trackers.py --box 130,-20,210,20 --years 2017,2018,2019,2020,2021,2022,2023,2024 \
        --same-boats 2018,2024 --commission WCPFC --local gapwatch/local --out gapwatch/ledger/fishing

A purse seiner is a large boat that circles a school of tuna with a net. Two public records say how
long these boats worked: the hours their trackers (AIS) could be heard, from Global Fishing Watch, and
the fishing days their fleets reported to the regional commission. This puts the two side by side.

- `trackers.csv`, by year: tracked days more than 24 nautical miles from land and nearer than that,
  reported fishing days, and tracked days at sea for each 100 reported fishing days. It is given for the
  whole box and for bands 20 degrees wide, because satellites hear trackers less well in the crowded west.
- `same_boats.csv`: boats heard in the box in both of two years, and how the middle boat's tracked hours
  changed, for net boats and for longliners. Longliners work the same water, so they are the control: if
  satellites had just lost their hearing there, both kinds of boat would fall alike.
- `oceans.csv`: the same net boats' tracked days in other tropical waters, a second control.
- `labels.csv`: tracked days in the box under every label. If net boats had only been filed under another
  label, some other label would have grown by as much as net boats fell.

A quiet tracker is not a crime. Governments follow these boats with a separate system that the public can't
see. Totals only: no boat numbers or positions are written.
"""

from __future__ import annotations

import argparse
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common" / "src"))

import fishing_dark  # noqa: E402
from gapwatch import boundaries  # noqa: E402
from hcommon import fishing, ledger_io  # noqa: E402

NEAR_LAND_NM = 24
BAND = 20
FULL_DAY = 24.0  # a boat heard for less than this in a year is not followed
OCEANS = {"Eastern Pacific": (210, -30, 285, 30), "Atlantic": (290, -30, 380, 30), "Indian Ocean": (30, -30, 115, 30)}
NETS = {k: v for k, v in fishing.TUNA_GEARS.items() if k == "tuna_purse_seines"}


def bands(box) -> list[tuple[str, float, float]]:
    west, _, east, _ = box
    edges = sorted({west, east} | {float(e) for e in range(int(west // BAND + 1) * BAND, int(east), BAND)})
    return [("all", west, east)] + [(f"{a:g} to {b:g}", a, b) for a, b in zip(edges, edges[1:])]


def tracker_rows(years, box, tracked, reported) -> list[dict]:
    """`tracked` maps (year, band, at sea?) to hours; `reported` maps (year, band) to fishing days."""

    rows = []
    for year in years:
        for name, _, _ in bands(box):
            sea, near, days = tracked[(year, name, True)] / 24, tracked[(year, name, False)] / 24, reported[(year, name)]
            rows.append({"year": year, "longitudes": name, "tracked_days_at_sea": round(sea), "tracked_days_near_land": round(near),
                         "reported_fishing_days": round(days), "tracked_per_100_reported": round(100 * sea / days, 1) if days else ""})
    return rows


def label_rows(years, labels: dict) -> list[dict]:
    """`labels` maps (year, label) to hours. Everything that isn't a tuna net boat or a longliner is one row."""

    named = {"tuna_purse_seines": "tuna net boats", "drifting_longlines": "longliners"}
    days = defaultdict(float)
    for (year, label), hours in labels.items():
        days[(year, named.get(label, "every other label"))] += hours / 24
    return [{"year": y, "label": n, "tracked_days": round(days[(y, n)])} for y in years for n in [*named.values(), "every other label"]]


def same_boat_rows(first: dict, last: dict, gears: dict, years) -> list[dict]:
    rows = []
    for kind in ("purse seine", "longline"):
        a = {b: v for b, v in first.items() if gears[b][0] == kind}
        z = {b: v for b, v in last.items() if gears[b][0] == kind}
        both = [b for b in a if b in z and a[b][0] >= FULL_DAY]
        flags = defaultdict(list)
        for boat in both:
            flags["all"].append(boat)
            flags[gears[boat][1]].append(boat)
        for flag, boats in flags.items():
            if flag != "all" and len(boats) < 10:  # too few to say anything about a fleet, or to hide a boat in
                continue
            before, after = statistics.median(a[b][0] for b in boats), statistics.median(z[b][0] for b in boats)
            rows.append({"gear": kind, "flag": flag, "first_year": years[0], "last_year": years[1], "boats_first": len(a) if flag == "all" else "",
                         "boats_last": len(z) if flag == "all" else "", "same_boats": len(boats), "middle_hours_first": round(before),
                         "middle_hours_last": round(after), "change": round(after / before - 1, 3),
                         "share_of_boats_down": round(sum(z[b][0] < a[b][0] for b in boats) / len(boats), 3)})
    return rows


def main(argv=None, *, countries=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--box", required=True)
    parser.add_argument("--years", required=True)
    parser.add_argument("--same-boats", required=True, help="two years, first and last")
    parser.add_argument("--commission", required=True)
    parser.add_argument("--local", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    box = tuple(float(v) for v in args.box.split(","))
    years = [int(y) for y in args.years.split(",")]
    pair = [int(y) for y in args.same_boats.split(",")]
    grid = fishing_dark.Grid(box)
    countries = countries or boundaries.load_countries(args.local / boundaries.cache_name("10m"), resolution="10m")
    _, miles = grid.waters(countries)

    tracked, oceans, labels, world = defaultdict(float), defaultdict(float), defaultdict(float), (0, -30, 360, 30)
    for year in years:
        for row in fishing.effort(fishing.effort_zip(year, args.local), world, gears=None):
            if fishing.in_box(row["lon"], row["lat"], box):
                labels[(year, row["gear"])] += row["tracked"]
            if row["gear"] not in NETS:
                continue
            if fishing.in_box(row["lon"], row["lat"], box):
                at_sea = bool(miles[grid.index(row["lon"], row["lat"])] > NEAR_LAND_NM)
                for name, west, east in bands(box):
                    if west <= row["lon"] < east:
                        tracked[(year, name, at_sea)] += row["tracked"]
            for name, other in OCEANS.items():
                if fishing.in_box(row["lon"], row["lat"], other):
                    oceans[(year, name)] += row["tracked"]
    reported = defaultdict(float)
    for row in fishing.reported_effort(fishing.reported_effort_file(args.local), years, args.commission, "1.1", "FDAYS"):
        west, south, east, north = fishing.square(row["square"])
        if south >= box[1] and north <= box[3]:
            for name, a, b in bands(box):
                if a <= west and east <= b:
                    reported[(row["year"], name)] += row["amount"]
    table = tracker_rows(years, box, tracked, reported)
    for r in table:
        if r["longitudes"] == "all":
            print(r, flush=True)
    ledger_io.write_table(table, args.out / "trackers.csv", list(table[0]))
    seas = [{"year": y, "waters": n, "tracked_days": round(oceans[(y, n)] / 24)} for y in years for n in OCEANS]
    ledger_io.write_table(seas, args.out / "oceans.csv", list(seas[0]))

    kinds = label_rows(years, labels)
    ledger_io.write_table(kinds, args.out / "labels.csv", list(kinds[0]))

    gears = fishing.boat_gears(fishing.boat_list(args.local), {**NETS, "drifting_longlines": "longline"})
    first, last = (fishing.boat_hours(fishing.boat_zip(y, args.local), box, gears) for y in pair)
    same = same_boat_rows(first, last, gears, pair)
    for r in same:
        print(r, flush=True)
    ledger_io.write_table(same, args.out / "same_boats.csv", list(same[0]))
    ledger_io.atomic_write_json(args.out / "trackers_provenance.json", ledger_io.provenance(
        tool="gapwatch/scripts/quiet_trackers.py",
        settings={"box_west_south_east_north": args.box, "years": years, "same_boats": pair, "commission": args.commission, "near_land_nm": NEAR_LAND_NM},
        sources=[{"name": "Global Fishing Watch apparent fishing effort, version 3.0 (by fleet, by boat, and the boat list)",
                  "url": "https://doi.org/10.5281/zenodo.14982712", "licence": "CC BY-NC 4.0"},
                 {"name": "IRD global tuna fishing effort, reported to the commissions (level 0)", "url": "https://doi.org/10.5281/zenodo.20834708"},
                 {"name": "Natural Earth 10m countries", "url": boundaries.NATURAL_EARTH_URLS["10m"], "licence": "public domain"}]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
