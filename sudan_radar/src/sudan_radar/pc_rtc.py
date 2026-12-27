"""Find Sentinel-1 RTC scenes on Microsoft's Planetary Computer.

Planetary Computer serves Sentinel-1 radiometrically terrain-corrected (RTC)
backscatter as cloud-optimised GeoTIFFs, and reading it needs no account: a short
lived access token is handed out to anyone (label: likely, from Planetary
Computer's documentation; not reachable from the cloud machine this was written
on, so unverified end to end). That removes the Earthdata login and the HyP3
processing step for the Sentinel-1 half of the study.

Searches send a box around the settlement, never the footprint itself, and the
results keep no geometry. Everything here runs on the researcher's own machine.
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass
from datetime import date
from typing import Callable

from .search import Scene, _int_or_none, _parse_time

STAC_SEARCH_URL = "https://planetarycomputer.microsoft.com/api/stac/v1/search"
TOKEN_URL = "https://planetarycomputer.microsoft.com/api/sas/v1/token/sentinel-1-rtc"
COLLECTION = "sentinel-1-rtc"
MAX_PAGES = 20
RETRIES = 3  # the catalogue sometimes answers 502 under load

Transport = Callable[[str, "bytes | None"], bytes]
"""(url, body) -> response bytes. A body means POST with JSON."""


def _default_transport(url: str, body: bytes | None, *, sleep: Callable[[float], None] = time.sleep) -> bytes:
    """GET (or POST when there is a body) through the shared retry code in
    common/src/hcommon/http.py: server errors and dropped connections are tried again, a
    refusal (4xx) is not, and "too many requests" waits as the server asks. After the last
    try the network error itself is raised, as before."""
    from hcommon.http import fetch

    headers = {"Content-Type": "application/json"} if body is not None else None
    try:
        return fetch(url, body=body, headers=headers, retries=RETRIES, backoff_base=4.0, timeout=120, sleep=sleep)
    except RuntimeError as error:
        if isinstance(error.__cause__, Exception):
            raise error.__cause__ from None
        raise


@dataclass(frozen=True)
class RtcScene(Scene):
    """A Scene plus its per-polarisation asset links (unsigned)."""

    assets: tuple[tuple[str, str], ...] = ()

    def href(self, polarization: str) -> str:
        for name, href in self.assets:
            if name == polarization.lower():
                return href
        raise KeyError(f"{self.scene_id} has no {polarization} asset")


def search_rtc(
    bbox: tuple[float, float, float, float],
    start: date,
    end: date,
    *,
    transport: Transport = _default_transport,
) -> list[RtcScene]:
    """RTC scenes intersecting a lon/lat ``bbox`` between two dates, oldest first."""

    if end < start:
        raise ValueError("end date is before start date")
    body: dict = {
        "collections": [COLLECTION],
        "bbox": list(bbox),
        "datetime": f"{start.isoformat()}T00:00:00Z/{end.isoformat()}T23:59:59Z",
        "limit": 250,
    }
    scenes: dict[str, RtcScene] = {}
    for _ in range(MAX_PAGES):
        page = json.loads(transport(STAC_SEARCH_URL, json.dumps(body).encode("utf-8")))
        for feature in page.get("features", []):
            scene = _scene_from_item(feature)
            scenes[scene.scene_id] = scene
        follow = next((link for link in page.get("links", []) if link.get("rel") == "next"), None)
        if not follow or "body" not in follow:
            break
        body = {**body, **follow["body"]}
    else:
        raise RuntimeError(f"more than {MAX_PAGES} pages of results; narrow the dates")
    return sorted(scenes.values(), key=lambda scene: scene.acquired)


def fetch_token(*, transport: Transport = _default_transport) -> str:
    """An anonymous, short-lived read token for the RTC collection."""

    token = json.loads(transport(TOKEN_URL, None)).get("token")
    if not token:
        raise RuntimeError("Planetary Computer returned no token")
    return token


def sign(href: str, token: str) -> str:
    """The asset link with its read token, ready for rasterio."""

    if "?" in href:
        raise ValueError("asset link already carries a query; refusing to guess how to sign it")
    return f"{href}?{token}"


def _scene_from_item(item: dict) -> RtcScene:
    props = item.get("properties", {})
    assets = tuple(
        sorted((name.lower(), asset["href"]) for name, asset in item.get("assets", {}).items() if name.lower() in {"vv", "vh", "hh", "hv"})
    )
    return RtcScene(
        scene_id=str(item.get("id") or ""),
        acquired=_parse_time(props.get("datetime") or props.get("start_datetime")),
        flight_direction=str(props.get("sat:orbit_state") or "UNKNOWN").upper(),
        path=_int_or_none(props.get("sat:relative_orbit")),
        frame=None,
        url=None,
        assets=assets,
    )
