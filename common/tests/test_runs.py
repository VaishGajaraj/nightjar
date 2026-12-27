"""The shared run rule. The rows here are hand-written cases for the rule itself."""

from hcommon.runs import consecutive_runs, quarter_index


def runs(rows):
    return [[r["i"] for r in run] for run in consecutive_runs(
        rows, group=lambda r: r["g"], index=lambda r: r["i"], holds=lambda r: r["on"])]


def test_a_missing_period_or_a_false_row_ends_a_run():
    rows = [{"g": "a", "i": i, "on": on} for i, on in [(1, True), (2, True), (4, True), (5, False), (6, True)]]
    assert runs(rows) == [[1, 2], [4], [6]]


def test_groups_are_kept_apart_and_order_does_not_matter():
    rows = [{"g": "b", "i": 2, "on": True}, {"g": "a", "i": 1, "on": True}, {"g": "b", "i": 1, "on": True}]
    assert sorted(runs(rows)) == [[1], [1, 2]]


def test_quarter_index_steps_by_one():
    assert quarter_index("2024 Q4") + 1 == quarter_index("2025 Q1")
