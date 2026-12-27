"""radar_totals.py writes counts only, and refuses small groups. Scores here are invented for the test."""

import importlib.util
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location("radar_totals", Path(__file__).resolve().parents[1] / "scripts/radar_totals.py")
radar_totals = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(radar_totals)


def scores(burned, other):
    return {**{f"yhrl24-{i:02d}": v for i, v in enumerate(burned)}, **{f"pl21-{i:02d}": v for i, v in enumerate(other)}}


def test_counts_and_auc():
    row = radar_totals.total("step", "vv", "2021", scores([1, 2, 3, 4, 5, None], [0, 0, 0, 0, 3.5]))
    assert (row["burned"], row["comparison"], row["burned_over_mark"], row["comparison_over_mark"]) == (5, 5, 3, 1)
    assert row["auc"] == pytest.approx((5 * 4 + 2) / 25)


def test_shift_counts_places_that_got_darker():
    row = radar_totals.total("shift", "vh", "2021", scores([-1, -1, -1, 1, 1], [1, 1, 1, 1, -1]))
    assert (row["burned_darker"], row["comparison_darker"]) == (3, 1)


def test_a_small_group_is_refused():
    with pytest.raises(SystemExit):
        radar_totals.total("change", "vv", "2021", scores([1, 2, 3, 4], [1, 2, 3, 4, 5]))
