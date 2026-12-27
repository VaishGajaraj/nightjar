"""Fishing in radar gaps: small hand-made tables, checked against answers worked out by hand."""

import importlib.util
import io
import sys
import zipfile
from pathlib import Path

import numpy as np

from hcommon import fishing

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


dark = load("fishing_dark")
looks = load("switchoff_looks")


def square(west, south, east, north):
    return {"type": "Polygon", "coordinates": [[[west, south], [east, south], [east, north], [west, north], [west, south]]]}


def zipped(path, files):
    with zipfile.ZipFile(path, "w") as out:
        for name, body in files.items():
            out.writestr(name, body)
    return path


def test_a_box_can_cross_the_date_line_or_greenwich():
    assert fishing.in_box(-179.5, 0, (130, -20, 210, 20)) and not fishing.in_box(-140, 0, (130, -20, 210, 20))
    assert fishing.in_box(5, 0, (330, -10, 370, 25)) and fishing.in_box(-20, 0, (330, -10, 370, 25))
    assert dark.search_boxes((130, -20, 210, 20)) == [(130, -20, 180, 20), (-180, -20, -150, 20)]
    assert dark.search_boxes((330, -10, 370, 25)) == [(-30, -10, 0, 25), (0, -10, 10, 25)]


def test_an_outline_over_the_date_line_covers_the_sea_it_really_covers():
    grid = dark.Grid((170, -2, 190, 2))
    ring = {"type": "Polygon", "coordinates": [[[179, -1], [-179, -1], [-179, 1], [179, 1], [179, -1]]]}
    seen = grid.seen([{"geometry": ring}])
    assert seen.sum() == 8 * 8  # two degrees by two degrees of quarter-degree squares
    assert grid.lon[seen].min() > 179 and grid.lon[seen].max() < 181


def test_a_picture_east_of_greenwich_counts_in_a_box_that_ends_past_360():
    grid = dark.Grid((350, 0, 370, 10))
    assert grid.seen([{"geometry": square(4, 4, 6, 6)}]).sum() == 64


def test_effort_keeps_tuna_gear_in_the_box_and_the_share_is_weighted_by_hours(tmp_path):
    head = "date,year,month,cell_ll_lat,cell_ll_lon,flag,geartype,hours,fishing_hours,mmsi_present\n"
    body = (head + "2024-01-01,2024,1,0.1,150.1,JPN,drifting_longlines,10,6,1\n"
            "2024-01-01,2024,1,0.1,-175.0,USA,tuna_purse_seines,5,2,1\n"
            "2024-01-01,2024,1,0.1,150.1,JPN,trawlers,9,9,1\n"
            "2024-01-01,2024,1,40.0,150.1,JPN,drifting_longlines,9,9,1\n")
    rows = list(fishing.effort(zipped(tmp_path / "e.zip", {"a.csv": body}), (130, -20, 210, 20)))
    assert [(r["flag"], r["gear"], r["fishing"]) for r in rows] == [("JPN", "longline", 6.0), ("USA", "purse seine", 2.0)]
    grid = dark.Grid((130, -20, 210, 20))
    seen = grid.seen([{"geometry": square(-176, -1, -174, 1)}])  # only the US boat's square was pictured
    table = dark.effort_rows(2024, rows, grid, seen, np.full(grid.lon.size, "high seas", dtype=object))
    whole = next(r for r in table if (r["gear"], r["flag"], r["waters"]) == ("all", "all", "all"))
    assert whole["share_no_picture"] == 0.75


def test_map_square_codes():
    assert fishing.square("6105160") == (160.0, 5.0, 165.0, 10.0)
    assert fishing.square("6205160.0") == (160.0, -10.0, 165.0, -5.0)
    assert fishing.square("6300175") == (180.0, -5.0, 185.0, 0.0)
    assert fishing.square("5400175") == (184.0, 0.0, 185.0, 1.0)


def test_catch_gives_a_floor_an_even_spread_and_a_ceiling():
    box = (150, 0, 160, 5)
    grid = dark.Grid(box)
    seen = {2024: grid.seen([{"geometry": square(150, 0, 152.5, 5)}])}  # half of the first square, none of the second
    catch = [{"year": 2024, "gear": "01.1", "square": "6100150", "tonnes": 100.0},
             {"year": 2024, "gear": "01.1", "square": "6100155", "tonnes": 300.0}]
    rows = dark.catch_rows(catch, box, grid, seen, np.full(grid.lon.size, 999.0))
    whole = next(r for r in rows if r["gear"] == "all")
    assert (whole["none_seen"], whole["even"], whole["some_unseen"]) == (0.75, 0.875, 1.0)


def test_waters_are_the_nearest_land_within_200_miles():
    from shapely.geometry import box as rectangle
    grid = dark.Grid((170, -10, 190, 10))
    who, miles = grid.waters({"AAA": rectangle(171, -1, 172, 1), "BBB": rectangle(-172, -1, -171, 1)})
    assert who[grid.index(173, 0)] == "AAA" and who[grid.index(-173, 0)] == "BBB" and who[grid.index(180, 8)] == "high seas"
    assert abs(miles[grid.index(174.0, 0.0)] - 127) < 3  # about two degrees and a bit at the equator


def test_a_look_counts_only_if_it_came_during_the_gap_and_over_the_path():
    event = {"from": (179.0, 0.0), "to": (181.0, 0.0), "start": 1546344000.0, "end": 1546344000.0 + 36000}  # 1 Jan 2019, 12:00
    ring = {"type": "Polygon", "coordinates": [[[179.5, -0.5], [-179.5, -0.5], [-179.5, 0.5], [179.5, 0.5], [179.5, -0.5]]]}
    middle = {"geometry": ring, "time": "2019-01-01T17:00:00Z"}
    late = {"geometry": ring, "time": "2019-01-03T17:00:00Z"}
    early = {"geometry": ring, "time": "2019-01-01T12:30:00Z"}  # during the gap, but the boat was not there yet
    assert looks.looks([event], [middle])["on_path"].tolist() == [True]
    assert looks.looks([event], [late])["within_60_miles"].tolist() == [False]
    answer = looks.looks([event], [early])
    assert answer["on_path"].tolist() == [False] and answer["within_60_miles"].tolist() == [True]
    over_start = {"geometry": square(178.5, -0.5, 179.2, 0.5), "time": "2019-07-01T00:00:00Z"}
    assert looks.looks([event], [over_start])["start_seen_that_year"].tolist() == [True]
    assert looks.looks([event], [])["on_path"].tolist() == [False]


def test_switch_offs_are_read_from_the_study_zip(tmp_path):
    rows = ("gap_id,mmsi,vessel_class,flag,vessel_length_m,vessel_tonnage_gt,gap_start_timestamp,gap_start_lat,gap_start_lon,"
            "gap_start_distance_from_shore_m,gap_end_timestamp,gap_end_lat,gap_end_lon,gap_end_distance_from_shore_m,gap_hours\n"
            "x,1,drifting_longlines,,50,900,2018-03-22 08:00:00+00:00,1.0,-179.0,1,2018-03-22 20:00:00+00:00,1.0,179.0,1,12\n")
    inner = io.BytesIO()
    with zipfile.ZipFile(inner, "w") as z:
        z.writestr("disabling_events.csv", rows)
    path = zipped(tmp_path / "s.zip", {"study-1/data/disabling_events.zip": inner.getvalue()})
    (event,) = fishing.switch_offs(path, (130, -20, 210, 20))
    assert event["from"] == (181.0, 1.0) and event["to"] == (179.0, 1.0) and event["flag"] == "UNKNOWN"
    assert event["end"] - event["start"] == 12 * 3600


quiet = load("quiet_trackers")


def test_the_same_boats_are_followed_and_small_fleets_are_not_named():
    gears = {f"n{i}": ("purse seine", "JPN" if i < 10 else "TUV") for i in range(12)} | {"l1": ("longline", "CHN")}
    first = {b: (100.0, 5) for b in gears} | {"n11": (3.0, 1)}  # n11 was heard for under a day, so it is not followed
    last = {b: (40.0 if gears[b][0] == "purse seine" else 90.0, 5) for b in gears}
    rows = {(r["gear"], r["flag"]): r for r in quiet.same_boat_rows(first, last, gears, (2018, 2024))}
    assert set(rows) == {("purse seine", "all"), ("purse seine", "JPN"), ("longline", "all")}
    assert (rows[("purse seine", "all")]["same_boats"], rows[("purse seine", "all")]["change"]) == (11, -0.6)
    assert rows[("longline", "all")]["change"] == -0.1


def test_tracked_days_are_set_against_reported_days_band_by_band():
    box = (130, -20, 210, 20)
    assert [b[0] for b in quiet.bands(box)] == ["all", "130 to 140", "140 to 160", "160 to 180", "180 to 200", "200 to 210"]
    tracked = {(2024, n, s): 0.0 for n, _, _ in quiet.bands(box) for s in (True, False)} | {(2024, "all", True): 480.0}
    rows = quiet.tracker_rows([2024], box, tracked, {(2024, n): 0.0 for n, _, _ in quiet.bands(box)} | {(2024, "all"): 100.0})
    assert rows[0]["tracked_per_100_reported"] == 20.0 and rows[1]["tracked_per_100_reported"] == ""


def test_every_label_is_counted_so_a_relabelled_boat_would_show():
    rows = quiet.label_rows([2018], {(2018, "tuna_purse_seines"): 48.0, (2018, "fishing"): 24.0, (2018, "trawlers"): 24.0})
    assert [(r["label"], r["tracked_days"]) for r in rows] == [("tuna net boats", 2), ("longliners", 0), ("every other label", 2)]


def test_boat_files_and_reported_effort(tmp_path):
    listing = tmp_path / "boats.csv"
    listing.write_text("mmsi,year,flag_gfw,vessel_class_gfw\n7,2018,JPN,trawlers\n7,2020,JPN,tuna_purse_seines\n8,2020,,trawlers\n")
    boats = fishing.boat_gears(listing)
    assert boats == {"7": ("purse seine", "JPN")}
    daily = zipped(tmp_path / "d.zip", {"1.csv": "date,cell_ll_lat,cell_ll_lon,mmsi,hours,fishing_hours\n2024-01-01,0,-179,7,2,0\n2024-01-01,1,150,7,3,0\n",
                                        "2.csv": "date,cell_ll_lat,cell_ll_lon,mmsi,hours,fishing_hours\n2024-01-02,0,150,7,4,0\n2024-01-02,0,100,7,9,0\n2024-01-02,0,150,8,9,0\n"})
    assert fishing.boat_hours(daily, (130, -20, 210, 20), boats) == {"7": (9.0, 2)}
    effort = tmp_path / "effort.csv"
    effort.write_text("source_authority,gear_type,geographic_identifier,measurement_unit,measurement_value,year\n"
                      "WCPFC,01.1,6105160,FDAYS,5,2024\nWCPFC,1.10,6105160,SETS,9,2024\nIOTC,01.1,6105160,FDAYS,7,2024\nWCPFC,09.1,6105160,FDAYS,3,2024\n")
    assert [r["amount"] for r in fishing.reported_effort(effort, [2024], "WCPFC", "1.1", "FDAYS")] == [5.0]
