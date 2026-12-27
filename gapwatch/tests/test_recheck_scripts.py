"""The scripts that check the published counts a second way. Every number here is made up for the test."""

import importlib.util
from pathlib import Path

import numpy as np
import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def script(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_forecast_tally_counts_both_kinds_of_miss():
    got = script("forecast_test").tally(forecast=[0, 0, 2, 1], planned=[0, 0, 1, 1], seen=[1, 0, 1, 0])
    assert (got["forecast_no_pass"], got["of_those_already_seen"]) == (2, 1)
    assert (got["planned_by_test_day"], got["of_those_not_seen"]) == (2, 1)


def test_who_covered_splits_dark_land_and_weighs_it_by_size():
    g = {"y": np.array([0, 0, 0, 60, 0]), "iso": np.array(["AAA", "AAA", "AAA", "AAA", ""])}
    before = {"all": np.array([6, 6, 1, 6, 6]), "a": np.array([0, 5, 1, 0, 0])}
    after = {"all": np.array([0, 2, 0, 0, 0])}
    world = script("world_recount").who(before, after, g, squares=1)[0]
    # dark: three squares at the equator (size 1 each) and one at 60 degrees (size 0.5); the sea square is left out
    assert world["squares"] == 4 and world["dark_2023"] == 1
    assert world["dark_that_needed_1b"] == round(1.5 / 3.5, 4)
    assert world["dark_that_1a_had_covered"] == world["dark_already_in_2021"] == round(1 / 3.5, 4)


LOG = """2026-01-02T00:00:00.1Z === city check ===
2026-01-02T00:00:01.1Z Testville,TST,2025,asf-all,2025-01-09,sentinel-1c,31
2026-01-02T00:00:01.1Z Testville,TST,2025,asf-all,2025-12-09,sentinel-1c,31
2026-01-02T00:00:01.1Z Testville,TST,2025,asf-all,total,{total},
2026-01-02T00:00:02.1Z === end ===
"""


def test_log_rows_are_split_by_quarter_and_must_match_the_printed_total():
    rows_of = script("second_archive_places").rows_of
    row = rows_of(LOG.format(total=2), "1")[0]
    assert [row[k] for k in ("q1", "q2", "q3", "q4", "passes", "read")] == [1, 0, 0, 1, 2, "2026-01-02"]
    with pytest.raises(SystemExit):
        rows_of(LOG.format(total=3), "1")


def test_left_out_events_are_added_to_the_coarse_totals():
    finer = script("finer_outlines")
    coarse = [{"year": "2023", "countries": "2", "events": "90", "events_dark": "9", "weight": "100", "weight_dark": "10"}]
    added = [{"year": "2023", "countries": "1", "events": "10", "events_dark": "1", "weight": "300", "weight_dark": "2"}]
    row = finer.join(coarse, added)[0]
    assert (row["share_events_dark_110m"], row["share_events_dark_10m"]) == ("0.100", "0.100")
    assert (row["share_deaths_dark_110m"], row["share_deaths_dark_10m"]) == ("0.100", "0.030")


def test_left_out_events_keep_their_positions_out_of_git(tmp_path):
    with pytest.raises(SystemExit, match="folder named local"):
        script("finer_outlines").pick(tmp_path / "e.csv", tmp_path / "o.geojson", range(2021, 2022), tmp_path / "out.csv")


def test_nisar_rows_are_read_from_a_job_log_and_joined():
    nisar = script("nisar_table")
    stamp = "2026-12-16T18:00:00.0000000Z "
    log = "\n".join(stamp + line for line in ["=== nisar rows ===", "iso3,year,quarter,cells,share_below_minimum,passes",
                                              "SDN,2026,3,10,0.0,9", "=== end ===", "SDN,2026,4,10,1.0,0"])
    rows = nisar.printed_rows(log)
    assert len(rows) == 1
    ledger = [{"iso3": "SDN", "name": "Sudan", "year": "2026", "quarter": "3", "share_below_minimum": "0.1", "passes": "7"}]
    assert nisar.join(rows, ledger)[0]["sentinel1_share_dark"] == "0.1"


def test_people_tables_are_laid_out_and_a_wrong_total_is_caught(tmp_path):
    ghsl = script("ghsl_tables")

    def merged(name, rows):
        (tmp_path / name).mkdir()
        ghsl.write(tmp_path / name / "exposure.csv", [dict(zip(("iso3", "year", "events", "weight", "weight_dark"), r)) for r in rows])
        return str(tmp_path / name)
    out = tmp_path / "out"
    out.mkdir()
    year = merged("year", [("AAA", 2025, 8, 4000, 1000), ("BBB", 2025, 4, 400, 0)])
    quarters = [merged(f"q{q}", [("AAA", 2025, 2, 1000, dark), ("BBB", 2025, 1, 100, 0)]) for q, dark in enumerate((1000, 0, 0, 0), 1)]
    ghsl.main(["years", year, "--out", str(out)])
    ghsl.main(["quarters", *quarters, "--out", str(out)])
    assert ghsl.read(out / "ghsl_global.csv") == [{"year": "2025", "countries": "2", "people_per_quarter": "1100",
                                                   "people_dark_per_quarter": "250", "share_people_dark": "0.2273"}]
    assert ghsl.read(out / "ghsl_2025_quarters.csv")[0]["share_people_dark"] == "0.9091"
    assert ghsl.main(["check", "--out", str(out)]) == 0
    rows = ghsl.read(out / "ghsl_global.csv")
    ghsl.write(out / "ghsl_global.csv", [{**rows[0], "people_dark_per_quarter": "300"}])
    assert ghsl.main(["check", "--out", str(out)]) > 0


def test_plan_and_archive_are_compared_square_by_square():
    plan = script("plan_check")
    planned, taken = np.array([1, 1, 0, 0, 1], bool), np.array([1, 0, 0, 0, 1], bool)
    lost, mine = np.array([0, 1, 1, 0, 1], bool), np.array([1, 1, 1, 1, 0], bool)
    got = plan.compare(planned, taken, lost, mine, np.ones(5))
    assert (got["no_planned_pass"], got["no_picture"], got["same_answer"]) == (0.5, 0.75, 0.75)
    assert got["no_picture_and_not_planned"] == got["no_picture_but_on_lost_plan"] == 0.667
    assert got["planned_but_no_picture"] == 0.5


def test_a_plan_that_skips_a_turn_is_seen_per_square():
    from datetime import date

    import shapely
    from shapely.geometry import box, mapping
    tree = shapely.STRtree(shapely.points([0.5, 1.5], [0.5, 0.5]))
    both, one = mapping(box(0, 0, 2, 1)), mapping(box(0, 0, 1, 1))
    items = [{"day": date(2025, 1, day), "pass": ("", "S1X", "7"), "geometry": shape} for day, shape in ((2, both), (14, one))]
    due, again = script("plan_check").turns(items, tree, 2, date(2025, 1, 1), date(2025, 1, 19))
    assert due.tolist() == [True, True] and again.tolist() == [True, False]
