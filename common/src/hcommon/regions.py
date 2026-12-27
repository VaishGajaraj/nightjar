"""Countries and first-level regions from Natural Earth, and the grid cells inside them.

Outlines are public, but they are kept in a local cache and never written to a public
folder: only names, codes and aggregate numbers are.
"""

from __future__ import annotations

import json
import unicodedata
from hashlib import sha256
from pathlib import Path

from .http import fetch_cached

# Pinned to one release, with a fingerprint for each file, so every count is made on the same map.
RELEASE = "v5.1.2"
_BASE = f"https://raw.githubusercontent.com/nvkelso/natural-earth-vector/{RELEASE}/geojson/"
COUNTRIES_URL = {"110m": _BASE + "ne_110m_admin_0_countries.geojson",
                 "50m": _BASE + "ne_50m_admin_0_countries.geojson",
                 "10m": _BASE + "ne_10m_admin_0_countries.geojson"}
ADMIN1_URL = _BASE + "ne_10m_admin_1_states_provinces.geojson"
SHA256 = {
    _BASE + "ne_110m_admin_0_countries.geojson": "6866c877d39cba9c357620878839b336d569f8c662d3cfab4cb1dbe2d39c977f",
    _BASE + "ne_50m_admin_0_countries.geojson": "3e458fc036ad0a66411f2c1e6cac49c5d7bfb81cb1123bc513b22511a2b7fdeb",
    _BASE + "ne_10m_admin_0_countries.geojson": "239eec57ac17f100a11e2536cffc56752c318b50ae765b0918ff7aab4ce8f255",
    _BASE + "ne_10m_admin_1_states_provinces.geojson": "22d0e3ad85eb3e27f17cabf8ba2d50e554fbc27a87796ff891d958185da62fb5",
}


def _features(cache: Path, url: str, fetch=None) -> list[dict]:
    # Written whole or not at all, so a download cut off halfway never leaves a broken
    # file that later runs would read as the map.
    if fetch is None:
        fetch_cached(url, cache)
        if sha256(cache.read_bytes()).hexdigest() != SHA256[url]:
            raise SystemExit(f"{cache} is not Natural Earth {RELEASE}'s {url.rsplit('/', 1)[1]}: delete it and run again")
    else:
        fetch_cached(url, cache, fetcher=lambda u: fetch(u))
    return json.loads(cache.read_text(encoding="utf-8"))["features"]


def load_countries(cache: Path, *, resolution: str = "110m", fetch=None) -> dict:
    """Map of ISO3 code to a shapely geometry (ISO_A3, falling back to ADM0_A3 where the
    file has none). Each country appears once. The cache is not told apart by resolution:
    give each resolution its own cache path."""

    from shapely.geometry import shape

    countries = {}
    for feature in _features(cache, COUNTRIES_URL[resolution], fetch):
        props = feature["properties"]
        for key in ("ISO_A3", "ADM0_A3"):
            code = str(props.get(key) or "").upper()
            if len(code) == 3 and code != "-99" and code not in countries:
                countries[code] = shape(feature["geometry"])
                break  # one code per country, or a loop over the map would count it twice
    return countries


def normalise(name: str) -> str:
    """Lower case, accents dropped, so "Tillabéri" and "Tillaberi" match."""

    text = unicodedata.normalize("NFKD", name)
    return "".join(c for c in text if not unicodedata.combining(c)).lower().strip()


def load_admin1(cache: Path, *, fetch=None) -> dict[tuple[str, str], object]:
    """Map of (ADM0_A3, normalised region name) to a shapely geometry."""

    from shapely.geometry import shape

    regions = {}
    for feature in _features(cache, ADMIN1_URL, fetch):
        props = feature["properties"]
        key = (str(props.get("adm0_a3") or "").upper(), normalise(str(props.get("name") or "")))
        geometry = shape(feature["geometry"])
        regions[key] = regions[key].union(geometry) if key in regions else geometry
    return regions


def union_of(admin1: dict, members: list[tuple[str, str]]):
    """One geometry for a list of (ADM0_A3, region name) pairs; fails loudly on a typo."""

    from shapely.ops import unary_union

    missing = [m for m in members if (m[0].upper(), normalise(m[1])) not in admin1]
    if missing:
        raise KeyError(f"not in Natural Earth admin-1: {missing}")
    return unary_union([admin1[(a.upper(), normalise(n))] for a, n in members])
