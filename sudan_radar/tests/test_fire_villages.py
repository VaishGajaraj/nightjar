"""fire_villages.py, on made-up places in the open South Atlantic."""

import importlib.util
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("fire_villages", ROOT / "scripts" / "fire_villages.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def site(name, lat, group="g"):
    return {"id": name, "group": group, "lon": -30.0, "lat": lat, "start": date(2024, 3, 31), "end": date(2024, 6, 12)}


def listed(km_north, status="NO DAMAGE", town=""):
    return {"STATUS": status, "SEC_TOWN": town, "LONG_DD": "-30.0", "LAT_DD": str(-40.0 + km_north / 110.57)}


def test_candidates_keep_undamaged_villages_in_the_ring_and_take_the_nearest_dates():
    fv = _load()
    rows = [listed(1.0), listed(5.0), listed(5.0, "DESTROYED"), listed(5.0, town="1"), listed(20.0),
            {**listed(5.0), "LAT_DD": ""}]
    got = fv.candidates(rows, [site("a", -40.0), site("b", -41.0, "far")])
    assert [v["id"] for v in got] == ["v1"]
    assert got[0]["km"] == pytest.approx(5.0) and got[0]["group"] == "g"
    assert (got[0]["start"], got[0]["end"]) == ("2024-03-31", "2024-06-12")


def test_a_village_near_any_burned_village_is_left_out():
    fv = _load()
    # 5 km from "a" but 1 km from "c".
    sites = [site("a", -40.0), site("c", -40.0 + 6.0 / 110.57)]
    assert fv.candidates([listed(5.0)], sites) == []
    # The closer ring picks it up instead, but not a listed village that is the burned one.
    assert [v["id"] for v in fv.candidates([listed(5.0), listed(0.1)], sites, fv.MIN_KM, fv.SAME_KM)] == ["v0"]


def test_flags_and_next_year_follow_the_place_and_its_dates():
    fv = _load()
    here = {**site("a", -40.0)}
    days = [{"day": "2024-04-02", "fires": [["f", -40.0, -30.0, 7]]}]
    assert fv.flags([here, site("b", -41.0)], days, 1.0) == [True, False]
    assert fv.flags([here], days, 1.0, 8) == [False]
    assert fv.flags([fv.next_year(here)], days, 1.0) == [False]


def test_points_close_to_another_burned_village_are_split_out():
    fv = _load()
    sites = [site("a", -40.0), site("b", -40.0 + 5.5 / 110.57)]
    near, far = fv.split_points([d for d in fv.fc.discs(sites) if d["kind"].startswith("shift")], sites)
    # a's northern point is 0.5 km from b, and b's southern point is 0.5 km from a.
    assert {d["n"] for d in near} == {"a/shift_n", "b/shift_s"} and len(far) == 6


def test_gap_interval_draws_blocks_and_repeats_with_its_seed():
    fv = _load()
    burned = [((k, 0), True) for k in range(10)]
    other = [((k, 0), False) for k in range(10)]
    assert fv.gap_interval(burned, other, resamples=200) == (1.0, 1.0)
    mixed = [((k, 0), k % 2 == 0) for k in range(10)]
    low, high = fv.gap_interval(mixed, other, resamples=200)
    assert 0 < low < 0.5 < high < 1 and fv.gap_interval(mixed, other, resamples=200) == (low, high)
