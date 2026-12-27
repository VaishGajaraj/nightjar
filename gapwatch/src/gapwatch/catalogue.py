"""Footprints of satellite images from Microsoft Planetary Computer's public STAC.

No account is needed. Only footprints and a few properties are read; no image is
downloaded.
"""

from __future__ import annotations

import json
import re
import sys
import time
import urllib.error
import http.client
import urllib.request
from dataclasses import dataclass
from datetime import date

from hcommon.http import fetch  # noqa: E402 (shared retries; see common/src/hcommon/http.py)

STAC_SEARCH_URL = "https://planetarycomputer.microsoft.com/api/stac/v1/search"


@dataclass(frozen=True)
class Source:
    key: str  # short name used in the report
    collection: str
    kind: str  # "radar" or "optical"
    max_cloud: float | None = None  # optical only: scene cloud cover allowed, percent
    mode: str | None = None  # radar only: one instrument mode, e.g. "IW" (the land mode)


RADAR = Source("sentinel-1", "sentinel-1-grd", "radar")
# The land-imaging mode only, without the wide sea-ice (EW) swaths. NASA's archive
# is searched in this mode, so this is the like-for-like comparison.
RADAR_IW = Source("sentinel-1-iw", "sentinel-1-grd", "radar", mode="IW")
OPTICAL = Source("sentinel-2", "sentinel-2-l2a", "optical", max_cloud=30.0)
LANDSAT = Source("landsat", "landsat-c2-l2", "optical", max_cloud=30.0)
SOURCES = {source.key: source for source in (RADAR, RADAR_IW, OPTICAL, LANDSAT)}


def default_transport(url: str, body: bytes, retries: int = 3) -> bytes:
    """POST a STAC search, with the shared retries in ``hcommon.http.fetch``.

    Server errors, dropped connections and cut-off reads are retried; a 429 waits for the
    host's Retry-After. When every try fails, the last network error is raised as itself
    (not wrapped), because callers such as the CLI catch ``URLError`` to note a failed
    part and go on."""
    try:
        return fetch(url, body=body, headers={"Content-Type": "application/json"}, retries=retries,
                     backoff_base=2.0, timeout=180, sleep=lambda s: time.sleep(s))
    except RuntimeError as error:
        if isinstance(error.__cause__, Exception):
            raise error.__cause__ from None
        raise


def search(source: Source, bbox, start: date, end: date, *, transport=default_transport, max_pages: int = 100) -> tuple[list[dict], dict]:
    """Footprints as dicts of day, pass key, platform and geometry, plus a provenance record."""

    body: dict = {
        "collections": [source.collection],
        "bbox": [round(v, 4) for v in bbox],
        "datetime": f"{start.isoformat()}T00:00:00Z/{end.isoformat()}T23:59:59Z",
        "limit": 1000,
    }
    query: dict = {}
    if source.max_cloud is not None:
        query["eo:cloud_cover"] = {"lte": source.max_cloud}
    if source.mode is not None:
        query["sar:instrument_mode"] = {"eq": source.mode}
    if query:
        body["query"] = query
    query_for_record = {k: v for k, v in body.items() if k not in ("bbox", "limit")}
    items: list[dict] = []
    pages = 0
    for _ in range(max_pages):
        page = json.loads(transport(STAC_SEARCH_URL, json.dumps(body).encode("utf-8")))
        pages += 1
        for feature in page.get("features", []):
            props = feature.get("properties", {})
            taken = props.get("datetime") or props.get("start_datetime") or ""
            day = taken[:10]
            platform = str(props.get("platform", "")).lower()
            track = props.get("sat:relative_orbit")
            items.append({
                "day": day,
                "time": taken,
                "pass": (day, platform, track) if source.kind == "radar" else (day, platform),
                "platform": platform,
                "geometry": feature["geometry"],
            })
        follow = next((link for link in page.get("links", []) if link.get("rel") == "next"), None)
        if not follow or "body" not in follow:
            break
        body = {**body, **follow["body"]}
    else:
        raise RuntimeError(f"more than {max_pages} pages for {source.collection}; shorten the window")
    record = {"catalogue": "Microsoft Planetary Computer STAC", "url": STAC_SEARCH_URL,
              "query": query_for_record, "items": len(items), "pages": pages}
    return items, record


def search_split(source: Source, bbox, start: date, end: date, *, transport=default_transport,
                 max_pages: int = 100) -> tuple[list[dict], dict]:
    """Like ``search``, but a window with too many pages is split in two and each half
    searched again, down to single days. Optical catalogues over big countries need it."""

    from datetime import timedelta

    try:
        items, record = search(source, bbox, start, end, transport=transport, max_pages=max_pages)
        return items, {**record, "windows": 1}
    except RuntimeError:
        if start >= end:
            raise
    middle = start + timedelta(days=(end - start).days // 2)
    first, a = search_split(source, bbox, start, middle, transport=transport, max_pages=max_pages)
    second, b = search_split(source, bbox, middle + timedelta(days=1), end, transport=transport, max_pages=max_pages)
    query = {**a["query"], "datetime": f"{start.isoformat()}T00:00:00Z/{end.isoformat()}T23:59:59Z"}
    return first + second, {**a, "query": query, "items": a["items"] + b["items"], "pages": a["pages"] + b["pages"],
                            "windows": a["windows"] + b["windows"]}


# --- A second archive: NASA's Alaska Satellite Facility (ASF) ------------------
#
# The same Sentinel-1 data, catalogued separately. Used to check the ledger against a
# second archive, so a gap is not an artefact of one catalogue. ASF's search API is
# reachable from GitHub's runners; it is not reachable from every machine.

ASF_SEARCH_URL = "https://api.daac.asf.alaska.edu/services/search/param"
ASF_RADAR = Source("asf-sentinel-1", "GRD_HD", "radar")
# NISAR (NASA-ISRO, L-band) products at ASF. The search is open; downloading needs an
# Earthdata login, which this coverage count never does. GCOV is the geocoded
# backscatter product, the one an investigator would load first.
ASF_NISAR = Source("asf-nisar", "GCOV", "radar")
ASF_MISSIONS = {
    "sentinel-1": {"platform": "SENTINEL-1", "processingLevel": ASF_RADAR.collection, "beamMode": "IW"},
    # Every detected (GRD) image in every mode: the usual land mode, the wide sea mode (EW)
    # and the narrow island mode (stripmap). For places at sea, where IW alone misses scenes.
    "sentinel-1-all": {"platform": "SENTINEL-1", "processingLevel": "GRD_HD,GRD_HS,GRD_MD,GRD_MS,GRD_FD"},
    "nisar": {"dataset": "NISAR", "processingLevel": ASF_NISAR.collection},
}
# The --archive names that mean ASF, and the search each one runs there.
ASF_ARCHIVES = {"asf": "sentinel-1", "asf-all": "sentinel-1-all", "asf-nisar": "nisar"}


def asf_transport(url: str, retries: int = 5) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "gapwatch"})
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=300) as response:  # noqa: S310 (fixed https host)
                return response.read()
        except (urllib.error.HTTPError, urllib.error.URLError, http.client.IncompleteRead, ConnectionError,
                TimeoutError) as error:
            if attempt == retries or (isinstance(error, urllib.error.HTTPError) and error.code < 500):
                raise
            time.sleep(5 * 2 ** attempt)
    raise AssertionError("unreachable")


def search_asf(bbox, start: date, end: date, *, transport=asf_transport, max_results: int = 5000,
               chunk_days: int = 31, mission: str = "sentinel-1") -> tuple[list[dict], dict]:
    """Sentinel-1 GRD_HD footprints from ASF, in the same shape as `search`.

    ASF's param API has no paging, and a country-sized year in one call came back as
    a 502 from its gateway (first run, 16 Dec 2026). So the window is asked for in
    pieces of `chunk_days`, each up to `max_results`; a piece that fills that fails
    rather than undercount."""

    from datetime import timedelta

    items: list[dict] = []
    calls = 0
    record: dict = {}
    pieces = []
    piece_start = start
    while piece_start <= end:
        piece_end = min(end, piece_start + timedelta(days=chunk_days - 1))
        pieces.append((piece_start, piece_end))
        piece_start = piece_end + timedelta(days=1)
    while pieces:
        piece_start, piece_end = pieces.pop(0)
        try:
            piece, record = _search_asf_once(bbox, piece_start, piece_end, transport=transport,
                                             max_results=max_results, mission=mission)
        except urllib.error.HTTPError as error:
            # The gateway's 5xx answers come back for the same big pieces again and again
            # (North Korea, Russia, Brazil, 16 Dec 2026), so after the transport's own
            # retries a failing piece is halved and asked again, down to one day.
            if error.code < 500:
                # Say what the archive objected to, with every number blanked, so a public
                # log never carries a place (16 Dec 2026: Kazakhstan's cities got a bare 400).
                print(f"ASF refused a search with {error.code}: {_reason(error)}", file=sys.stderr)
                raise
            if piece_start == piece_end:
                raise
            middle = piece_start + (piece_end - piece_start) // 2
            pieces[:0] = [(piece_start, middle), (middle + timedelta(days=1), piece_end)]
            continue
        items += piece
        calls += 1
    record = {**record, "query": {**record["query"], "start": f"{start.isoformat()}T00:00:00Z",
                                  "end": f"{end.isoformat()}T23:59:59Z"}, "items": len(items), "pages": calls}
    return items, record


def _reason(error) -> str:
    """The archive's own words for a refused search, numbers blanked, at most 300 characters."""

    try:
        text = error.read().decode("utf-8", "replace")
    except Exception:  # noqa: BLE001 (a missing body is not worth a second failure)
        text = ""
    return re.sub(r"\d+(?:\.\d+)?", "#", " ".join(text.split()))[:300] or "(no reason given)"


def split_at_date_line(geometry: dict) -> dict:
    """A footprint that crosses the date line, written with longitudes jumping from about
    +180 to about -180, reads as a shape wrapped the long way round the globe and misses
    the cells it really covers. Such a polygon is unwrapped to 0..360 and cut back into
    its two halves. Other shapes pass through unchanged."""

    from shapely.affinity import translate
    from shapely.geometry import Polygon, box, mapping
    from shapely.ops import unary_union

    if geometry.get("type") != "Polygon":
        return geometry
    ring = geometry["coordinates"][0]
    lons = [point[0] for point in ring]
    if max(lons) - min(lons) <= 180:
        return geometry
    unwrapped = Polygon([(lon % 360, lat) for lon, lat, *_ in ring])
    east = unwrapped.intersection(box(0, -90, 180, 90))
    west = unwrapped.intersection(box(180, -90, 360, 90))
    return mapping(unary_union([east, translate(west, xoff=-360)]))


def _search_asf_once(bbox, start: date, end: date, *, transport, max_results: int,
                     mission: str = "sentinel-1") -> tuple[list[dict], dict]:

    from urllib.parse import urlencode

    west, south, east, north = (round(v, 4) for v in bbox)
    polygon = f"POLYGON(({west} {south},{east} {south},{east} {north},{west} {north},{west} {south}))"
    params = {
        **ASF_MISSIONS[mission],
        "start": f"{start.isoformat()}T00:00:00Z", "end": f"{end.isoformat()}T23:59:59Z",
        "output": "geojson", "maxResults": max_results,
    }
    url = f"{ASF_SEARCH_URL}?{urlencode(params)}&{urlencode({'intersectsWith': polygon})}"
    page = json.loads(transport(url))
    features = page.get("features", [])
    if len(features) >= max_results:
        raise RuntimeError(f"ASF returned {len(features)} results, the maximum asked for; shorten the window")
    items = []
    for feature in features:
        props = feature.get("properties", {})
        day = str(props.get("startTime") or "")[:10]
        platform = str(props.get("platform", "")).lower()
        items.append({"day": day, "pass": (day, platform, props.get("pathNumber")), "platform": platform,
                      "geometry": split_at_date_line(feature["geometry"])})
    record = {"catalogue": "NASA Alaska Satellite Facility search API", "url": ASF_SEARCH_URL,
              "query": {k: v for k, v in params.items() if k != "maxResults"}, "items": len(items), "pages": 1}
    return items, record
