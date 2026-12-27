"""Why does the blind share change when Google's list of Sentinel-2 is used, not Microsoft's?

    python gapwatch/scripts/blind_cloud_figure.py --local gapwatch/local \\
        --google-index g.csv --out gapwatch/ledger/blind/cloud_figure.csv

Written on 26 December 2026, after blind_second_camera.py showed a gap between the two lists.
It was not planned. For the worst quarter of each of the four countries it matches every
picture in one list to the same picture in the other (day, satellite, map tile). Then it
swaps one thing at a time: the cloud figure, the outline, and the pictures only Google has.

ESA gives a cloud figure twice: once with the original picture (Google's list) and once with
the version corrected for haze (Microsoft's list). The two figures come from different tests.
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path

from shapely.geometry import box, mapping

from gapwatch import assess, boundaries, catalogue, coverage
from gapwatch.ledger import quarter_bounds

WORST = (("GUY", 2023, 2), ("VEN", 2024, 2), ("AGO", 2023, 1), ("COL", 2022, 2))
LIMIT = 30.0


def microsoft(geometry, start, end) -> dict:
    """(day, satellite, tile) to [(cloud, outline)], with no limit on cloud."""

    found = defaultdict(list)
    for area in boundaries.search_boxes(geometry):
        body = {"collections": ["sentinel-2-l2a"], "bbox": list(area), "limit": 1000,
                "datetime": f"{start}T00:00:00Z/{end}T23:59:59Z"}
        while body:
            page = json.loads(catalogue.default_transport(catalogue.STAC_SEARCH_URL, json.dumps(body).encode()))
            for f in page["features"]:
                p = f["properties"]
                found[(p["datetime"][:10], p["platform"].lower()[-2:], p["s2:mgrs_tile"])].append(
                    (p["eo:cloud_cover"], f["geometry"]))
            more = next((k for k in page.get("links", []) if k["rel"] == "next" and "body" in k), None)
            body = {**body, **more["body"]} if more else None
    return dict(found)


def google(path: Path, bounds, start, end) -> dict:
    """The same from Google's list. It gives a box round each picture, not its outline."""

    west, south, east, north = bounds
    found = defaultdict(list)
    with open(path, encoding="utf-8", newline="") as handle:
        for r in csv.DictReader(handle):
            day = r["SENSING_TIME"][:10]
            w, e, s, n = (float(r[k]) for k in ("WEST_LON", "EAST_LON", "SOUTH_LAT", "NORTH_LAT"))
            if start <= day <= end and e >= west and w <= east and n >= south and s <= north:
                found[(day, r["PRODUCT_ID"][1:3].lower(), r["MGRS_TILE"])].append(
                    (float(r["CLOUD_COVER"]), mapping(box(w, s, e, n))))
    return dict(found)


def compare(ours: dict, theirs: dict, radar_counts: list[int], cells: list, minimum: int = 3) -> dict:
    """Counts of matched pictures, and the blind share as each thing is swapped."""

    both = ours.keys() & theirs.keys()
    least = lambda table, key: min(cloud for cloud, _ in table[key])  # noqa: E731

    def blind(keys, cloud_from, outline_from) -> float:
        items = [{"pass": key[:2], "geometry": shape} for key in keys if least(cloud_from, key) <= LIMIT
                 for _, shape in outline_from[key]]
        return assess.joint_blind_share(radar_counts, coverage.looks_per_cell(items, cells), minimum)

    joined = {**theirs, **ours}
    return {"pictures_in_both": len(both), "only_microsoft": len(ours) - len(both), "only_google": len(theirs) - len(both),
            "median_cloud_microsoft": round(statistics.median(least(ours, k) for k in both), 1),
            "median_cloud_google": round(statistics.median(least(theirs, k) for k in both), 1),
            "clear_microsoft": sum(least(ours, k) <= LIMIT for k in both),
            "clear_google": sum(least(theirs, k) <= LIMIT for k in both),
            "blind_as_published": blind(ours, ours, ours),
            "blind_with_googles_extra_pictures": blind(joined, joined, joined),
            "blind_with_googles_cloud_figure": blind(both, theirs, ours)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--local", type=Path, required=True)
    ap.add_argument("--google-index", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    outlines, rows = boundaries.load_countries(a.local / "ne_110m_admin_0_countries.geojson"), []
    for iso3, year, quarter in WORST:
        shape, (start, end) = outlines[iso3], quarter_bounds(year, quarter)
        cells, radar = boundaries.grid_cells(shape, 0.25), []
        for area in boundaries.search_boxes(shape):
            radar += catalogue.search_split(catalogue.RADAR, area, start, end)[0]
        rows.append({"iso3": iso3, "year": year, "quarter": quarter, **compare(
            microsoft(shape, start, end), google(a.google_index, shape.bounds, start.isoformat(), end.isoformat()),
            coverage.looks_per_cell(radar, cells), cells)})
        print(rows[-1], flush=True)
    with open(a.out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
