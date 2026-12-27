"""Write the totals of the radar tests to a file anyone can read. No village, no position.

The village scores are private, so for a long time the headline ("AUC 0.21, it failed")
was only ever a number in a report. This reads the private score files that
``score_run.py`` and ``score_series.py`` leave in a local/ folder and saves the counts:

    python sudan_radar/scripts/radar_totals.py --run change vv 2021 sudan_radar/local/results/vv_2021.json \\
        --run series vh 2021 sudan_radar/local/results/series_vh_2021.json \\
        --write sudan_radar/results/radar_test/totals.csv

One row per test, echo (vv or vh) and comparison year:

* change  the pre-registered change score (needs an AUC of 0.70; the mark for one village is 3.0)
* step    the pre-registered dry-months step score (amendment 5, same marks)
* shift   exploratory: whether a village got darker than the land around it
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from sudan_radar.validate import roc_auc  # noqa: E402

MARK = 3.0
FEWEST = 5  # a group smaller than this is not written
COLUMNS = ["test", "echo", "compared_with", "burned", "comparison", "auc",
           "burned_over_mark", "comparison_over_mark", "burned_darker", "comparison_darker"]


def total(test: str, echo: str, year: str, scores: dict) -> dict:
    """Counts for one set of private scores. Burned rows are the ``yhrl24-NN`` ids."""

    groups = {True: [], False: []}
    for site, value in scores.items():
        if value is not None and value == value:  # leaves out NaN
            groups[site.startswith("yhrl24-")].append(value)
    burned, other = groups[True], groups[False]
    if min(len(burned), len(other)) < FEWEST:
        raise SystemExit(f"{test} {echo} {year}: fewer than {FEWEST} places in a group; not written")
    row = {"test": test, "echo": echo, "compared_with": year, "burned": len(burned), "comparison": len(other),
           "auc": round(roc_auc(burned, other), 3)}
    if test == "shift":
        return {**row, "burned_darker": sum(v < 0 for v in burned), "comparison_darker": sum(v < 0 for v in other)}
    return {**row, "burned_over_mark": sum(v >= MARK for v in burned), "comparison_over_mark": sum(v >= MARK for v in other)}


def rows_of(kind: str, echo: str, year: str, saved: dict) -> list[dict]:
    if kind == "change":
        return [total("change", echo, year, saved["scores"])]
    return [total("step", echo, year, saved["scores"]), total("shift", echo, year, saved["shift"])]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", nargs=4, action="append", required=True, metavar=("KIND", "ECHO", "YEAR", "FILE"),
                        help="KIND is change (from score_run.py) or series (from score_series.py)")
    parser.add_argument("--write", type=Path, required=True)
    args = parser.parse_args(argv)
    rows = [row for kind, echo, year, path in args.run for row in rows_of(kind, echo, year, json.loads(Path(path).read_text()))]
    args.write.parent.mkdir(parents=True, exist_ok=True)
    with open(args.write, "w", newline="", encoding="utf-8") as handle:
        out = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    print(f"{len(rows)} rows in {args.write}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
