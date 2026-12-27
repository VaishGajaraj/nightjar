"""The second event list: one incident counts once, and is spread over its state (made-up rows)."""

import importlib.util
from datetime import datetime
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "second_list.py"
spec = importlib.util.spec_from_file_location("second_list", SCRIPT)
second = importlib.util.module_from_spec(spec)
spec.loader.exec_module(second)


def test_low_middle_and_high_shares():
    got = second.spread([(1, 1.0), (1, 0.5), (2, 0.0)])
    assert got == {"total": 4, "low": 0.25, "middle": 0.375, "high": 0.5}
    assert second.spread([])["middle"] is None


def test_state_names_from_two_publishers_meet():
    assert second.clean("Al Khartum State") == second.clean("Khartoum") == "khartoum"
    assert second.clean("South Kordufan") == "south kordofan"
    assert second.plain("Ta'izz Governorate") == second.plain("Taizz")


def test_an_incident_in_two_files_counts_once(tmp_path, monkeypatch):
    openpyxl = pytest.importorskip("openpyxl")
    monkeypatch.setattr(second, "FILES", {"a": "", "b": ""})
    for name, column, killed in (("a", "Health Workers Killed", 2), ("b", "Camp Resident Killed", 3)):
        book = openpyxl.Workbook()
        book.active.append(["Date", "Country ISO", "Admin 1", column, "SiND Event ID"])
        book.active.append([datetime(2024, 5, 1), "XXX", "Made-up State", killed, 7])
        book.save(tmp_path / f"{name}.xlsx")
    (only,) = second.incidents(tmp_path)
    assert (only["day"], sum(only["killed"].values())) == ("2024-05-01", 5)
