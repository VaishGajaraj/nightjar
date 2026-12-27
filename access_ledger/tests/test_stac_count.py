"""The STAC counter pages through results and refuses to return a count cut short."""
import importlib.util
import json
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "stac_count", Path(__file__).resolve().parents[1] / "scripts" / "stac_count.py")
stac_count = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(stac_count)


def _page(days, nxt=None):
    page = {"features": [{"properties": {"datetime": f"{d}T10:00:00Z"}} for d in days], "links": []}
    if nxt:
        page["links"].append({"rel": "next", "href": nxt, "method": "GET"})
    return page


def test_count_follows_next_links_and_counts_distinct_days():
    pages = {stac_count.URL: _page(["2024-01-01", "2024-01-01"], "p2"), "p2": _page(["2024-01-02"])}
    calls = []

    def fake(url, body, method):
        calls.append((url, method))
        return pages[url]

    out = stac_count.count("sentinel-1-rtc", [0, 0, 1, 1], "2024-01-01", "2024-01-31", fetch=fake)
    assert (out["items"], out["distinct_days"], out["pages"]) == (3, 2, 2)
    assert calls == [(stac_count.URL, "POST"), ("p2", "GET")]


def test_count_stops_with_an_error_past_the_page_limit():
    def endless(url, body, method):
        return _page(["2024-01-01"], "again")

    with pytest.raises(SystemExit):
        stac_count.count("c", [0, 0, 1, 1], "2024-01-01", "2024-01-02", fetch=endless, max_pages=3)


def test_fetch_sends_a_body_only_for_post(monkeypatch):
    import hcommon.http

    seen = []

    def fake_fetch(url, *, body=None, headers=None, timeout=None, **kw):
        seen.append(body)
        return json.dumps({"features": []}).encode()

    monkeypatch.setattr(hcommon.http, "fetch", fake_fetch)
    stac_count._fetch("u", {"a": 1}, "POST")
    stac_count._fetch("u", {"a": 1}, "GET")
    assert seen == [b'{"a": 1}', None]
