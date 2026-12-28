"""The same worst case from NASA's copy of the radar archive, by whole countries. Shares no counting code with unplaced_bounds.py.

    python gapwatch/scripts/unplaced_nasa.py gapwatch/local/ucdp/GEDEvent_v26_1.csv --out gapwatch/ledger/conflict/unplaced/nasa.csv

`unplaced_bounds.py` searches Microsoft's copy again and draws its own regions. This uses only tables already
saved here: each country's dark share per quarter, once from Microsoft's copy and once from NASA's
(`gapwatch/ledger/second_archive/`). A death with no exact place could have been in the dark if any of
its country's land was, in any quarter the event touches. Regions are ignored, so the answer is
higher than it needs to be. Written after the main count was seen, as a check on it.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

LEDGERS = Path(__file__).resolve().parents[1] / "ledger"
SAVED = {"Microsoft": ("ledger.csv", "world/ledger.csv"), "NASA": ("second_archive/crisis.csv", "second_archive/world.csv")}
# UCDP's names where they differ from the ledgers'.
SAME = {"Russia (Soviet Union)": "Russia", "Yemen (North Yemen)": "Yemen", "DR Congo (Zaire)": "DR Congo", "Myanmar (Burma)": "Myanmar",
        "Kingdom of eSwatini (Swaziland)": "eSwatini"}


def land(files) -> dict:
    out = {}
    for name in files:
        with (LEDGERS / name).open(newline="", encoding="utf-8") as handle:
            for r in csv.DictReader(handle):
                if r["share_below_minimum"]:
                    out[(r["name"], int(r["year"]) * 4 + int(r["quarter"]) - 1)] = float(r["share_below_minimum"])
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("events", type=Path)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args(argv)
    ledgers, rows, unmatched = {k: land(v) for k, v in SAVED.items()}, defaultdict(lambda: [0, 0, 0]), defaultdict(int)
    with a.events.open(newline="", encoding="utf-8") as handle:
        for r in csv.DictReader(handle):
            year = r["date_start"][:4]
            if int(r["where_prec"]) <= 3 or not "2022" <= year <= "2025":
                continue
            country, deaths = SAME.get(r["country"], r["country"]), int(r["best"])
            first, last = (int(d[:4]) * 4 + (int(d[5:7]) - 1) // 3 for d in (r["date_start"], r["date_end"]))
            for copy, table in ledgers.items():
                seen = [table.get((country, q)) for q in range(first, last + 1)]
                if None in seen:
                    unmatched[(copy, r["country"])] += deaths
                for area in ("World", {"Ethiopia": "Ethiopia", "Ukraine": "Ukraine"}.get(country)):
                    if area:
                        t = rows[(copy, area, year)]
                        t[0] += deaths
                        t[1] += deaths * (None in seen)
                        t[2] += deaths * any(s is None or s > 0 for s in seen)
    print("no saved radar row (counted as possibly dark):", dict(unmatched))
    with a.out.open("w", newline="", encoding="utf-8") as handle:
        w = csv.writer(handle, lineterminator="\n")
        w.writerow(["archive_copy", "area", "year", "deaths_unplaced", "of_them_no_radar_row", "could_be_dark"])
        w.writerows([*k, *v] for k, v in sorted(rows.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
