"""Planetary Computer RTC search and fetch, with fake transports. Synthetic squares in open ocean."""

import importlib.util
import json
from datetime import date
from pathlib import Path

import numpy as np
import pytest

from sudan_radar.pc_rtc import RtcScene, fetch_token, search_rtc, sign

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "fetch_pc_rtc.py"
HEADER = "event_id,kind,source_org,source_url,state,locality,window_start,window_end,label\n"
SQUARE = {
    "type": "Polygon",
    "coordinates": [[[-33.0, 0.0], [-32.998, 0.0], [-32.998, 0.002], [-33.0, 0.002], [-33.0, 0.0]]],
}


def _item(name, when, orbit=1, state="ascending"):
    return {
        "id": name,
        "properties": {"datetime": when, "sat:relative_orbit": orbit, "sat:orbit_state": state},
        "assets": {"vv": {"href": f"https://example.org/{name}_vv.tif"}, "vh": {"href": f"https://example.org/{name}_vh.tif"}, "rendered_preview": {"href": "x"}},
        "geometry": {"type": "Polygon", "coordinates": []},
    }


def test_search_follows_pages_and_keeps_no_geometry():
    pages = [
        {"features": [_item("b", "2026-05-13T04:00:00Z")], "links": [{"rel": "next", "body": {"token": "next:1"}}]},
        {"features": [_item("a", "2026-05-01T04:00:00Z")], "links": []},
    ]
    bodies = []

    def transport(url, body):
        bodies.append(json.loads(body))
        return json.dumps(pages[len(bodies) - 1]).encode()

    scenes = search_rtc((0.0, 0.0, 1.0, 1.0), date(2026, 5, 1), date(2026, 6, 1), transport=transport)
    assert [scene.scene_id for scene in scenes] == ["a", "b"]
    assert bodies[0]["collections"] == ["sentinel-1-rtc"]
    assert bodies[1]["token"] == "next:1"
    assert scenes[0].track == ("ASCENDING", 1)
    assert scenes[0].href("VV").endswith("a_vv.tif")
    assert not hasattr(scenes[0], "geometry")
    with pytest.raises(KeyError):
        scenes[0].href("hh")


def test_token_and_signing():
    assert fetch_token(transport=lambda url, body: b'{"token": "st=1&sig=abc"}') == "st=1&sig=abc"
    with pytest.raises(RuntimeError):
        fetch_token(transport=lambda url, body: b"{}")
    assert sign("https://example.org/a.tif", "sig=1") == "https://example.org/a.tif?sig=1"
    with pytest.raises(ValueError):
        sign("https://example.org/a.tif?x=1", "sig=1")


def test_fetch_script_clips_scenes_and_writes_a_manifest(tmp_path, monkeypatch, capsys):
    rasterio = pytest.importorskip("rasterio")
    from affine import Affine

    from sudan_radar.loaders import grid_for

    events = tmp_path / "events.csv"
    events.write_text(
        HEADER + "e1,burned,Example Monitor,https://example.org/r,Example State,Example Locality,2026-06-01,2026-06-10,confirmed\n",
        encoding="utf-8",
    )
    local = tmp_path / "local"
    local.mkdir()
    aois = local / "aois.geojson"
    aois.write_text(json.dumps({"features": [{"properties": {"event_id": "e1"}, "geometry": SQUARE}]}), encoding="utf-8")

    grid = grid_for(SQUARE)
    a, _, left, _, e, top = grid.transform
    sources = {}
    for name in ("p1", "p2", "q1", "q2"):
        path = tmp_path / f"{name}.tif"
        with rasterio.open(
            path, "w", driver="GTiff", height=200, width=200, count=1, dtype="float32",
            crs=grid.crs, transform=Affine(20.0, 0, left - 1000.0, 0, -20.0, top + 1000.0),
        ) as dst:
            dst.write(np.full((200, 200), 0.3, dtype="float32"), 1)
        sources[name] = str(path)

    from datetime import datetime, timezone

    def scene(name, day):
        return RtcScene(name, datetime(2026, *day, tzinfo=timezone.utc), "ASCENDING", 1, None, None, (("vv", sources[name]),))

    spec = importlib.util.spec_from_file_location("fetch_pc_rtc", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    found = [scene("p1", (5, 1)), scene("p2", (5, 13)), scene("q1", (6, 20)), scene("q2", (7, 2))]
    monkeypatch.setattr(module, "search_rtc", lambda *args, **kwargs: found)
    monkeypatch.setattr(module, "fetch_token", lambda: "unused")
    monkeypatch.setattr(module, "sign", lambda href, token: href)

    manifest = local / "manifest.json"
    code = module.main(["--events", str(events), "--aois", str(aois), "--scenes", str(local / "scenes"), "--manifest", str(manifest)])
    assert code == 0
    entry = json.loads(manifest.read_text())["e1"]
    assert len(entry["pre"]) == 2 and len(entry["post"]) == 2
    with rasterio.open(entry["pre"][0]) as clipped:
        assert (clipped.height, clipped.width) == grid.shape
        assert np.allclose(clipped.read(1), 0.3)
    printed = json.loads(capsys.readouterr().out)
    assert printed["events_with_usable_stacks"] == {"rainy_season": "1 of 1"}
    assert printed["median_scenes_before_and_after"] == {"burned": [2.0, 2.0]}

    # A fixed track that none of the scenes are on leaves no usable stack.
    code = module.main([
        "--events", str(events), "--aois", str(aois), "--scenes", str(local / "scenes"),
        "--manifest", str(manifest), "--relative-orbit", "138",
    ])
    assert code == 0
    assert json.loads(manifest.read_text()) == {}
    assert json.loads(capsys.readouterr().out)["events_with_usable_stacks"] == {"rainy_season": "0 of 1"}

    with pytest.raises(SystemExit):
        module.main(["--events", str(events), "--aois", str(aois), "--scenes", str(tmp_path / "out"), "--manifest", str(manifest)])


def test_default_transport_retries_server_errors_but_not_client_errors(monkeypatch):
    import io
    import urllib.error

    from sudan_radar import pc_rtc

    calls = []

    def fake_urlopen(request, timeout):
        calls.append(request.full_url)
        if len(calls) < 3:
            raise urllib.error.HTTPError(request.full_url, 502, "Bad Gateway", {}, io.BytesIO(b""))
        return io.BytesIO(b"ok")

    import hcommon.http

    monkeypatch.setattr(hcommon.http.urllib.request, "urlopen", fake_urlopen)
    assert pc_rtc._default_transport("https://example.org/x", None, sleep=lambda s: None) == b"ok"
    assert len(calls) == 3

    def refuse(request, timeout):
        raise urllib.error.HTTPError(request.full_url, 403, "Forbidden", {}, io.BytesIO(b""))

    monkeypatch.setattr(hcommon.http.urllib.request, "urlopen", refuse)
    with pytest.raises(urllib.error.HTTPError):
        pc_rtc._default_transport("https://example.org/x", None, sleep=lambda s: None)

    def drop(request, timeout):
        raise urllib.error.URLError("connection reset")

    monkeypatch.setattr(hcommon.http.urllib.request, "urlopen", drop)
    with pytest.raises(urllib.error.URLError):  # the network error itself, not a wrapper
        pc_rtc._default_transport("https://example.org/x", None, sleep=lambda s: None)


def test_search_transport_retries_a_dropped_connection(monkeypatch):
    import io
    import urllib.error

    import hcommon.http
    from sudan_radar import search

    calls = []

    def flaky(request, timeout):
        calls.append(request.full_url)
        if len(calls) == 1:
            raise urllib.error.URLError("connection reset")
        return io.BytesIO(b"7")

    monkeypatch.setattr(hcommon.http.urllib.request, "urlopen", flaky)
    assert search._default_transport("https://example.org/count", sleep=lambda s: None) == b"7"
    assert len(calls) == 2


def test_frames_of_one_acquisition_count_once_and_are_mosaicked(tmp_path, monkeypatch, capsys):
    pytest.importorskip("rasterio")
    from datetime import datetime, timezone

    from sudan_radar.loaders import grid_for

    spec = importlib.util.spec_from_file_location("fetch_pc_rtc", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    def scene(name, day, hour):
        return RtcScene(name, datetime(2026, *day, hour, tzinfo=timezone.utc), "DESCENDING", 138, None, None, (("vv", name),))

    found = [
        scene("a1", (5, 1), 4), scene("a2", (5, 1), 4),  # two slices of one pass
        scene("b1", (5, 13), 4), scene("c1", (6, 20), 4), scene("d1", (7, 2), 4),
    ]
    reps, frames = module._one_per_day(found)
    assert [r.scene_id for r in reps] == ["a1", "b1", "c1", "d1"]
    assert [f.scene_id for f in frames["a1"]] == ["a1", "a2"]

    grid = grid_for(SQUARE)
    half = np.full(grid.shape, np.nan, dtype="float32")
    half[:, : grid.shape[1] // 2] = 0.2
    other = np.full(grid.shape, 0.4, dtype="float32")
    layers = {"a1": half, "a2": other}
    monkeypatch.setattr(module, "read_geotiff", lambda href, g: layers.get(href, np.full(grid.shape, 0.3, dtype="float32")))
    monkeypatch.setattr(module, "search_rtc", lambda *args, **kwargs: found)
    monkeypatch.setattr(module, "fetch_token", lambda: "unused")
    monkeypatch.setattr(module, "sign", lambda href, token: href)

    events = tmp_path / "events.csv"
    events.write_text(
        HEADER + "e1,burned,Example Monitor,https://example.org/r,Example State,Example Locality,2026-06-01,2026-06-10,confirmed\n",
        encoding="utf-8",
    )
    local = tmp_path / "local"
    local.mkdir()
    aois = local / "aois.geojson"
    aois.write_text(json.dumps({"features": [{"properties": {"event_id": "e1"}, "geometry": SQUARE}]}), encoding="utf-8")
    manifest = local / "manifest.json"
    assert module.main(["--events", str(events), "--aois", str(aois), "--scenes", str(local / "s"), "--manifest", str(manifest)]) == 0
    entry = json.loads(manifest.read_text())["e1"]
    assert len(entry["pre"]) == 2

    import rasterio

    with rasterio.open(entry["pre"][0]) as merged:
        data = merged.read(1)
    assert np.allclose(data[:, : grid.shape[1] // 2], 0.2) and np.allclose(data[:, grid.shape[1] // 2 :], 0.4)
