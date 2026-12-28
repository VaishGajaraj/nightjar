"""The whole-country worst case from the saved tables (made-up rows)."""

import csv
import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "unplaced_nasa.py"
spec = importlib.util.spec_from_file_location("unplaced_nasa", SCRIPT)
un = importlib.util.module_from_spec(spec)
spec.loader.exec_module(un)


def test_any_dark_land_in_any_quarter_counts_and_a_missing_row_does_too(tmp_path, monkeypatch):
    head = "name,year,quarter,share_below_minimum\n"
    (tmp_path / "a.csv").write_text(head + "Ukraine,2022,1,0.0\nUkraine,2022,2,0.0\nMali,2022,1,0.0\nMali,2022,2,0.01\n")
    monkeypatch.setattr(un, "LEDGERS", tmp_path)
    monkeypatch.setattr(un, "SAVED", {"NASA": ("a.csv",)})
    events = tmp_path / "e.csv"
    events.write_text("country,where_prec,date_start,date_end,best\n"
                      "Ukraine,6,2022-02-24,2022-06-30,100\n"  # both quarters seen
                      "Mali,4,2022-03-01,2022-04-02,10\n"  # touches the quarter with dark land
                      "Mali,4,2022-03-01,2022-03-02,5\n"  # does not
                      "Mali,1,2022-05-01,2022-05-01,999\n"  # has a place, so it is not counted here
                      "Atlantis,6,2022-01-01,2022-01-01,7\n")  # no radar row
    out = tmp_path / "o.csv"
    assert un.main([str(events), "--out", str(out)]) == 0
    world = next(r for r in csv.DictReader(out.open()) if r["area"] == "World")
    assert (world["deaths_unplaced"], world["of_them_no_radar_row"], world["could_be_dark"]) == ("122", "7", "17")
