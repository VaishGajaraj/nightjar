"""Which countries each 1-degree square covers, and by how much (Natural Earth 1:50m).

    python country_squares.py OUT.csv

Writes lat0,lon0,iso3,frac,area_km2: the share of the square's area inside the country
and the land area of that part, using a spherical cos(latitude) area for each square.
Squares with no land are left out. Outlines are downloaded each run into a temporary
folder and not kept. The download and reading use the shared loader in
common/src/hcommon/regions.py (retries, and one entry per country code).
"""
from __future__ import annotations

import math
import sys
import tempfile
from pathlib import Path

from hcommon.regions import load_countries
from shapely.geometry import box
from shapely.strtree import STRtree


def main(out: str, *, fetch=None) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        countries = load_countries(Path(tmp) / "ne_50m.geojson", resolution="50m", fetch=fetch)
    codes = list(countries)
    geoms = [countries[c].buffer(0) for c in codes]
    tree = STRtree(geoms)
    R = 6371.0
    with open(out, "w") as fh:
        fh.write("lat0,lon0,iso3,frac,area_km2\n")
        for lat0 in range(-90, 90):
            sq_km2 = R * R * math.radians(1) * (math.sin(math.radians(lat0 + 1)) - math.sin(math.radians(lat0)))
            for lon0 in range(-180, 180):
                sq = box(lon0, lat0, lon0 + 1, lat0 + 1)
                for i in tree.query(sq):
                    frac = geoms[i].intersection(sq).area  # square is 1 deg2 in plate carree
                    if frac > 1e-6:
                        fh.write(f"{lat0},{lon0},{codes[i]},{frac:.5f},{frac * sq_km2:.1f}\n")


if __name__ == "__main__":
    main(sys.argv[1])
