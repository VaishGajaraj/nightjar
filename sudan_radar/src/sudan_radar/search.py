"""Find radar scenes for an event window through ASF's public SearchAPI.

Requests go through the shared retry code in common/src/hcommon/http.py (install it
with ``pip install -e ./common``). Searching needs no login; downloading NISAR needs a
NASA Earthdata account.

Areas of interest are passed in as WKT read from ``local/``. Nothing here prints or
stores a geometry: scene summaries keep only time, orbit and track fields.
"""

from __future__ import annotations

import json
import time
import urllib.parse
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import date, datetime, timedelta

SEARCH_URL = "https://api.daac.asf.alaska.edu/services/search/param"

# One entry per signal this study tests. Values follow ASF's keyword documentation.
PRODUCTS: dict[str, dict[str, str]] = {
    # Sentinel-1 backscatter for the t-test, and SLCs for coherence pairs.
    "s1_grd": {"dataset": "SENTINEL-1", "processingLevel": "GRD_HD", "beamMode": "IW"},
    "s1_slc": {"dataset": "SENTINEL-1", "processingLevel": "SLC", "beamMode": "IW"},
    # NISAR L-band: geocoded backscatter and geocoded unwrapped interferograms (with coherence).
    "nisar_gcov": {"dataset": "NISAR", "processingLevel": "GCOV"},
    "nisar_gunw": {"dataset": "NISAR", "processingLevel": "GUNW"},
}

Transport = Callable[[str], bytes]


def _default_transport(url: str, *, sleep: Callable[[float], None] = time.sleep) -> bytes:
    """GET through the shared retry code in common/src/hcommon/http.py."""
    from hcommon.http import fetch

    try:
        return fetch(url, retries=3, timeout=120, sleep=sleep)
    except RuntimeError as error:
        if isinstance(error.__cause__, Exception):
            raise error.__cause__ from None
        raise


def build_url(product: str, wkt: str, start: date, end: date, *, output: str = "geojson", max_results: int = 500) -> str:
    if product not in PRODUCTS:
        raise ValueError(f"unknown product {product!r}; choose from {sorted(PRODUCTS)}")
    if end < start:
        raise ValueError("end date is before start date")
    params = dict(PRODUCTS[product])
    params.update(
        {
            "intersectsWith": wkt,
            "start": start.isoformat(),
            "end": end.isoformat(),
            "output": output,
            "maxResults": str(max_results),
        }
    )
    return f"{SEARCH_URL}?{urllib.parse.urlencode(params)}"


@dataclass(frozen=True)
class Scene:
    """What we keep about a scene. No footprint, by design."""

    scene_id: str
    acquired: datetime
    flight_direction: str
    path: int | None
    frame: int | None
    url: str | None  # download link; NISAR needs Earthdata login

    @property
    def track(self) -> tuple[str, int | None]:
        """Scenes on the same track can be stacked and paired for coherence."""

        return (self.flight_direction, self.path)


def count_scenes(product: str, wkt: str, start: date, end: date, *, transport: Transport = _default_transport) -> int:
    raw = transport(build_url(product, wkt, start, end, output="count"))
    return int(raw.decode("utf-8").strip())


def find_scenes(product: str, wkt: str, start: date, end: date, *, transport: Transport = _default_transport) -> list[Scene]:
    raw = transport(build_url(product, wkt, start, end, output="geojson"))
    collection = json.loads(raw.decode("utf-8"))
    scenes = [_scene_from_feature(feature) for feature in collection.get("features", [])]
    return sorted(scenes, key=lambda scene: scene.acquired)


def _scene_from_feature(feature: dict) -> Scene:
    props = feature.get("properties", {})
    return Scene(
        scene_id=str(props.get("sceneName") or props.get("fileID") or ""),
        acquired=_parse_time(props.get("startTime") or props.get("stopTime")),
        flight_direction=str(props.get("flightDirection") or "UNKNOWN").upper(),
        path=_int_or_none(props.get("pathNumber")),
        frame=_int_or_none(props.get("frameNumber")),
        url=props.get("url"),
    )


def _parse_time(value: object) -> datetime:
    if not value:
        raise ValueError("scene has no acquisition time")
    text = str(value).replace("Z", "+00:00")
    return datetime.fromisoformat(text)


def _int_or_none(value: object) -> int | None:
    try:
        return int(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None


@dataclass(frozen=True)
class StackPlan:
    """Pre and post scenes on one track, ready for the t-test or coherence pairs."""

    track: tuple[str, int | None]
    pre: tuple[Scene, ...]
    post: tuple[Scene, ...]

    @property
    def usable(self) -> bool:
        return len(self.pre) >= 2 and len(self.post) >= 2


def plan_stacks(
    scenes: Iterable[Scene],
    window_start: date,
    window_end: date,
    *,
    post_days: int = 60,
) -> list[StackPlan]:
    """Split scenes into before and after the damage window, per track.

    Scenes inside the window are dropped: we don't know if they show the site intact
    or damaged. ``post_days`` caps how long after the window we look, so later
    changes (rebuilding, rains, farming) are not mixed in.
    """

    post_limit = window_end + timedelta(days=post_days)
    by_track: dict[tuple[str, int | None], tuple[list[Scene], list[Scene]]] = {}
    for scene in scenes:
        day = scene.acquired.date()
        pre, post = by_track.setdefault(scene.track, ([], []))
        if day < window_start:
            pre.append(scene)
        elif window_end < day <= post_limit:
            post.append(scene)
    plans = [StackPlan(track, tuple(pre), tuple(post)) for track, (pre, post) in by_track.items()]
    return sorted(plans, key=lambda plan: (not plan.usable, -(len(plan.pre) + len(plan.post))))


def geometry_to_wkt(geometry: dict) -> str:
    """Turn a GeoJSON Polygon or MultiPolygon into WKT for the search API.

    Used only on private footprints read from ``local/``; the result is passed straight
    to the search and never stored.
    """

    def ring(points: list) -> str:
        return "(" + ", ".join(f"{x} {y}" for x, y, *_ in points) + ")"

    def polygon(rings: list) -> str:
        return "(" + ", ".join(ring(r) for r in rings) + ")"

    kind = geometry.get("type")
    coords = geometry.get("coordinates")
    if kind == "Polygon":
        return "POLYGON" + polygon(coords)
    if kind == "MultiPolygon":
        return "MULTIPOLYGON(" + ", ".join(polygon(p) for p in coords) + ")"
    raise ValueError(f"unsupported geometry type {kind!r}; use Polygon or MultiPolygon")
