"""CHIRPS v3 pentad rainfall at points (Climate Hazards Center, UC Santa Barbara).

A pentad is a five-day block; each month has six, the sixth running to the month's end.
Files are GeoTIFFs of millimetres per pentad on a 0.05 degree grid (Africa or global),
named ``chirps-v3.0.YYYY.MM.P.tif``. This module reads one window per file that covers
all the points asked for, so many nearby points cost one download each.

Reusable for any study that needs rain near a date at known places: wet-ground checks on
radar, planting seasons, flood timing. Positions passed in are never written anywhere.
"""

from __future__ import annotations

import math
import time
from datetime import date, timedelta

BASE = "https://data.chc.ucsb.edu/products/CHIRPS/v3.0/pentads/{region}/tifs/chirps-v3.0.{y}.{m:02d}.{p}.tif"


def pentad_of(day: date) -> tuple[int, int, int]:
    """(year, month, pentad 1-6) holding ``day``."""
    return day.year, day.month, min(6, (day.day - 1) // 5 + 1)


def previous_pentad(key: tuple[int, int, int]) -> tuple[int, int, int]:
    y, m, p = key
    if p > 1:
        return y, m, p - 1
    prev = date(y, m, 1) - timedelta(days=1)
    return prev.year, prev.month, 6


def url(key: tuple[int, int, int], region: str = "africa") -> str:
    y, m, p = key
    return BASE.format(region=region, y=y, m=m, p=p)


def download(key: tuple[int, int, int], cache_dir, region: str = "africa", retries: int = 8,
             pause_s: float = 5.0) -> str:
    """Save one pentad file in ``cache_dir`` with a single request and return its path.

    The server answers 429 (too many requests) to the many small range requests a remote
    read makes, so a whole-file download, spaced out, is far more reliable. Retries and
    the wait a 429 asks for come from ``hcommon.http.fetch``."""
    from pathlib import Path

    from . import http

    y, m, p = key
    path = Path(cache_dir) / f"chirps-v3.0.{y}.{m:02d}.{p}.tif"
    if path.exists() and path.stat().st_size > 0:
        return str(path)
    http.fetch_cached(url(key, region), path, fetcher=http.fetch, retries=retries, backoff_base=3.0,
                      timeout=180)
    time.sleep(pause_s)
    return str(path)


def read_points(key: tuple[int, int, int], points: list[tuple[float, float]], region: str = "africa",
                retries: int = 8, cache_dir=None) -> list[float]:
    """Rain (mm) in one pentad at each (lon, lat). NaN where the file has no value.

    With ``cache_dir`` the whole file is downloaded once (see ``download``); otherwise it
    is read remotely."""
    import rasterio
    from rasterio.windows import Window

    last = None
    for attempt in range(retries):
        try:
            source = download(key, cache_dir, region) if cache_dir else "/vsicurl/" + url(key, region)
            with rasterio.open(source) as ds:
                # A partial or failed download can open without its grid; reading it would
                # put every point at the wrong place, so treat it as a failed read.
                if ds.crs is None or ds.transform.is_identity or abs(ds.transform.a - 0.05) > 1e-9:
                    raise OSError("file opened without its 0.05 degree grid")
                rc = [ds.index(lon, lat) for lon, lat in points]
                r0, r1 = min(r for r, _ in rc), max(r for r, _ in rc)
                c0, c1 = min(c for _, c in rc), max(c for _, c in rc)
                arr = ds.read(1, window=Window(c0, r0, c1 - c0 + 1, r1 - r0 + 1))
                nodata = ds.nodata
            out = []
            for r, c in rc:
                v = float(arr[r - r0, c - c0])
                out.append(math.nan if (nodata is not None and v == nodata) or v < 0 else v)
            return out
        except Exception as err:  # noqa: BLE001 - the server drops connections; retried
            last = err
            time.sleep(min(30, 3 * (attempt + 1)))
    raise RuntimeError(f"could not read {url(key, region)}: {last!r}")
