"""Added after the planned run: the search with every clue a perfect analyst could name.

    python scripts/all_clues.py --events /path/to/events.csv --out results/

The planned evaluation (evaluate.py) gives k = 1 to 4 clues, so events with fewer than
k clues drop out of each k. This adds one figure per point that has no such drop-out:
candidate sites when all clue kinds within 100 m are named at once. Same points,
settings and seeds as evaluate.py.

A "site" is a group of touching cells, so one site can be a whole river bank or road
network. The last columns therefore give the ground the candidates cover: the median area
when 10 or fewer sites are left, and how many of the one-site and ten-or-fewer results
cover more than BIG_KM2 (added 23 December 2026).
"""

from __future__ import annotations

import argparse
import csv
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from evaluate import (  # noqa: E402
    CELL_M, CELLS_PER_CITY, CITIES, SEARCH_M, SEED, VISIBLE_M, VOCABS, load_events,
)
from geolocate.features import ALL_KINDS, LocalFrame, kind_geometries  # noqa: E402
from geolocate.overture import fetch_area  # noqa: E402
from geolocate.search import Grid, kinds_near, near_masks, search  # noqa: E402

BIG_KM2 = 1.0


def area_columns(sites: list[int], cells: list[int], cell_m: float = CELL_M) -> dict:
    """Ground covered by the candidate cells, for points left with few sites."""

    n, km2 = np.array(sites), np.array(cells) * cell_m**2 / 1e6
    ten, one = n <= 10, n <= 1
    return {
        "median_km2_le10": round(float(np.median(km2[ten])), 3) if ten.any() else "",
        "n_1": int(one.sum()), "n_1_over_1km2": int((one & (km2 > BIG_KM2)).sum()),
        "n_le10": int(ten.sum()), "n_le10_over_1km2": int((ten & (km2 > BIG_KM2)).sum()),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--events", required=True, type=Path)
    ap.add_argument("--out", default=Path(__file__).resolve().parents[1] / "results", type=Path)
    ap.add_argument("--cache", default=Path(".cache/overture"), type=Path)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)  # before the long part, not after it
    events = load_events(a.events)
    rows = []
    for city, b in CITIES.items():
        frame = LocalFrame(*b.centre)
        grid = Grid.over(frame, b.west, b.south, b.east, b.north, CELL_M)
        geoms = kind_geometries(fetch_area(b, a.cache), frame, ALL_KINDS)
        masks = near_masks(geoms, grid, SEARCH_M)
        visible = near_masks(geoms, grid, VISIBLE_M)
        pts = [("event", float(x), float(y)) for x, y in
               (frame.to_xy(e["lon"], e["lat"]) for e in events.get(city, []))]
        rng = random.Random(f"{SEED}-{city}-cells")
        cand = np.flatnonzero(np.vstack([visible[k] for k in ALL_KINDS]).any(axis=0)).tolist()
        for i in rng.sample(cand, min(CELLS_PER_CITY, len(cand))):
            pts.append(("cell", grid.x0 + (i % grid.nx) * grid.cell, grid.y0 + (i // grid.nx) * grid.cell))
        for source in ("event", "cell"):
            sub = [p for p in pts if p[0] == source]
            if not sub:
                continue
            for vname, vocab in VOCABS.items():
                vg = {k: geoms[k] for k in vocab}
                counts, cells, nclues, missed = [], [], [], 0
                for _, x, y in sub:
                    seen = sorted(kinds_near(vg, x, y, VISIBLE_M))
                    if not seen:
                        continue
                    res = search(masks, seen, grid)
                    missed += res.site_of(grid.index_of(x, y), grid) == 0
                    counts.append(res.n_sites)
                    cells.append(res.n_cells)
                    nclues.append(len(seen))
                c = np.array(counts)
                rows.append({
                    "city": city, "source": source, "vocab": vname, "points": len(sub),
                    "with_a_clue": len(c), "median_clues": float(np.median(nclues)) if nclues else "",
                    "median_sites": float(np.median(c)) if len(c) else "",
                    "share_1": round(float(np.mean(c <= 1)), 3) if len(c) else "",
                    "share_le10": round(float(np.mean(c <= 10)), 3) if len(c) else "",
                    "share_le100": round(float(np.mean(c <= 100)), 3) if len(c) else "",
                    "truth_missed": missed,
                    **area_columns(counts, cells),
                })
                print(rows[-1], flush=True)
    with open(a.out / "all_clues.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
