"""Run pre-registered hypothesis 2 on real Sentinel-1 radar (amendment 1 settings).

Needs: the sudan_radar package (for the Planetary Computer search and raster reader),
rasterio, shapely, and Natural Earth's 10 m admin-1 outlines saved at
``planted_area/local/ne_10m_admin1.geojson``. Reads ESA WorldCover 2020 from its
public AWS bucket and Sentinel-1 RTC from Planetary Computer.

Square locations and per-pixel values are written only under ``planted_area/local/``.
What it prints, and what it writes under ``planted_area/results/h2/``, is state-level
aggregates only.

    python planted_area/scripts/run_h2.py            # all five states
    python planted_area/scripts/run_h2.py --squares 3 --states "North Darfur"   # smoke test
    python planted_area/scripts/run_h2.py --out planted_area/results/h2/rerun_26dec   # keeps the first result

Beside the result it writes scenes.csv: the name of every radar image it read, by state and
year (added 26 December 2026). An image covers about 250 by 200 km, so its name does not
say where a square is.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT.parent / "sudan_radar" / "src"))

from planted_area import realdata  # noqa: E402
from planted_area.signals import season_cv  # noqa: E402
from sudan_radar import pc_rtc  # noqa: E402
from sudan_radar.loaders import Grid, read_geotiff, utm_epsg  # noqa: E402

import warnings  # noqa: E402

from rasterio.errors import NotGeoreferencedWarning  # noqa: E402

# A read that comes back without georeferencing would be placed wrongly: fail the square instead.
warnings.simplefilter("error", NotGeoreferencedWarning)

os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("CPL_VSIL_CURL_ALLOWED_EXTENSIONS", ".tif,.tiff")
os.environ.setdefault("GDAL_HTTP_MAX_RETRY", "4")
os.environ.setdefault("GDAL_HTTP_RETRY_DELAY", "2")

SEED = 2026
SQUARES = 40
MAX_DRAWS = 3000
MIN_CROPLAND = 0.30
SQUARE_PIXELS = 100  # 1 km at 10 m
CROPLAND_CLASS = 40
SEASON = ((5, 1), (10, 15))
WORLDCOVER = "https://esa-worldcover.s3.eu-central-1.amazonaws.com/v100/2020/map/ESA_WorldCover_10m_2020_v100_{tile}_Map.tif"
# Natural Earth spells three Darfur states differently from FAO, and gives two the same code.
NE_NAMES = {
    "North Darfur": "North Darfur",
    "West Darfur": "Western Darfur",
    "South Darfur": "Southern Darfur",
    "Central Darfur": "Central Darfur",
    "East Darfur": "Eastern Darfur",
}
LOCAL = ROOT / "local" / "h2"
RESULTS = ROOT / "results" / "h2"


class Token:
    """A Planetary Computer read token, refreshed every 30 minutes."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._value, self._at = "", 0.0

    def get(self) -> str:
        with self._lock:
            if time.time() - self._at > 1800:
                self._value, self._at = pc_rtc.fetch_token(), time.time()
            return self._value


def outlines(path: Path) -> dict:
    from shapely.geometry import shape

    features = json.loads(path.read_text())["features"]
    by_name = {f["properties"].get("name"): f for f in features if str(f["properties"].get("iso_3166_2", "")).startswith("SD-")}
    return {state: shape(by_name[ne]["geometry"]) for state, ne in NE_NAMES.items()}


def square_grid(lon: float, lat: float) -> Grid:
    from pyproj import Transformer

    crs = f"EPSG:{utm_epsg(lon, lat)}"
    x, y = Transformer.from_crs("EPSG:4326", crs, always_xy=True).transform(lon, lat)
    half = SQUARE_PIXELS * 10 / 2
    left, top = math.floor((x - half) / 10) * 10, math.floor((y + half) / 10) * 10
    return Grid(crs=crs, transform=(10.0, 0.0, left, 0.0, -10.0, top), shape=(SQUARE_PIXELS, SQUARE_PIXELS))


def worldcover_tile(lon: float, lat: float) -> str:
    lat0, lon0 = math.floor(lat / 3) * 3, math.floor(lon / 3) * 3
    return f"{'N' if lat0 >= 0 else 'S'}{abs(lat0):02d}{'E' if lon0 >= 0 else 'W'}{abs(lon0):03d}"


def land_classes(lon: float, lat: float, grid: Grid) -> np.ndarray:
    url = "/vsicurl/" + WORLDCOVER.format(tile=worldcover_tile(lon, lat))
    return read_geotiff(url, grid, resampling="nearest")


def cropland(lon: float, lat: float, grid: Grid) -> np.ndarray:
    return land_classes(lon, lat, grid) == CROPLAND_CLASS


# Exploratory, added after the first scored states were seen (not pre-registered):
# shrubland, grassland and bare ground in the same squares, which get the same rain
# but are not sown. If their season variation moves like the cropland's, the signal
# is the weather, not the fields.
CONTROL_CLASSES = (20, 30, 60)


def sample_squares(state: str, outline, log) -> list[dict]:
    """Amendment 1: uniform random points, seed 2026, until 40 squares are 30% cropland."""

    from shapely.geometry import Point

    rng = np.random.default_rng(SEED)
    west, south, east, north = outline.bounds
    found, draws = [], 0
    while len(found) < SQUARES and draws < MAX_DRAWS:
        lon, lat = rng.uniform(west, east), rng.uniform(south, north)
        if not outline.contains(Point(lon, lat)):
            continue  # a miss outside the outline is not a draw
        draws += 1
        grid = square_grid(lon, lat)
        mask = cropland(lon, lat, grid)
        if mask.mean() >= MIN_CROPLAND:
            found.append({"lon": lon, "lat": lat, "cropland": float(mask.mean())})
    log(f"{state}: {len(found)} squares from {draws} draws")
    return found


def square_cv(square: dict, token: Token) -> dict | None:
    """Season CV per cropland pixel for each year, or None if the square is dropped."""

    lon, lat = square["lon"], square["lat"]
    grid = square_grid(lon, lat)
    classes = land_classes(lon, lat, grid)
    mask = classes == CROPLAND_CLASS
    other = np.isin(classes, CONTROL_CLASSES)
    box = (lon - 0.005, lat - 0.005, lon + 0.005, lat + 0.005)
    (m0, d0), (m1, d1) = SEASON
    by_year = {year: [s for s in pc_rtc.search_rtc(box, date(year, m0, d0), date(year, m1, d1)) if any(n == "vh" for n, _ in s.assets)] for year in realdata.H2_YEARS}
    orbit = realdata.choose_orbit(by_year)
    if orbit is None:
        return None
    picked = realdata.equal_scenes(by_year, orbit)
    out = {"scenes": len(picked[realdata.H2_YEARS[0]]), "ids": [(year, s.scene_id) for year, scenes in picked.items() for s in scenes]}
    for year, scenes in picked.items():
        stack = np.stack([read_geotiff(pc_rtc.sign(s.href("vh"), token.get()), grid, resampling="nearest") for s in scenes])
        stack[stack <= 0] = np.nan
        cv = season_cv(stack)
        out[year] = cv[mask & np.isfinite(cv)]
        out[("control", year)] = cv[other & np.isfinite(cv)]
    return out


def main() -> int:
    global SQUARES
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--states", nargs="*", default=list(realdata.H2_STATES))
    parser.add_argument("--squares", type=int, default=40, help="fewer than 40 only for a smoke test; not a scored run")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--out", type=Path, default=RESULTS, help="folder for the result and the list of images")
    args = parser.parse_args()
    SQUARES = args.squares
    LOCAL.mkdir(parents=True, exist_ok=True)
    log_path = LOCAL / "run.log"

    def log(message: str) -> None:
        stamp = time.strftime("%H:%M:%S")
        with open(log_path, "a") as handle:
            handle.write(f"{stamp} {message}\n")
        print(f"{stamp} {message}", flush=True)

    shapes = outlines(ROOT / "local" / "ne_10m_admin1.geojson")
    token = Token()
    summary, read = {}, set()
    for state in args.states:
        squares_path = LOCAL / f"squares_{state.replace(' ', '_')}.json"
        if squares_path.exists() and json.loads(squares_path.read_text()).get("target") == SQUARES:
            squares = json.loads(squares_path.read_text())["squares"]
        else:
            squares = sample_squares(state, shapes[state], log)
            squares_path.write_text(json.dumps({"target": SQUARES, "squares": squares}))
        with ThreadPoolExecutor(args.workers) as pool:
            results = list(pool.map(lambda sq: _safe(square_cv, sq, token, log), squares))
        kept = [r for r in results if r]
        read |= {(state, year, name) for r in kept for year, name in r["ids"]}
        # Per-square values, for resampling squares to get an error bar. Local only.
        np.savez_compressed(
            LOCAL / f"per_square_{state.replace(' ', '_')}.npz",
            **{f"{kind}_{i}_{year}": (r[year] if kind == "crop" else r[("control", year)])
               for i, r in enumerate(kept) for year in realdata.H2_YEARS for kind in ("crop", "control")})
        pooled = {year: np.concatenate([r[year] for r in kept]) if kept else np.array([]) for year in realdata.H2_YEARS}
        for year, values in pooled.items():
            np.save(LOCAL / f"cv_{state.replace(' ', '_')}_{year}.npy", values)
        entry = {
            "squares_sampled": len(squares),
            "squares_used": len(kept),
            "squares_failed": sum(1 for r in results if r is False),
            "scenes_per_year_median": float(np.median([r["scenes"] for r in kept])) if kept else None,
            "pixels": {year: int(v.size) for year, v in pooled.items()},
        }
        if kept and min(v.size for v in pooled.values()) >= 200:
            entry["shares"] = realdata.state_shares(pooled, realdata.H2_YEARS[0])
        control = {year: np.concatenate([r[("control", year)] for r in kept]) if kept else np.array([]) for year in realdata.H2_YEARS}
        entry["control_pixels"] = {year: int(v.size) for year, v in control.items()}
        if kept and min(v.size for v in control.values()) >= 200:
            entry["control_shares"] = realdata.state_shares(control, realdata.H2_YEARS[0])
        summary[state] = entry
        log(f"{state}: {entry['squares_used']} of {entry['squares_sampled']} squares used; shares {entry.get('shares')}")

    truth = realdata.load_truth(ROOT / "data" / "cfsam_harvested_area.csv")
    changes = realdata.truth_changes(truth, args.states, realdata.H2_YEARS)
    shares = {s: e["shares"] for s, e in summary.items() if "shares" in e}
    result = realdata.score_h2(shares, changes, realdata.H2_YEARS)
    result["states"] = summary
    result["scored_run"] = SQUARES == 40 and sorted(args.states) == sorted(realdata.H2_STATES)
    args.out.mkdir(parents=True, exist_ok=True)
    name = "result.json" if result["scored_run"] else "smoke.json"
    (args.out / name).write_text(json.dumps(result, indent=2, default=str))
    (args.out / "scenes.csv").write_text("state,year,image\n" + "".join(f"{s},{y},{n}\n" for s, y, n in sorted(read)))
    log(f"direction agreement {result['agree']} of {result['pairs']}; rank correlation by change {result['rank_correlation_by_change']}")
    return 0


def _safe(fn, square, token, log, tries: int = 3):
    """Run one square; a read that fails (a network hiccup) is tried again, then counted."""

    for attempt in range(tries):
        try:
            return fn(square, token)
        except Exception as error:  # one bad square must not sink a state; it is counted
            if attempt == tries - 1:
                log(f"a square failed {tries} times: {type(error).__name__}: {str(error)[:120]}")
                return False
            time.sleep(5)
    return False


if __name__ == "__main__":
    raise SystemExit(main())
