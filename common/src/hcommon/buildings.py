"""Building footprint area around points, from Google's Open Buildings v3.

Open Buildings v3 publishes one gzipped CSV per S2 level-4 cell, with each building's
centre (latitude, longitude), its area in square metres and a model confidence
(https://sites.research.google/gr/open-buildings/, CC BY 4.0 and ODbL). A cell file can
be hundreds of megabytes, so ``area_near`` reads it as a stream and keeps only the totals
for the points it was given: nothing about single buildings is stored or returned.

Any study can use it to size settlements, weight a sample by built area, or split sites
into size classes. Points are matched by building centre, which is a fair measure for
discs much larger than a building.

Standard library only, apart from ``s2sphere`` for ``cell_tokens``.
"""

from __future__ import annotations

import csv
import gzip
import io
import math
import urllib.request
from typing import Iterable, Iterator

from .http import USER_AGENT

V3_URL = "https://storage.googleapis.com/open-buildings-data/v3/polygons_s2_level_4_gzip/{token}_buildings.csv.gz"


def cell_tokens(points: Iterable[tuple[float, float]], level: int = 4, radius_m: float = 0.0) -> list[str]:
    """S2 cell tokens (Open Buildings' file names) holding the given (lon, lat) points.

    With ``radius_m``, also the cells a disc of that size around a point reaches into (its
    edge is probed in 16 directions), so buildings across a file's border are not missed."""
    import s2sphere

    out = set()
    for lon, lat in points:
        probes = [(lon, lat)]
        if radius_m > 0:
            dlat = radius_m / 110_574.0
            dlon = radius_m / (111_320.0 * max(math.cos(math.radians(lat)), 1e-6))
            probes += [(lon + dlon * math.cos(k * math.pi / 8), lat + dlat * math.sin(k * math.pi / 8))
                       for k in range(16)]
        for x, y in probes:
            out.add(s2sphere.CellId.from_lat_lng(s2sphere.LatLng.from_degrees(y, x)).parent(level).to_token())
    return sorted(out)


def _metres(lon1: float, lat1: float, lon2: float, lat2: float) -> float:
    """Equirectangular distance; accurate to well under 1% at a few hundred metres."""
    k = math.cos(math.radians((lat1 + lat2) / 2))
    return 6371008.8 * math.hypot(math.radians(lon2 - lon1) * k, math.radians(lat2 - lat1))


def rows_from(stream) -> Iterator[dict]:
    """Rows of an Open Buildings CSV (gzipped bytes stream), header included in the file."""
    text = io.TextIOWrapper(gzip.GzipFile(fileobj=stream), encoding="utf-8", newline="")
    csv.field_size_limit(1 << 24)
    yield from csv.DictReader(text)


def area_near(points: dict[str, tuple[float, float]], rows: Iterable[dict], *, radius_m: float,
              min_confidence: float = 0.7) -> dict[str, dict]:
    """Total footprint area and building count within ``radius_m`` of each point.

    ``points`` maps an id to (lon, lat). Returns ``{id: {"area_m2": float, "buildings": int}}``
    with every id present, zeros where nothing was found.
    """
    out = {k: {"area_m2": 0.0, "buildings": 0} for k in points}
    pad_lat = radius_m / 110_574.0
    # Points are filed by map square, so a building is only compared with points beside it.
    size = max(pad_lat, 0.01)
    squares: dict[tuple[int, int], list] = {}
    for k, (lon, lat) in points.items():
        pad_lon = radius_m / (111_320.0 * max(math.cos(math.radians(lat)), 1e-6))
        box = (k, lon, lat, lon - pad_lon, lon + pad_lon, lat - pad_lat, lat + pad_lat)
        for i in range(math.floor(box[3] / size), math.floor(box[4] / size) + 1):
            for j in range(math.floor(box[5] / size), math.floor(box[6] / size) + 1):
                squares.setdefault((i, j), []).append(box)
    for row in rows:
        try:
            if float(row["confidence"]) < min_confidence:
                continue
            blat, blon = float(row["latitude"]), float(row["longitude"])
        except (KeyError, ValueError):
            continue
        for k, lon, lat, x0, x1, y0, y1 in squares.get((math.floor(blon / size), math.floor(blat / size)), ()):
            if x0 <= blon <= x1 and y0 <= blat <= y1 and _metres(lon, lat, blon, blat) <= radius_m:
                out[k]["area_m2"] += float(row["area_in_meters"])
                out[k]["buildings"] += 1
    return out


def area_near_from_v3(points: dict[str, tuple[float, float]], *, radius_m: float,
                      min_confidence: float = 0.7, opener=None) -> dict[str, dict]:
    """``area_near`` over every Open Buildings v3 cell file the discs reach into, streamed."""
    opener = opener or (lambda url: urllib.request.urlopen(  # noqa: S310 (fixed https host)
        urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=600))
    total = {k: {"area_m2": 0.0, "buildings": 0} for k in points}
    for token in cell_tokens(points.values(), radius_m=radius_m):
        with opener(V3_URL.format(token=token)) as stream:
            part = area_near(points, rows_from(stream), radius_m=radius_m, min_confidence=min_confidence)
        for k, v in part.items():
            total[k]["area_m2"] += v["area_m2"]
            total[k]["buildings"] += v["buildings"]
    return total
