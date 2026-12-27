"""Join NISAR's country rows, counted on GitHub's machines, with the Sentinel-1 ledger.

NASA's catalogue is searched by the `nisar` job in `.github/workflows/gapwatch.yml`, in six parts.
Each part prints its rows to its log between `=== nisar rows ===` and the next `===` line.

    for id in JOB_IDS; do gh api repos/VaishGajaraj/nightjar/actions/jobs/$id/logs > $id.log; done
    python gapwatch/scripts/nisar_table.py *.log --out gapwatch/ledger/nisar/countries.csv
"""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

LEDGER = Path(__file__).resolve().parents[1] / "ledger/ledger.csv"
FIELDS = ["iso3", "name", "year", "quarter", "cells", "nisar_share_dark", "nisar_passes", "sentinel1_share_dark", "sentinel1_passes"]
STAMP = re.compile(r"^\ufeff?\S+Z ")


def printed_rows(log: str) -> list[dict]:
    lines, inside = [], False
    for line in log.splitlines():
        line = STAMP.sub("", line)
        if line == "=== nisar rows ===":
            inside = True
        elif inside and line.startswith("==="):
            break
        elif inside:
            lines.append(line)
    if not lines:
        raise SystemExit("a log holds no NISAR rows")
    return list(csv.DictReader(lines))


def join(rows: list[dict], ledger: list[dict]) -> list[dict]:
    s1 = {(r["iso3"], r["year"], r["quarter"]): r for r in ledger}
    out = []
    for r in rows:
        s = s1[r["iso3"], r["year"], r["quarter"]]
        out.append({"iso3": r["iso3"], "name": s["name"], "year": r["year"], "quarter": r["quarter"], "cells": r["cells"],
                    "nisar_share_dark": r["share_below_minimum"], "nisar_passes": r["passes"],
                    "sentinel1_share_dark": s["share_below_minimum"], "sentinel1_passes": s["passes"]})
    return sorted(out, key=lambda r: (r["iso3"], r["year"], r["quarter"]))


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("logs", nargs="+", type=Path)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args(argv)
    rows = [r for log in a.logs for r in printed_rows(log.read_text(encoding="utf-8"))]
    with LEDGER.open(encoding="utf-8") as handle:
        table = join(rows, list(csv.DictReader(handle)))
    with a.out.open("w", newline="", encoding="utf-8") as handle:
        w = csv.DictWriter(handle, FIELDS)  # this table was saved with Windows line ends
        w.writeheader()
        w.writerows(table)


if __name__ == "__main__":
    main()
