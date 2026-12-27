"""Count the whole world's radar gap again, in a second way that shares no counting code with `gapwatch`.

The ledgers search country by country with coarse outlines. This asks the archive (Microsoft
Planetary Computer) for every Sentinel-1 scene of a quarter, everywhere, and lays them over one
world grid with fine outlines (Natural Earth 1:10m). A square counts if its centre is on land, and
counts by its true size. A pass is one satellite on one numbered orbit. If both ways give the same
share, the share does not come from a mistake in either.

    python gapwatch/scripts/world_recount.py count --outlines local/ne_10m_admin_0_countries.geojson \\
        --cache local/recount 2019Q1 2019Q2 ...            # about a minute and 100 MB a quarter
    python gapwatch/scripts/world_recount.py shares --cache local/recount --out gapwatch/ledger/world/recount.csv
    python gapwatch/scripts/world_recount.py who --cache local/recount --out gapwatch/ledger/world/who_covered.csv
    python gapwatch/scripts/world_recount.py people --cache local/recount --population local/kontur.gpkg \\
        --out gapwatch/ledger/people/second_map.csv

`who` asks why land was dark in July to September 2023: was it land that only the failed satellite,
Sentinel-1B, had been covering in the same months of 2021, or land that Sentinel-1A had been covering
by itself and then stopped? `who-quarters` asks it for every quarter from 2022 to early 2025. `people` lays Kontur's free population map (hexagons a few km across,
from the UN's Humanitarian Data Exchange) over the same squares, to check the count made with the
EU's map. The cache stays in a git-ignored folder. The tables hold shares per
quarter or per country, never a place.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common" / "src"))
from hcommon.http import fetch  # noqa: E402

SEARCH = "https://planetarycomputer.microsoft.com/api/stac/v1/search"
FIELDS = {"include": ["id", "geometry", "properties.datetime", "properties.platform", "properties.sat:absolute_orbit",
                      "properties.sar:instrument_mode"], "exclude": ["assets", "links", "bbox", "stac_extensions"]}
CELL, SOUTH, NORTH = 0.25, -60, 84
DARK = 3


def scenes(first: date, last: date) -> dict:
    """Every scene of these days: id -> (satellite letter, orbit number, mode, outline)."""

    import shapely
    body = {"collections": ["sentinel-1-grd"], "datetime": f"{first}T00:00:00Z/{last}T23:59:59Z", "limit": 1000, "fields": FIELDS}
    out = {}
    while True:
        page = json.loads(fetch(SEARCH, body=json.dumps(body).encode(), headers={"Content-Type": "application/json"}, retries=6, timeout=120))
        for f in page["features"]:
            p = f["properties"]
            out[f["id"]] = (p["platform"][-1].lower(), p["sat:absolute_orbit"], p.get("sar:instrument_mode"),
                            shapely.from_geojson(json.dumps(f["geometry"])))
        after = [link for link in page.get("links", []) if link.get("rel") == "next"]
        if not after:
            return out
        body = {**body, **after[0].get("body", {})}


def grid(cache: Path, outlines: Path | None) -> dict:
    """Square centres and the country each one is in ('' at sea). Antarctica is left out."""

    import shapely
    from shapely.geometry import shape
    saved = cache / "grid.npz"
    if not saved.exists():
        x, y = np.meshgrid(np.arange(-180, 180, CELL) + CELL / 2, np.arange(SOUTH, NORTH, CELL) + CELL / 2)
        points = shapely.points(x.ravel(), y.ravel())
        tree, own = shapely.STRtree(points), np.full(len(points), "", dtype="U3")
        for f in json.loads(outlines.read_text(encoding="utf-8"))["features"]:
            if f["properties"]["ADM0_A3"] != "ATA":
                own[tree.query(shape(f["geometry"]), predicate="contains")] = f["properties"]["ADM0_A3"]
        cache.mkdir(parents=True, exist_ok=True)
        np.savez(saved, x=x.ravel(), y=y.ravel(), iso=own)
    return dict(np.load(saved))


def count(quarter: str, cache: Path, g: dict) -> None:
    """Passes over every square in one quarter: all, in the land mode only, and by Sentinel-1A only."""

    import shapely
    year, q = int(quarter[:4]), int(quarter[-1])
    first, last = date(year, 3 * q - 2, 1), date(year + (q == 4), 3 * q % 12 + 1, 1) - timedelta(days=1)
    windows = [(first + timedelta(days=i), min(first + timedelta(days=i + 3), last)) for i in range(0, (last - first).days + 1, 4)]
    found = {}
    with ThreadPoolExecutor(6) as pool:
        for part in pool.map(lambda w: scenes(*w), windows):
            found.update(part)
    rows = list(found.values())
    shapes = np.array([r[3] for r in rows], dtype=object)
    bad = ~shapely.is_valid(shapes)
    shapes[bad] = shapely.make_valid(shapes[bad])
    number = {}
    of = np.array([number.setdefault(r[:2], len(number)) for r in rows])
    by_a, land_mode = np.array([k[0] == "a" for k in number]), np.array([r[2] == "IW" for r in rows])
    tree, n = shapely.STRtree(shapely.points(g["x"], g["y"])), len(g["x"])
    hits = [tree.query(shapes[i:i + 5000], predicate="intersects") + np.array([[i], [0]]) for i in range(0, len(shapes), 5000)]
    scene, square = np.concatenate(hits, axis=1)

    def passes(keep):
        return np.unique(of[scene[keep]].astype(np.int64) * n + square[keep])
    every, land = passes(np.ones(len(scene), bool)), passes(land_mode[scene])
    tally = lambda keys: np.bincount(keys % n, minlength=n).astype(np.uint16)  # noqa: E731
    np.savez_compressed(cache / f"{quarter}.npz", all=tally(every), iw=tally(land), a=tally(every[by_a[every // n]]), scenes=len(rows))
    print(quarter, len(rows), "scenes", len(number), "passes", flush=True)


def share(mask, among, weight) -> float:
    total = weight[among].sum()
    return round(float(weight[among & mask].sum() / total), 4) if total else 0.0


def shares(cache: Path, g: dict) -> list[dict]:
    weight, land, out = np.cos(np.radians(g["y"])), g["iso"] != "", []
    for path in sorted(cache.glob("20*Q*.npz")):
        c = np.load(path)
        out.append({"year": path.stem[:4], "quarter": path.stem[-1], "scenes": int(c["scenes"]),
                    "share_dark": share(c["all"] < DARK, land, weight), "share_none": share(c["all"] == 0, land, weight),
                    "share_dark_land_mode": share(c["iw"] < DARK, land, weight)})
    return out


def who(before: dict, after: dict, g: dict, least: float = 0.05, squares: int = 20) -> list[dict]:
    """Of the land dark in `after`: covered in `before` only with 1B's help, by 1A alone, or already dark.
    The world, then each country with at least `least` of its land dark and `squares` squares."""

    weight, land, dark = np.cos(np.radians(g["y"])), g["iso"] != "", after["all"] < DARK
    alone, both = before["a"] >= DARK, before["all"] >= DARK
    out = []
    for iso3 in ["WORLD", *sorted(set(g["iso"][land]))]:
        mine = land if iso3 == "WORLD" else g["iso"] == iso3
        if iso3 != "WORLD" and (mine.sum() < squares or share(dark, mine, weight) < least):
            continue
        out.append({"iso3": iso3, "squares": int(mine.sum()), "dark_2023": share(dark, mine, weight),
                    "dark_that_needed_1b": share(both & ~alone, mine & dark, weight),
                    "dark_that_1a_had_covered": share(alone, mine & dark, weight),
                    "dark_already_in_2021": share(~both, mine & dark, weight),
                    "of_1a_land_now_dark": share(dark, mine & alone, weight)})
    return out


def who_by_quarter(cache: Path, g: dict, codes=("WORLD", "RUS", "CHN", "PRK")) -> list[dict]:
    """The same question for every quarter of the gap, each set beside the same months of 2021."""

    weight, land, out = np.cos(np.radians(g["y"])), g["iso"] != "", []
    for path in [p for p in sorted(cache.glob("20*Q*.npz")) if "2022Q1" <= p.stem <= "2025Q1"]:
        before, dark = np.load(cache / f"2021{path.stem[4:]}.npz"), np.load(path)["all"] < DARK
        alone, both = before["a"] >= DARK, before["all"] >= DARK
        for iso3 in codes:
            mine = land if iso3 == "WORLD" else g["iso"] == iso3
            out.append({"iso3": iso3, "year": path.stem[:4], "quarter": path.stem[-1], "dark": share(dark, mine, weight),
                        "dark_that_needed_1b": share(both & ~alone, mine & dark, weight),
                        "dark_that_1a_had_covered": share(alone, mine & dark, weight),
                        "dark_already_in_2021": share(~both, mine & dark, weight)})
    return out


def hexagons(path: Path) -> tuple:
    """Middle point and people of every hexagon in Kontur's GeoPackage (Web Mercator)."""

    import sqlite3

    import shapely
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    table, column = db.execute("select table_name, column_name from gpkg_geometry_columns").fetchone()
    blobs, people = zip(*db.execute(f'select "{column}", population from "{table}"'))
    header = lambda b: 8 + {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[(b[3] >> 1) & 7]  # noqa: E731
    middle = shapely.centroid(shapely.from_wkb([b[header(b):] for b in blobs]))
    lon = np.degrees(shapely.get_x(middle) / 6378137)
    lat = np.degrees(2 * np.arctan(np.exp(shapely.get_y(middle) / 6378137)) - np.pi / 2)
    return lon, lat, np.array(people, float)


def people(cache: Path, g: dict, population: tuple, codes=("CHN", "RUS", "BRA", "SDN", "AGO", "PRK")) -> list[dict]:
    """People in dark squares per quarter, for the world and a few countries, with the map's people held still."""

    lon, lat, n = population
    wide = round(360 / CELL)
    row = np.floor((lat - SOUTH) / CELL).astype(int)
    fits = (row >= 0) & (row < round((NORTH - SOUTH) / CELL))
    square = row[fits] * wide + np.floor((lon[fits] + 180) / CELL).astype(int) % wide
    here, out = np.bincount(square, weights=n[fits], minlength=len(g["x"])), []
    for path in sorted(cache.glob("20*Q*.npz")):
        dark = np.load(path)["all"] < DARK
        for iso3 in ("WORLD", *codes):
            mine = np.ones(len(dark), bool) if iso3 == "WORLD" else g["iso"] == iso3
            out.append({"iso3": iso3, "year": path.stem[:4], "quarter": path.stem[-1], "people": round(here[mine].sum()),
                        "people_dark": round(here[mine & dark].sum()), "share_people_dark": round(here[mine & dark].sum() / here[mine].sum(), 4)})
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("step", choices=["count", "shares", "who", "who-quarters", "people"])
    p.add_argument("quarters", nargs="*", help="for count: 2019Q1 2019Q2 ...")
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--outlines", type=Path)
    p.add_argument("--population", type=Path, help="for people: Kontur's GeoPackage")
    p.add_argument("--out", type=Path)
    a = p.parse_args(argv)
    g = grid(a.cache, a.outlines)
    if a.step == "count":
        for quarter in a.quarters:
            if not (a.cache / f"{quarter}.npz").exists():
                count(quarter, a.cache, g)
        return 0
    if a.step == "shares":
        rows = shares(a.cache, g)
    elif a.step == "who-quarters":
        rows = who_by_quarter(a.cache, g)
    elif a.step == "people":
        rows = people(a.cache, g, hexagons(a.population))
    else:
        rows = who(*(dict(np.load(a.cache / f"{q}.npz")) for q in ("2021Q3", "2023Q3")), g)
    with a.out.open("w", newline="", encoding="utf-8") as handle:
        out = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
