"""Runs of consecutive periods in which a condition holds, per group.

Shared by gapwatch's dark spells and the public toolkit's spells and changes, so the
rule for "a run" lives in one place: rows of one group, ordered by an integer period
index, are in the same run while the condition holds and no period is missing.
"""

from __future__ import annotations

from collections.abc import Callable, Hashable, Iterable


def consecutive_runs(rows: Iterable[dict], *, group: Callable[[dict], Hashable],
                     index: Callable[[dict], int], holds: Callable[[dict], bool]) -> list[list[dict]]:
    """Each run is a list of rows, oldest first. Runs come grouped, in time order within a group."""
    by_group: dict[Hashable, list[dict]] = {}
    for row in rows:
        by_group.setdefault(group(row), []).append(row)
    out: list[list[dict]] = []
    for members in by_group.values():
        members.sort(key=index)
        current: list[dict] = []
        previous = None
        for row in members:
            i = index(row)
            if current and (not holds(row) or i != previous + 1):
                out.append(current)
                current = []
            if holds(row):
                current.append(row)
            previous = i
        if current:
            out.append(current)
    return out


def quarter_index(period: str) -> int:
    """'2024 Q1' -> a number that goes up by one each quarter."""
    year, q = period.split(" Q")
    return int(year) * 4 + int(q)
