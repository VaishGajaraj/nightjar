"""Save the second archive's ledgers (NASA's Alaska Satellite Facility, ASF) from a job log,
and compare them with the committed ones.

NASA's archive is counted on GitHub's machines (`.github/workflows/gapwatch.yml`, jobs `ledger`
and `world`), and the results expire there after 400 days. The `ledger-print` job writes them
to its log. This turns that log into the committed files, so a reader can redo the comparison.

    gh api repos/VaishGajaraj/nightjar/actions/jobs/JOB_ID/logs > job.log
    python gapwatch/scripts/second_archive.py save job.log --table 50437463372/gapwatch-ledger-50437463372 \
        --out gapwatch/ledger/second_archive/crisis.csv
    python gapwatch/scripts/second_archive.py compare        # rewrites compare.csv

The pass counts and satellite names are left out: in runs before 23 December 2026 they
counted the whole search box around a country, not the country.
"""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

LEDGER = Path(__file__).resolve().parents[1] / "ledger"
PAIRS = {"crisis": LEDGER / "ledger.csv", "world": LEDGER / "world/ledger.csv"}
DROP = ("passes", "platforms")
SHARES = ("share_below_minimum", "share_with_none", "area_share_below_minimum", "area_share_with_none")
STAMP = re.compile(r"^\ufeff?\S+Z ")


def table(log: str, name: str) -> list[dict]:
    """The rows printed between `=== earlier/NAME/asf/ledger.csv ===` and `=== end ===`."""

    lines, inside = [], False
    for line in log.splitlines():
        line = STAMP.sub("", line)
        if line == f"=== earlier/{name}/asf/ledger.csv ===":
            inside = True
        elif inside and line.startswith("=== end"):
            return list(csv.DictReader(lines))
        elif inside:
            lines.append(line)
    raise SystemExit(f"no finished table for {name} in the log")


def write(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        out = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def compare(ledger: str, first: list[dict], second: list[dict], gap: float = 0.10, dark: float = 0.25) -> list[dict]:
    """For each share: how many country-quarters both archives hold, how many differ by more
    than `gap`, how many fall on different sides of the `dark` line, and the largest gap."""

    key = lambda r: (r["iso3"], r["year"], r["quarter"])
    other = {key(r): r for r in second}
    out = []
    for col in SHARES:
        both = [(key(r), float(r[col]), float(other[key(r)][col])) for r in first if key(r) in other]
        worst = max(both, key=lambda b: abs(b[1] - b[2]))
        far = [b for b in both if abs(b[1] - b[2]) > gap]
        out.append({"ledger": ledger, "share": col, "country_quarters": len(both), "only_in_first": len(first) - len(both),
                    "differ_by_over_10_points": len(far), "countries_that_differ": " ".join(sorted({b[0][0] for b in far})),
                    "on_other_side_of_25_percent": sum((b[1] >= dark) != (b[2] >= dark) for b in both),
                    "largest_gap": f"{abs(worst[1] - worst[2]):.3f}", "largest_gap_at": "{} {} Q{}".format(*worst[0]),
                    "first_archive": worst[1], "second_archive": worst[2]})
    return out


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("save")
    s.add_argument("log", type=Path)
    s.add_argument("--table", required=True, help="RUN_ID/ARTIFACT_NAME as printed in the log")
    s.add_argument("--out", type=Path, required=True)
    sub.add_parser("compare")
    a = p.parse_args(argv)
    if a.cmd == "save":
        write(a.out, [{k: v for k, v in r.items() if k not in DROP} for r in table(a.log.read_text(encoding="utf-8"), a.table)])
        return
    rows = []
    for name, path in PAIRS.items():
        read = lambda f: list(csv.DictReader(f.open(encoding="utf-8")))
        rows += compare(name, read(path), read(LEDGER / f"second_archive/{name}.csv"))
    write(LEDGER / "second_archive/compare.csv", rows)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
