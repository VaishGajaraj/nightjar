"""Record, for each sample day counted, which archive files were read and what came out.

    python day_record.py [CACHE_DIR]

Reads cache/cells/ (day_cells.py) and cache/gaps/ (day_gaps.py) and writes results/days.csv,
one row a day: the release, how many archive files and aircraft traces were read, how many
positions came by satellite relay (should be 0), the day's totals, and fingerprints (SHA-256)
of the per-square counts. The per-square files are not published by this script, so a
fingerprint is how somebody who counts a day again can tell whether they got the same thing.
The first is of the whole cells file. The second is of the square and gap-count columns only,
because the seconds beside them are a rounded sum and can differ by 1 with the order of adding.
A day with no gap count has a blank there. No square, aircraft or receiver is named.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
FIELDS = ["day", "release", "archive_files", "aircraft_traces", "satellite_relayed_positions", "squares",
          "heard_slots", "unheard_slots", "nic_positions", "nic_low_positions", "cruise_gaps", "cells_sha256",
          "gap_counts_sha256"]


def gap_counts(path: Path) -> tuple[int | str, str]:
    if not path.exists():
        return "", ""
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    text = "".join(f"{r['lat0']},{r['lon0']},{r['gaps']}\n" for r in rows)
    return sum(int(r["gaps"]) for r in rows), hashlib.sha256(text.encode()).hexdigest()


def record(cache: Path) -> list[dict]:
    out = []
    for path in sorted((cache / "cells").glob("*.csv")):
        meta = json.loads(path.with_suffix(".json").read_text())
        with open(path, newline="") as fh:
            rows = list(csv.DictReader(fh))
        total = lambda col: sum(int(r[col]) for r in rows)
        gaps, gaps_sha = gap_counts(cache / "gaps" / path.name)
        out.append(dict(zip(FIELDS, [
            path.stem, meta["release"], len(meta["files"]), meta["trace_files"],
            meta.get("position_types", {}).get("adsc", 0), len(rows), total("heard"), total("unheard"),
            total("nic_n"), total("nic_low"), gaps, hashlib.sha256(path.read_bytes()).hexdigest(), gaps_sha])))
    return out


def main(cache: Path = HERE / "cache", out: Path = HERE / "results/days.csv") -> None:
    rows = record(cache)
    if not rows:
        raise SystemExit(f"no day counts in {cache / 'cells'}")
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} days written to {out}")


if __name__ == "__main__":
    main(*(Path(a) for a in sys.argv[1:2]))
