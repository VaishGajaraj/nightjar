"""Do swath-edge outlines decide the people count? Check them against the image.

    python scripts/edge_image_check.py local/cities/ne_places.geojson local/edgeimg --year 2023

The people ledger counts a city as seen on a pass if the archive's outline of the scene
covers the city's position. Outlines drawn by the two archives differ by up to 15 km at
a swath's edge (critique 39), and shrinking every outline by 15 km more than doubles the
dark share. This script settles the band with the image itself.

Design, fixed in this file before the run:

- Draw 150 places from Natural Earth's populated places with probability proportional to
  `pop_max`, with replacement (seed 20261217), so the mean over draws estimates the
  population-weighted share, as the ledger reports it.
- For each draw and each quarter of the year, list Sentinel-1 passes (Planetary
  Computer, `sentinel-1-grd`, as the ledger) and each pass's signed distance from the
  city to the edge of its outline (positive inside). Passes 15 km or more inside count
  as seen, 15 km or more outside as not seen. A pass within 15 km of the edge is judged
  by reading Microsoft's terrain-corrected image (`sentinel-1-rtc`, VV) at the city's
  position: seen if the pixel holds a positive finite value. Band passes are read only
  for quarters where they could change the verdict. A band pass with no terrain-corrected
  scene keeps the outline's verdict, and is counted.
- A quarter is dark when it has fewer passes than the ledger's minimum.
- Report: the share of draw-quarters dark by outline and by image, the paired
  difference with a 95% bootstrap interval (2,000 resamples of draws, seed 20261217),
  and how often band passes held data, inside and outside the outline, in 5 km bins.

Prints aggregates only. Per-city rows, which hold positions, stay in the output folder,
which must sit under a folder named local.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
import time
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common" / "src"))

from gapwatch import assess, catalogue, coverage, ledger  # noqa: E402
from hcommon.grid import grown_bounds  # noqa: E402
from hcommon.http import fetch  # noqa: E402

SEED = 20261217
DRAWS = 150
BAND_KM = 15.0
STAC = "https://planetarycomputer.microsoft.com/api/stac/v1/search"
SAS = "https://planetarycomputer.microsoft.com/api/sas/v1/token/sentinel-1-rtc"


def draw(places: list[dict], n: int = DRAWS, seed: int = SEED) -> list[dict]:
    """Population-proportional draws with replacement."""
    pool = [p for p in places if float(p["properties"].get("pop_max") or 0) > 0]
    weights = [float(p["properties"]["pop_max"]) for p in pool]
    return random.Random(seed).choices(pool, weights=weights, k=n)


def signed_km(footprint, lon: float, lat: float) -> float:
    """Distance from the point to the outline's edge in km, positive inside."""
    from shapely.affinity import affine_transform
    from shapely.geometry import Point

    kx = coverage.KM_PER_DEGREE_LAT * max(math.cos(math.radians(lat)), 0.05)
    m = [kx, 0, 0, coverage.KM_PER_DEGREE_LAT, -kx * lon, -coverage.KM_PER_DEGREE_LAT * lat]
    local = affine_transform(footprint, m)
    origin = affine_transform(Point(lon, lat), m)  # the city, now at the projection's centre
    d = local.boundary.distance(origin)
    return d if local.contains(origin) else -d


def pass_distances(items: list[dict], lon: float, lat: float) -> dict:
    """Per pass, the largest signed distance over its scenes (a pass covers the city if
    any of its scenes does)."""
    from shapely.geometry import shape

    out: dict = {}
    for item in items:
        if not item["day"]:
            continue
        d = signed_km(shape(item["geometry"]), lon, lat)
        key = item["pass"]
        out[key] = max(out.get(key, -1e9), d)
    return out


def verdict(core: int, band_seen: int, minimum: int) -> bool:
    return core + band_seen < minimum


def bootstrap(diffs: list[float], reps: int = 2000, seed: int = SEED) -> tuple[float, float]:
    rng = random.Random(seed)
    n = len(diffs)
    means = sorted(sum(rng.choice(diffs) for _ in range(n)) / n for _ in range(reps))
    return means[int(0.025 * reps)], means[int(0.975 * reps) - 1]


def _post(url: str, body: dict) -> dict:
    """POST a search through the shared retry code (common/src/hcommon/http.py). A refused
    request (4xx) is not retried, since asking again will not change the answer."""
    return json.loads(fetch(url, body=json.dumps(body).encode(), headers={"Content-Type": "application/json"},
                            retries=4, backoff_base=3.0, timeout=120))


class Images:
    def __init__(self):
        self.token, self.token_at = None, 0.0

    def sas(self) -> str:
        if not self.token or time.time() - self.token_at > 1800:
            self.token = json.loads(fetch(SAS, retries=4, backoff_base=3.0, timeout=60))["token"]
            self.token_at = time.time()
        return self.token

    def scenes(self, lon: float, lat: float, year: int) -> dict:
        from shapely.geometry import Point, mapping

        body = {"collections": ["sentinel-1-rtc"], "intersects": mapping(Point(lon, lat)),
                "datetime": f"{year}-01-01T00:00:00Z/{year}-12-31T23:59:59Z", "limit": 1000}
        found: dict = {}
        while True:
            page = _post(STAC, body)
            for f in page.get("features", []):
                p = f["properties"]
                key = ((p.get("datetime") or p.get("start_datetime") or "")[:10], str(p.get("platform", "")).lower(),
                       p.get("sat:relative_orbit"))
                if "vv" in f.get("assets", {}):
                    found.setdefault(key, []).append(f["assets"]["vv"]["href"])
            nxt = next((link for link in page.get("links", []) if link.get("rel") == "next"), None)
            if not nxt or "body" not in nxt:
                return found
            body = {**body, **nxt["body"]}

    def has_data(self, hrefs: list[str], lon: float, lat: float) -> bool:
        import numpy as np
        import rasterio
        from pyproj import Transformer
        from rasterio.windows import Window

        for href in hrefs:
            for attempt in range(3):
                try:
                    with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR"), \
                            rasterio.open(f"{href}?{self.sas()}") as ds:
                        x, y = Transformer.from_crs(4326, ds.crs, always_xy=True).transform(lon, lat)
                        row, col = ds.index(x, y)
                        if not (0 <= row < ds.height and 0 <= col < ds.width):
                            break
                        v = ds.read(1, window=Window(col, row, 1, 1))[0, 0]
                        if np.isfinite(v) and v > 0 and (ds.nodata is None or v != ds.nodata):
                            return True
                        break
                except Exception:  # noqa: BLE001
                    if attempt == 2:
                        raise
                    time.sleep(5)
        return False


def run(places_path: Path, out: Path, year: int) -> None:
    from shapely.geometry import box

    if "local" not in out.resolve().parts:
        raise SystemExit("the output folder must sit under a folder named local")
    out.mkdir(parents=True, exist_ok=True)
    places = json.loads(places_path.read_text())["features"]
    draws = draw(places)
    images = Images()
    cache: dict = {}
    rows_path, bands_path = out / f"draws_{year}.csv", out / f"band_{year}.csv"
    done = set()
    if rows_path.exists():
        done = {int(r["draw"]) for r in csv.DictReader(open(rows_path))}
    rows_file = open(rows_path, "a", newline="")
    bands_file = open(bands_path, "a", newline="")
    rw, bw = csv.writer(rows_file), csv.writer(bands_file)
    if not done:
        rw.writerow(["draw", "name", "iso3", "quarter", "minimum", "outline", "core", "band_in", "band_out",
                     "band_seen", "band_no_image", "dark_outline", "dark_image"])
        bw.writerow(["draw", "quarter", "signed_km", "seen", "no_image"])
    for i, feature in enumerate(draws):
        if i in done:
            continue
        p = feature["properties"]
        lon, lat = float(p["longitude"]), float(p["latitude"])
        key = (round(lon, 5), round(lat, 5))
        if key not in cache:
            # Search the whole band, so passes whose outline stops up to BAND_KM short of
            # the city are listed and their images read too (they count as band_out).
            items, _ = ledger.year_items(box(*grown_bounds(lon, lat, lon, lat, BAND_KM)), year,
                                         transport=catalogue.default_transport)
            cache[key] = {"dist": pass_distances(items, lon, lat), "rtc": None, "read": {}}
        c = cache[key]
        for quarter in ledger.QUARTER_MONTHS:
            start, end = ledger.quarter_bounds(year, quarter)
            minimum = assess.minimum_looks((end - start).days + 1)
            dist = {k: d for k, d in c["dist"].items() if ledger.quarter_of(k[0]) == quarter}
            outline = sum(1 for d in dist.values() if d >= 0)
            core = sum(1 for d in dist.values() if d >= BAND_KM)
            band = {k: d for k, d in dist.items() if -BAND_KM < d < BAND_KM}
            seen = no_image = 0
            if core < minimum <= core + len(band):
                if c["rtc"] is None:
                    c["rtc"] = images.scenes(lon, lat, year)
                for k, d in sorted(band.items(), key=lambda kv: -kv[1]):
                    if k not in c["read"]:
                        hrefs = c["rtc"].get(k)
                        c["read"][k] = (d >= 0, True) if not hrefs else (images.has_data(hrefs, lon, lat), False)
                    ok, missing = c["read"][k]
                    seen += ok
                    no_image += missing
                    bw.writerow([i, quarter, round(d, 2), int(ok), int(missing)])
            else:
                seen = 0 if core >= minimum else len(band)
            rw.writerow([i, p.get("name"), p.get("adm0_a3"), quarter, minimum, outline, core,
                         sum(1 for d in band.values() if d >= 0), sum(1 for d in band.values() if d < 0),
                         seen, no_image, int(outline < minimum), int(verdict(core, seen, minimum))])
        rows_file.flush()
        bands_file.flush()
        print(f"draw {i + 1}/{len(draws)} done", flush=True)
    rows_file.close()
    bands_file.close()


def summary(out: Path, year: int) -> None:
    rows = list(csv.DictReader(open(out / f"draws_{year}.csv")))
    by: dict = {}
    for r in rows:
        by.setdefault(int(r["draw"]), []).append(r)
    per_outline = [sum(int(r["dark_outline"]) for r in rs) / len(rs) for rs in by.values()]
    per_image = [sum(int(r["dark_image"]) for r in rs) / len(rs) for rs in by.values()]
    diffs = [b - a for a, b in zip(per_outline, per_image)]
    n = len(by)
    lo, hi = bootstrap(diffs)
    print(f"year {year}: {n} draws, {len(rows)} draw-quarters")
    print(f"dark by outline: {sum(per_outline) / n:.3f}")
    print(f"dark by image:   {sum(per_image) / n:.3f}")
    print(f"difference (image - outline): {sum(diffs) / n:+.3f} (95% bootstrap {lo:+.3f} to {hi:+.3f})")
    changed = sum(1 for r in rows if r["dark_outline"] != r["dark_image"])
    print(f"draw-quarters whose verdict changed: {changed}; band passes with no terrain-corrected scene: "
          f"{sum(int(r['band_no_image']) for r in rows)}")
    bands = list(csv.DictReader(open(out / f"band_{year}.csv")))
    for lo_km in range(-15, 15, 5):
        sel = [b for b in bands if lo_km <= float(b["signed_km"]) < lo_km + 5 and b["no_image"] == "0"]
        if sel:
            print(f"band {lo_km:+d} to {lo_km + 5:+d} km: {len(sel)} passes read, {sum(int(b['seen']) for b in sel)} held data")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("places", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--year", type=int, default=2023)
    ap.add_argument("--summary", action="store_true")
    a = ap.parse_args(argv)
    if a.summary:
        summary(a.out, a.year)
    else:
        run(a.places, a.out, a.year)
        summary(a.out, a.year)


if __name__ == "__main__":
    main()
