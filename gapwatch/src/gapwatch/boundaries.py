"""Country outlines from Natural Earth, downloaded on first use into a local cache.

Outlines are public, but they never go into the repository or the report: only the
country code and aggregate numbers do.
"""

from __future__ import annotations

from pathlib import Path

# The loader itself is shared with the other studies; see common/src/hcommon/regions.py.
from hcommon.regions import COUNTRIES_URL as NATURAL_EARTH_URLS
from hcommon.regions import load_countries as _load_countries

NATURAL_EARTH_URL = NATURAL_EARTH_URLS["110m"]


def cache_name(resolution: str = "110m") -> str:
    """File name of the cached outlines at this Natural Earth scale."""

    if resolution not in NATURAL_EARTH_URLS:
        raise ValueError(f"no Natural Earth outlines at {resolution!r}; pick one of {sorted(NATURAL_EARTH_URLS)}")
    return f"ne_{resolution}_admin_0_countries.geojson"


def load_countries(cache: Path, *, fetch=None, resolution: str = "110m") -> dict:
    """Map of ISO3 code to a shapely geometry, from Natural Earth at `resolution`
    (110m is coarse and drops small islands and coasts; 10m is the finest). Downloads go
    through the shared retries in hcommon.http and are written whole or not at all."""

    cache_name(resolution)  # refuse an unknown scale before any download
    return _load_countries(cache, resolution=resolution, fetch=fetch)


# The grid is shared with the other studies; see common/src/hcommon/grid.py.
from hcommon.grid import grid_cells, parts, search_boxes  # noqa: E402,F401
