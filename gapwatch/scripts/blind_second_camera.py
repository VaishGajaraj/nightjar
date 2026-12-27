"""Check the camera half of the blind ledger with another camera and another catalogue.

    python gapwatch/scripts/blind_second_camera.py --local gapwatch/local \\
        [--google-index g.csv] --out gapwatch/ledger/blind/second_camera.csv

The ledger counts clear days from Europe's Sentinel-2, as listed by Microsoft. This counts,
for Guyana, Venezuela, Angola and Colombia, in every quarter of 2022 to 2024:

- Landsat 8 and 9, run by NASA and the US Geological Survey: another camera on other
  satellites, with its own cloud figure. They pass about every 8 days, not every 5. Landsat 7
  is left out, because its pictures have had stripes missing since 2003.
- with --google-index, Sentinel-2 again from the list Google keeps of the original files.
  That is the same camera and another keeper, with the cloud figure ESA gave the original
  file. Google's list ends in August 2024. To make the file, keep the lines of
  https://storage.googleapis.com/gcp-public-data-sentinel-2/index.csv.gz (3.9 GB) that touch
  the four countries in 2022 to 2024.

Written on 26 December 2026, before any Landsat scene or any line of Google's list was
counted. "Blind" is fewer than 3 radar passes and fewer than 3 clear photo days in a quarter.

- The picture stands if, in a country's worst quarter, counting Landsat days as well takes
  away less than a quarter of the blind share.
- The claim needs new words if it takes away more than half. "Free photo" would then have to
  say "Sentinel-2 photo", with the lower figure beside it.
- In between: keep the claim and give both figures.
- Google's list agrees if the blind share from it is within 5 points in each worst quarter.
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from datetime import date
from pathlib import Path

from shapely.geometry import box, mapping

from gapwatch import assess, boundaries, catalogue, coverage
from gapwatch.ledger import QUARTER_MONTHS, quarter_bounds, quarter_of

COUNTRIES = ("AGO", "COL", "GUY", "VEN")
MODERN_LANDSAT = ("landsat-8", "landsat-9")
FIELDS = ["iso3", "year", "quarter", "cells", "radar_dark", "blind", "blind_landsat_instead", "blind_landsat_added",
          "blind_google_list"]


def collect(source, geometry, year: int, *, transport=catalogue.default_transport) -> list[dict]:
    """Every footprint of one source over a country in a year, each once, as the ledger does."""

    items, seen = [], set()
    for area in boundaries.search_boxes(geometry):
        got, _ = catalogue.search_split(source, area, date(year, 1, 1), date(year, 12, 31), transport=transport)
        for item in got:
            key = (item["pass"], json.dumps(item["geometry"], sort_keys=True))
            if key not in seen:
                seen.add(key)
                items.append(item)
    return items


def google_items(path: Path, max_cloud: float = 30.0) -> dict[int, list[dict]]:
    """Clear Sentinel-2 files in Google's list, by year. The list gives a box round each
    file, not its outline, so it can count a little too much ground."""

    by_year = defaultdict(list)
    with open(path, encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if not row["CLOUD_COVER"] or float(row["CLOUD_COVER"]) > max_cloud:
                continue
            w, e, s, n = (float(row[k]) for k in ("WEST_LON", "EAST_LON", "SOUTH_LAT", "NORTH_LAT"))
            day, craft = row["SENSING_TIME"][:10], row["PRODUCT_ID"][:3].lower()
            by_year[int(day[:4])].append({"day": day, "pass": (day, craft), "platform": craft,
                                          "geometry": mapping(box(w, s, e, n))})
    return dict(by_year)


def quarter_row(cells, radar, sentinel, landsat, google, minimum: int) -> dict:
    """The shares for one quarter, from the footprints that fall in it."""

    r, s, l = (coverage.looks_per_cell(items, cells) for items in (radar, sentinel, landsat))
    both = coverage.looks_per_cell(sentinel + landsat, cells)
    row = {"cells": len(cells), "radar_dark": round(sum(c < minimum for c in r) / len(cells), 3),
           "blind": assess.joint_blind_share(r, s, minimum),
           "blind_landsat_instead": assess.joint_blind_share(r, l, minimum),
           "blind_landsat_added": assess.joint_blind_share(r, both, minimum), "blind_google_list": ""}
    if google is not None:
        row["blind_google_list"] = assess.joint_blind_share(r, coverage.looks_per_cell(google, cells), minimum)
    return row


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--local", type=Path, required=True)
    ap.add_argument("--google-index", type=Path)
    ap.add_argument("--countries", default=",".join(COUNTRIES))
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    outlines = boundaries.load_countries(a.local / "ne_110m_admin_0_countries.geojson")
    google = google_items(a.google_index) if a.google_index else {}
    last_google = max((i["day"] for items in google.values() for i in items), default="")
    rows = []
    for iso3 in a.countries.split(","):
        geometry = outlines[iso3]
        cells = boundaries.grid_cells(geometry, 0.25)
        for year in (2022, 2023, 2024):
            radar, sentinel, landsat = (collect(s, geometry, year) for s in
                                        (catalogue.RADAR, catalogue.OPTICAL, catalogue.LANDSAT))
            landsat = [i for i in landsat if i["platform"] in MODERN_LANDSAT]
            for quarter in QUARTER_MONTHS:
                start, end = quarter_bounds(year, quarter)
                pick = lambda items: [i for i in items if i["day"] and quarter_of(i["day"]) == quarter]  # noqa: E731, B023
                listed = pick(google.get(year, [])) if last_google >= end.isoformat() else None
                rows.append({"iso3": iso3, "year": year, "quarter": quarter,
                             **quarter_row(cells, pick(radar), pick(sentinel), pick(landsat), listed,
                                           assess.minimum_looks((end - start).days + 1))})
                print(rows[-1], flush=True)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
