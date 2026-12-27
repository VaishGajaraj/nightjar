"""Save the single-town checks of NASA's archive (ASF) from the job logs they were printed to.

`city_check.py --archive asf` runs on GitHub's machines, because NASA's search can't be reached
from everywhere. GitHub deletes the logs after a while. This keeps their counts: one row per
place and year, with the radar passes in each quarter.

    gh api repos/VaishGajaraj/nightjar/actions/jobs/JOB_ID/logs > logs/JOB_ID.log
    python gapwatch/scripts/second_archive_places.py logs/*.log --out gapwatch/ledger/second_archive/places.csv

Names and counts only, never a position. A year still running when the job ran is marked by `read`,
the day of the job.
"""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

STAMP = re.compile(r"^\ufeff?(\d{4}-\d\d-\d\d)T\S+Z ")
MODES = {"asf": "land mode", "asf-all": "every mode"}
FIELDS = ["place", "iso3", "year", "modes", "q1", "q2", "q3", "q4", "passes", "read", "job"]


def rows_of(log: str, job: str) -> list[dict]:
    """The rows between `=== city check ===` and `=== end ===`, whichever of the two forms was printed."""

    out, inside = {}, False
    for raw in log.splitlines():
        stamp = STAMP.match(raw)
        line = raw[stamp.end():] if stamp else raw
        if line == "=== city check ===":
            inside = True
        elif line.startswith("=== end"):
            inside = False
        elif inside and stamp:
            p = line.split(",")
            if len(p) == 9 and p[4] in MODES:  # place,iso3,population,year,archive,q1..q4
                key, quarters = (p[0], p[1], p[3], p[4]), [int(n) for n in p[5:]]
                out[key] = (quarters, stamp[1])
            elif len(p) == 7 and p[3] in MODES:  # place,iso3,year,archive,day,platform,track, or a total
                key = (p[0], p[1], p[2], p[3])
                quarters = out.setdefault(key, ([0, 0, 0, 0], stamp[1]))[0]
                if p[4] == "total":
                    if sum(quarters) != int(p[5]):
                        raise SystemExit(f"job {job}: {p[0]} {p[2]} lists {sum(quarters)} passes, its total says {p[5]}")
                else:
                    quarters[(int(p[4][5:7]) - 1) // 3] += 1
    return [{"place": k[0], "iso3": k[1], "year": k[2], "modes": MODES[k[3]], **dict(zip(("q1", "q2", "q3", "q4"), q)),
             "passes": sum(q), "read": day, "job": job} for k, (q, day) in out.items()]


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("logs", type=Path, nargs="+")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args(argv)
    rows = {}
    for path in a.logs:
        for r in rows_of(path.read_text(encoding="utf-8"), path.stem):
            rows.setdefault((r["place"], r["iso3"], r["year"], r["modes"]), []).append(r)
    # the newest job wins where two counted the same year
    kept = [max(same, key=lambda r: (r["read"], r["job"])) for same in rows.values()]
    kept.sort(key=lambda r: (r["iso3"], r["place"], r["modes"], r["year"]))
    with a.out.open("w", newline="", encoding="utf-8") as handle:
        out = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        out.writeheader()
        out.writerows(kept)
    print(f"{len(kept)} rows, {len({(r['place'], r['iso3']) for r in kept})} places")


if __name__ == "__main__":
    main()
