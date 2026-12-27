"""How much tuna fishing happens where free radar never looked?

    python gapwatch/scripts/fishing_dark.py --box 130,-20,210,20 --years 2022,2023,2024 \
        --local gapwatch/local --out gapwatch/ledger/fishing

Lays two public records of fishing over the outlines of Europe's free radar pictures
(Sentinel-1). For each 0.25 degree square (about 28 km) it asks whether the archive holds even
one picture of the square's middle that year. Then it adds up:

- `effort.csv`: hours of tracked fishing (Global Fishing Watch, from ships' AIS signals) in squares
  with no picture all year, by year, gear, flag and whose waters;
- `catch.csv`: tonnes of tuna reported to the regional commission, by 5 degree square. The report
  doesn't say where in a square the fish were caught. So three shares are given: `none_seen` is the
  catch from squares where no part of the sea was pictured (true wherever the boats were),
  `even` spreads the catch evenly over each square's sea, and `some_unseen` is the catch from squares
  with at least one unpictured patch (the most it could be).

Whose waters: the nearest land within 200 nautical miles, from Natural Earth's detailed outlines.
That is close to the legal zones but is not a legal boundary.

Any box works; longitudes run 0 to 360. `--archive asf-all` counts from NASA's copy instead.
Output is totals only: no boats, positions or pictures.
"""

from __future__ import annotations

import argparse
import math
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common" / "src"))

import numpy as np  # noqa: E402
import shapely  # noqa: E402
from shapely.affinity import translate  # noqa: E402
from shapely.geometry import Polygon  # noqa: E402

from gapwatch import boundaries, catalogue  # noqa: E402
from hcommon import fishing, ledger_io  # noqa: E402

CELL = 0.25
EARTH_NM = 3440.065
COAST_NM = 2.0  # a square whose middle is nearer land than this is left out of the sea


def unwrap(geometry: dict, west: float = 0.0):
    """An outline with longitudes in 0 to 360, so one that crosses the date line stays whole. One that
    crosses Greenwich is drawn at both ends. One that ends before `west`, the box's own western
    edge, is moved a full turn east, where a box over Greenwich keeps its eastern half."""

    pieces = [geometry["coordinates"]] if geometry["type"] == "Polygon" else geometry["coordinates"]
    shapes = []
    for piece in pieces:
        ring = np.array([(p[0] % 360.0, p[1]) for p in piece[0]])
        if np.ptp(ring[:, 0]) > 180:
            ring[:, 0] = np.where(ring[:, 0] > 180, ring[:, 0] - 360, ring[:, 0])
            shapes += [Polygon(ring + np.array([shift, 0])).buffer(0) for shift in (0, 360)]
        else:
            shapes.append(Polygon(ring).buffer(0))
    return shapely.union_all([translate(s, xoff=360) if s.bounds[2] < west else s for s in shapes if not s.is_empty])


def search_boxes(box) -> list[tuple[float, float, float, float]]:
    """The box as one or two ordinary ones, with longitudes in -180 to 180."""

    west, south, east, north = box
    cuts = [west] + [c for c in (180.0, 360.0) if west < c < east] + [east]
    out = []
    for a, b in zip(cuts, cuts[1:]):
        shift = 360.0 * math.floor((a + 180.0) / 360.0)
        out.append((a - shift, south, b - shift, north))
    return out


def pictures(box, year: int, archive: str, *, transport=None) -> list[dict]:
    """Every radar picture that touches the box in a year, asked for month by month, six at a time."""

    def ask(piece):
        part, month = piece
        first = date(year, month, 1)
        last = date.fromordinal(date(year + month // 12, month % 12 + 1, 1).toordinal() - 1)
        if archive == "planetary":
            return catalogue.search(catalogue.RADAR, part, first, last, transport=transport or catalogue.default_transport)[0]
        return catalogue.search_asf(part, first, last, mission=catalogue.ASF_ARCHIVES[archive], chunk_days=16,
                                    transport=transport or catalogue.asf_transport)[0]

    with ThreadPoolExecutor(6 if archive == "planetary" else 2) as pool:
        return [item for found in pool.map(ask, [(p, m) for p in search_boxes(box) for m in range(1, 13)]) for item in found]


class Grid:
    """0.25 degree squares of a box, each known by its middle."""

    def __init__(self, box):
        self.west, self.south, east, north = box
        self.nx, self.ny = round((east - self.west) / CELL), round((north - self.south) / CELL)
        x, y = np.meshgrid(self.west + CELL * (np.arange(self.nx) + 0.5), self.south + CELL * (np.arange(self.ny) + 0.5))
        self.lon, self.lat = x.ravel(), y.ravel()
        self.area = np.cos(np.radians(self.lat))

    def index(self, lon: float, lat: float) -> int:
        if lon < self.west:
            lon += 360.0
        ix, iy = int((lon - self.west) / CELL), int((lat - self.south) / CELL)
        return min(iy, self.ny - 1) * self.nx + min(ix, self.nx - 1)

    def seen(self, items) -> np.ndarray:
        """True for each square whose middle lies inside at least one picture."""

        out = np.zeros(self.lon.size, bool)
        if items:
            _, hit = shapely.STRtree(shapely.points(self.lon, self.lat)).query(np.array([unwrap(i["geometry"], self.west) for i in items], dtype=object),
                                                                            predicate="contains")
            out[hit] = True
        return out

    def waters(self, countries: dict) -> tuple[np.ndarray, np.ndarray]:
        """(whose waters, nautical miles to land) for each square."""

        points, owner = [], []
        for code, shape in countries.items():
            west, south, east, north = shape.bounds
            if south > self.south + self.ny * CELL + 4 or north < self.south - 4:
                continue
            coast = shapely.get_coordinates(shapely.segmentize(shape.boundary, 0.05))
            lon = coast[:, 0] % 360.0
            near = ((lon > self.west - 4) & (lon < self.west + self.nx * CELL + 4) & (coast[:, 1] > self.south - 4)
                    & (coast[:, 1] < self.south + self.ny * CELL + 4))
            points.append(np.c_[lon, coast[:, 1]][near])
            owner += [code] * int(near.sum())
        if not owner:
            return np.full(self.lon.size, "high seas", dtype=object), np.full(self.lon.size, np.inf)
        land, owner = xyz(*np.vstack(points).T), np.array(owner, dtype=object)
        sea = xyz(self.lon, self.lat)
        best, who = np.empty(len(sea)), np.empty(len(sea), int)
        for start in range(0, len(sea), 512):
            likeness = sea[start:start + 512] @ land.T
            who[start:start + 512] = likeness.argmax(1)
            best[start:start + 512] = likeness.max(1)
        miles = np.arccos(np.clip(best, -1, 1)) * EARTH_NM
        return np.where(miles <= 200, owner[who], "high seas"), miles


def xyz(lon, lat) -> np.ndarray:
    lon, lat = np.radians(lon), np.radians(lat)
    return np.c_[np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)]


def effort_rows(year: int, rows, grid: Grid, seen, waters) -> list[dict]:
    totals = defaultdict(lambda: [0.0, 0.0])
    for row in rows:
        if row["fishing"] <= 0:
            continue
        cell = grid.index(row["lon"], row["lat"])
        for key in (("all", "all", "all"), (row["gear"], "all", "all"), ("all", row["flag"], "all"), ("all", "all", str(waters[cell]))):
            totals[key][0] += row["fishing"]
            totals[key][1] += row["fishing"] * (not seen[cell])
    return [{"year": year, "gear": g, "flag": f, "waters": w, "fishing_hours": round(h, 1), "hours_no_picture": round(d, 1),
             "share_no_picture": round(d / h, 4)} for (g, f, w), (h, d) in totals.items()]


def catch_rows(catch, box, grid: Grid, seen: dict, miles) -> list[dict]:
    sea, share = miles > COAST_NM, {}
    totals = defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])
    for row in catch:
        west, south, east, north = fishing.square(row["square"])
        if west < grid.west:
            west, east = west + 360, east + 360
        if not (west >= box[0] and east <= box[2] and south >= box[1] and north <= box[3]):
            continue
        key = (row["year"], row["square"])
        if key not in share:
            inside = sea & (grid.lon > west) & (grid.lon < east) & (grid.lat > south) & (grid.lat < north)
            area = grid.area[inside]
            share[key] = float((area * ~seen[row["year"]][inside]).sum() / area.sum()) if inside.any() else float("nan")
        dark = share[key]
        for gear in ("all", {"01": "purse seine", "09": "line"}.get(row["gear"][:2], "other")):
            entry = totals[(row["year"], gear)]
            if dark == dark:
                entry[0] += row["tonnes"]
                entry[1] += row["tonnes"] * (dark == 1.0)
                entry[2] += row["tonnes"] * dark
                entry[3] += row["tonnes"] * (dark > 0)
    return [{"year": y, "gear": g, "tonnes": round(t), "none_seen": round(a / t, 4), "even": round(b / t, 4), "some_unseen": round(c / t, 4)}
            for (y, g), (t, a, b, c) in totals.items() if t]


def main(argv=None, *, transport=None, countries=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--box", required=True, help="west,south,east,north with longitudes 0 to 360")
    parser.add_argument("--years", required=True, help="comma-separated")
    parser.add_argument("--archive", choices=["planetary", "asf-all"], default="planetary")
    parser.add_argument("--commission", default="", help="also count reported tuna catch from this commission, e.g. WCPFC")
    parser.add_argument("--local", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)

    box = tuple(float(v) for v in args.box.split(","))
    years = [int(y) for y in args.years.split(",")]
    grid = Grid(box)
    countries = countries or boundaries.load_countries(args.local / boundaries.cache_name("10m"), resolution="10m")
    waters, miles = grid.waters(countries)
    effort, seen, counts = [], {}, {}
    for year in years:
        items = pictures(box, year, args.archive, transport=transport)
        seen[year], counts[str(year)] = grid.seen(items), len(items)
        effort += effort_rows(year, fishing.effort(fishing.effort_zip(year, args.local), box), grid, seen[year], waters)
        whole = next(r for r in effort if r["year"] == year and (r["gear"], r["flag"], r["waters"]) == ("all", "all", "all"))
        print(f"{year}: {len(items)} pictures, {whole['share_no_picture']:.1%} of {whole['fishing_hours']:,.0f} fishing hours where none was taken",
              flush=True)
    ledger_io.write_table(effort, args.out / "effort.csv", list(effort[0]), sort_key=lambda r: (r["year"], r["gear"], r["flag"], r["waters"]))
    sources = [{"name": "Global Fishing Watch apparent fishing effort, version 3.0", "url": "https://doi.org/10.5281/zenodo.14982712",
                "licence": "CC BY-NC 4.0"},
               {"name": "Sentinel-1 picture outlines", "url": catalogue.STAC_SEARCH_URL if args.archive == "planetary" else catalogue.ASF_SEARCH_URL,
                "pictures": counts},
               {"name": "Natural Earth 10m countries", "url": boundaries.NATURAL_EARTH_URLS["10m"], "licence": "public domain"}]
    if args.commission:
        rows = (r for r in fishing.tuna_catch(fishing.catch_zip(args.local), set(years)) if r["commission"] == args.commission)
        table = catch_rows(rows, box, grid, seen, miles)
        ledger_io.write_table(table, args.out / "catch.csv", list(table[0]), sort_key=lambda r: (r["year"], r["gear"]))
        for r in table:
            if r["gear"] == "all":
                print(f"{r['year']}: {r['tonnes']:,} t; unseen squares {r['none_seen']:.1%}, spread evenly {r['even']:.1%}, at most {r['some_unseen']:.1%}")
        sources.append({"name": "FIRMS global monthly tuna catches (level 0)", "url": "https://doi.org/10.5281/zenodo.21115261"})
    ledger_io.atomic_write_json(args.out / "provenance.json", ledger_io.provenance(
        tool="gapwatch/scripts/fishing_dark.py", settings={"box_west_south_east_north": args.box, "years": years, "archive": args.archive,
                                                           "cell_degrees": CELL, "commission": args.commission}, sources=sources))
    return 0


if __name__ == "__main__":
    sys.exit(main())
