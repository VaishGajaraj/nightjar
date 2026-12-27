"""MADE-UP DATA FOR TESTING THE CODE ONLY.

One test per shared-helper fault found in the 23 December 2026 re-review. The shapes,
numbers and replies below are invented and describe no real place.
"""

import json
from datetime import date

import numpy as np
import pytest
from shapely.geometry import box, mapping

from hcommon import buildings, regions, s2ndvi, safety, stats


def _square(x):
    return mapping(box(x, 0, x + 1, 1))


def test_a_country_with_two_codes_is_listed_once(tmp_path):
    features = [{"properties": {"ISO_A3": "AAA", "ADM0_A3": "AAB"}, "geometry": _square(0)},
                {"properties": {"ISO_A3": "-99", "ADM0_A3": "CCC"}, "geometry": _square(5)}]
    body = json.dumps({"features": features}).encode()
    found = regions.load_countries(tmp_path / "c.geojson", fetch=lambda url: body)
    assert sorted(found) == ["AAA", "CCC"]


def test_scene_search_reads_every_page(monkeypatch):
    asked = []

    def fetch(url, *, body, headers):
        asked.append(json.loads(body))
        if "token" not in asked[-1]:
            return json.dumps({"features": [{"id": "a"}, {"id": "b"}],
                               "links": [{"rel": "next", "body": {"token": "next:b"}}]}).encode()
        return json.dumps({"features": [{"id": "c"}], "links": []}).encode()

    monkeypatch.setattr(s2ndvi, "fetch", fetch)
    items = s2ndvi.search(0.0, 0.0, date(2020, 1, 1), date(2020, 12, 31))
    assert [i["id"] for i in items] == ["a", "b", "c"]
    assert asked[1]["datetime"] == asked[0]["datetime"]


def test_shape_guard_looks_inside_tuples_and_reads_either_order():
    with pytest.raises(ValueError):
        safety.assert_no_shapes({"rows": ({"lat": 1.0},)})
    with pytest.raises(ValueError):  # longitude first, three digits before the point
        safety.assert_no_coordinates_in_text("at " + ", ".join(["123.45678", "12.34567"]))


def test_a_disc_over_a_cell_border_reads_both_files():
    pytest.importorskip("s2sphere")
    point = [(0.0005, 10.0)]  # about 55 m east of a level 4 border (longitude 0)
    assert len(buildings.cell_tokens(point)) == 1
    assert len(buildings.cell_tokens(point, radius_m=200)) == 2


def test_shared_years_widen_the_interval_when_pairs_share_a_control():
    rng = np.random.default_rng(0)
    years = range(24)
    control = rng.normal(size=24)
    pairs = [({y: 0.2 * rng.normal() - control[y] for y in years}, list(range(12)), list(range(12, 24)))
             for _ in range(4)]
    alone = stats.bootstrap_mean_did(pairs, draws=1000, seed=0)
    shared = stats.bootstrap_mean_did(pairs, draws=1000, seed=0, shared_years=True)
    assert alone[0] == shared[0]
    assert shared[2] - shared[1] > 1.5 * (alone[2] - alone[1])  # four copies of one control are one, not four


def test_a_busy_host_is_asked_again_after_the_wait_it_names(monkeypatch):
    import io
    import urllib.error
    import urllib.request

    from hcommon import http

    calls, waits = [], []

    def opened(request, timeout):
        calls.append(request.full_url)
        if len(calls) == 1:
            raise urllib.error.HTTPError(request.full_url, 429, "busy", {"Retry-After": "9"}, None)
        return io.BytesIO(b"ok")

    monkeypatch.setattr(urllib.request, "urlopen", opened)
    assert http.fetch("https://example.org/x", sleep=waits.append) == b"ok"
    assert waits == [9.0]


def test_a_refusal_is_not_retried(monkeypatch):
    import urllib.error
    import urllib.request

    from hcommon import http

    calls = []

    def opened(request, timeout):
        calls.append(1)
        raise urllib.error.HTTPError(request.full_url, 403, "no", {}, None)

    monkeypatch.setattr(urllib.request, "urlopen", opened)
    with pytest.raises(urllib.error.HTTPError):
        http.fetch("https://example.org/x", sleep=lambda s: None)
    assert calls == [1]


def test_load_countries_leaves_no_half_written_map_when_the_download_fails(tmp_path):
    import pytest
    from hcommon import regions

    def broken(url):
        raise OSError("connection dropped")

    cache = tmp_path / "c.geojson"
    with pytest.raises(OSError):
        regions.load_countries(cache, fetch=broken)
    assert not cache.exists() and not list(tmp_path.iterdir())


def test_a_different_map_from_the_pinned_release_is_refused(tmp_path):
    cache = tmp_path / "ne_110m.geojson"
    cache.write_text(json.dumps({"features": []}), encoding="utf-8")
    with pytest.raises(SystemExit, match="is not Natural Earth v5.1.2"):
        regions.load_countries(cache)
