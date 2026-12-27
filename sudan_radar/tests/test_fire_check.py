import importlib.util
import math
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("fire_check", ROOT / "scripts" / "fire_check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_look_classes_follow_the_product_legend():
    fc = _load()
    assert fc.look([0, 0, 0, 0, 3, 0, 0, 0, 0, 0]) == "cloudy"
    assert fc.look([0, 0, 0, 0, 3, 1, 0, 0, 0, 0]) == "clear"
    assert fc.look([0, 0, 0, 0, 3, 0, 0, 1, 0, 0]) == "fire"
    assert fc.look([2, 1, 0, 0, 0, 0, 0, 0, 0, 0]) == "unusable"
    assert fc.look([0] * 10) == "unusable"


def test_fisher_one_sided_matches_hand_computed_tail():
    fc = _load()
    # Table [[3, 1], [1, 3]]: P(X >= 3) = (C(4,3)C(4,1) + C(4,4)C(4,0)) / C(8,4) = 17/70.
    assert fc.fisher_one_sided(3, 1, 1, 3) == pytest.approx(17 / 70)
    assert fc.fisher_one_sided(0, 4, 4, 0) == pytest.approx(1.0)


def test_discs_shift_by_the_stated_distance_and_add_a_year_later():
    fc = _load()
    # A synthetic site in the open South Atlantic.
    site = {"id": "x", "group": "g", "lon": -30.0, "lat": -40.0,
            "start": date(2024, 3, 31), "end": date(2024, 6, 12)}
    out = fc.discs([site], shift_km=5.0)
    kinds = [d["kind"] for d in out]
    assert kinds == ["site", "shift_n", "shift_s", "shift_e", "shift_w", "placebo"]
    for d in out[1:5]:
        dx = (d["lon"] - site["lon"]) * 111.32 * math.cos(math.radians(site["lat"]))
        dy = (d["lat"] - site["lat"]) * 110.57
        assert math.hypot(dx, dy) == pytest.approx(5.0, rel=1e-6)
    assert out[5]["start"] == date(2025, 3, 31) and out[5]["end"] == date(2025, 6, 12)
    assert [d["n"] for d in out] == ["x/" + k for k in kinds]


def test_out_folder_must_be_git_ignored(tmp_path):
    fc = _load()
    with pytest.raises(SystemExit):
        fc.main(["summary", "--out", str(tmp_path / "results")])


def test_cross_with_source_counts_only_shared_sites():
    fc = _load()
    flagged = {"a": True, "b": False, "c": False, "d": True}
    source = {"a": True, "b": True, "c": False, "e": True}
    cells = fc.cross_with_source(flagged, source)
    assert cells == {(True, True): 1, (True, False): 1, (False, True): 0, (False, False): 1}


def test_disc_keys_are_stable_and_old_records_map_to_them():
    fc = _load()
    # Synthetic sites in the open South Atlantic.
    a = {"id": "a", "group": "g", "lon": -30.0, "lat": -40.0, "start": date(2024, 3, 31), "end": date(2024, 6, 12)}
    b = {"id": "b", "group": "g", "lon": -31.0, "lat": -41.0, "start": date(2024, 3, 31), "end": date(2024, 6, 12)}
    one, both = fc.discs([b]), fc.discs([a, b])
    # the same disc keeps its key whatever else is scanned with it
    assert one[0]["n"] == "b/site" and "b/site" in {d["n"] for d in both}
    # a record from before the change, holding a list position, reads as that disc's key
    old = [{"disc": 6, "counts": [0] * 10}, {"disc": "a/site", "counts": [0] * 10}]
    assert [r["disc"] for r in fc.keyed(old, both)] == [both[6]["n"], "a/site"]


def test_a_scan_folder_refuses_other_settings(tmp_path, monkeypatch):
    fc = _load()
    monkeypatch.setattr(fc, "LOCAL", tmp_path)
    fc.guard_settings(["events_a.csv"], 1.0, 5.0)
    fc.guard_settings(["events_a.csv"], 1.0, 5.0)  # the same settings carry on
    with pytest.raises(SystemExit):
        fc.guard_settings(["events_b.csv"], 1.0, 5.0)
    with pytest.raises(SystemExit):
        fc.guard_settings(["events_a.csv"], 2.0, 5.0)


def test_a_granule_read_on_a_rerun_is_no_longer_a_failure():
    fc = _load()
    log = "a.nc\tURLError\na.nc\tURLError\nb.nc\tOSError\n"
    assert fc.still_failed(log, {"a.nc"}) == {"b.nc"}
    assert fc.still_failed("", set()) == set()


def _ocean_site(days=1):
    # A made-up site in the open South Atlantic.
    return {"id": "x", "group": "some_area", "lon": -30.0, "lat": -40.0,
            "start": date(2024, 4, 1), "end": date(2024, 4, days)}


def test_outline_touches_reads_the_header_text():
    fc = _load()
    box = fc.area_box([_ocean_site()])
    def outline(west, south, east, north):
        ring = [(west, south), (east, south), (east, north), (west, north), (west, south)]
        return ("xx " + "POLYGON" + "((" + ", ".join(f"{x} {y}" for x, y in ring) + ")) yy").encode()

    over, away, dateline = outline(-35, -45, -25, -35), outline(10, 10, 20, 20), outline(-179, -45, 179, -35)
    assert fc.outline_touches(over, box) is True
    assert fc.outline_touches(away, box) is False
    assert fc.outline_touches(dateline, box) is False
    assert fc.outline_touches(b"no outline here", box) is None


def test_flagged_places_needs_the_right_day_distance_and_class():
    fc = _load()
    ds = fc.discs([_ocean_site(days=2)])
    near, far = -40.0 + 0.9 / 110.57, -40.0 + 1.1 / 110.57

    def flags(day, lat, cls, min_class=7):
        return fc.flagged_places(ds, [{"day": day, "fires": [["g", lat, -30.0, cls]]}], 1.0, min_class)

    assert flags("2024-04-02", near, 7)["x/site"] is True
    assert flags("2024-04-03", near, 7)["x/site"] is False  # the day after the window
    assert flags("2024-04-02", far, 7)["x/site"] is False
    assert flags("2024-04-02", near, 7, min_class=8)["x/site"] is False
    assert flags("2025-04-02", near, 9)["x/placebo"] is True


def test_totals_hold_counts_only_and_leave_small_groups_out():
    fc = _load()
    ds = [d for n in range(5) for d in fc.discs([{**_ocean_site(), "id": f"s{n}"}])]
    ds += fc.discs([{**_ocean_site(), "id": "lone", "group": "small"}])
    flagged = {d["n"]: d["n"] in ("s0/site", "s1/site", "s2/shift_n") for d in ds}
    rows = fc.totals_rows(ds, flagged, {d["n"]: False for d in ds})
    assert [(r["area"], r["kind"], r["places"], r["flagged"]) for r in rows] == [
        ("Some Area", "burned", 5, 2), ("Some Area", "shifted 5 km", 20, 1), ("Some Area", "same weeks a year later", 5, 0)]
    assert set(rows[0]) == {"area", "kind", "places", "flagged", "flagged_nominal_or_high"}


def test_file_rows_count_and_fingerprint_names_whatever_their_order():
    fc = _load()
    days = [{"sat": "npp", "day": "2001-01-01", "files": ["b.nc", "a.nc"]}, {"sat": "n20", "day": "2001-01-01", "files": []}]
    rows = fc.file_rows(days)
    assert [(r["satellite"], r["files_over_area"]) for r in rows] == [("n20", 0), ("npp", 2)]
    assert rows[1]["names_sha256"] == fc.file_rows([{**days[0], "files": ["a.nc", "b.nc"]}])[0]["names_sha256"]
