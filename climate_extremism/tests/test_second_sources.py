"""Checks of the second-source scripts, with made-up numbers and made-up stations."""

import importlib.util
from pathlib import Path

from climex import study

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def made_up_table(rise):
    """Every area at D = 0.5, and the treated areas higher by ``rise`` after their onset."""
    onset = {p.treated: p.onset for p in study.PAIRS}
    return {k: {y: {"D": 0.5 + 0.001 * (y % 3) + (rise if y > onset.get(k, 9999) else 0)} for y in range(1999, 2026)}
            for k in study.AREAS}


def test_no_rise_is_the_same_answer_and_a_big_rise_is_not():
    third = load("third_record")
    flat, steep = third.pair_test(made_up_table(0.0)), third.pair_test(made_up_table(0.3))
    assert flat["same_answer_as_part_1"] and not flat["passes"]
    assert steep["passes"] and steep["areas_up"] == 5 and not steep["same_answer_as_part_1"]


def test_a_filled_in_zero_is_not_a_rain_report():
    g = load("gauges_other_archives")
    text = ("DATE,LATITUDE,LONGITUDE,PRCP,PRCP_ATTRIBUTES\n2001-06-01,1,2, 0.00,I\n2001-06-02,1,2,99.99, \n"
            "2001-07-01,1,2, 0.12,G\n2001-01-01,1,2, 0.12,G\n")
    assert g.gsod_counts(text) == ((2.0, 1.0), 1, 3)


def test_station_lists_keep_places_inside_and_drop_missing_values():
    from shapely.geometry import box

    g = load("gauges_other_archives")
    text = "source,latitude,longitude,value\nA,15,-1,20\nB,15,-1,-9999\nC,24,-12,5\n"
    assert g.listed_places(text, {"made up": box(-2, 14, 0, 16)}) == [("made up", "A", (-1.0, 15.0))]


def test_a_year_of_files_changes_its_checksum_when_one_file_changes():
    lister = load("rain_file_list")
    files = [{"key": "b", "size": 2, "etag": "y-3"}, {"key": "a", "size": 1, "etag": "x"}]
    row = lister.year_line("made up", 2001, files)
    assert (row["files"], row["bytes"], row["etag_is_md5"]) == (2, 3, 1)
    assert row["list_sha256"] == lister.year_line("made up", 2001, files[::-1])["list_sha256"]
    assert row["list_sha256"] != lister.year_line("made up", 2001, [files[0], {**files[1], "etag": "z"}])["list_sha256"]
