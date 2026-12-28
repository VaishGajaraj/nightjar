"""Which watched places went dark, or came back, in the latest finished quarter?

    python gapwatch/scripts/watch.py --watchlist gapwatch/data/indo_pacific_watchlist.csv --outlines 10m \
        --zones gapwatch/data/sea_zones.csv --local gapwatch/local --out gapwatch/local/watch

Runs the coverage ledger for last year and this year (countries from a watchlist, sea zones
from a zone list, or both), then compares each place's latest finished quarter with the one
before. A place is listed when its share of squares below three passes crosses the dark line
(25%) either way, or moves by 15 points or more. Writes `alerts.md` and `alerts.csv`, counts
per place and quarter only. It never fails on an alert: an alert is news, not an error.
This is the free first step toward coverage-gap alerts.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))

from gapwatch import ledger  # noqa: E402
from gapwatch.cli import main as gapwatch_main  # noqa: E402

DARK = 0.25
MOVE = 0.15


def transitions(rows: list[dict], *, dark: float = DARK, move: float = MOVE) -> list[dict]:
    """For each place, its latest quarter against the quarter before, when the change matters."""

    by_place: dict[str, list[dict]] = {}
    for row in rows:
        by_place.setdefault(row["iso3"], []).append(row)
    out = []
    for code, place_rows in sorted(by_place.items()):
        place_rows.sort(key=lambda r: (int(r["year"]), int(r["quarter"])))
        if len(place_rows) < 2:
            continue
        before, now = place_rows[-2], place_rows[-1]
        a, b = float(before["share_below_minimum"]), float(now["share_below_minimum"])
        if a < dark <= b:
            kind = "went dark"
        elif b < dark <= a:
            kind = "came back"
        elif abs(b - a) >= move:
            kind = "darker" if b > a else "lighter"
        else:
            continue
        out.append({"code": code, "name": now["name"], "change": kind,
                    "from_quarter": f"{before['year']} Q{before['quarter']}", "from_share": round(a, 3),
                    "to_quarter": f"{now['year']} Q{now['quarter']}", "to_share": round(b, 3)})
    return out


def left_out(folder: Path) -> list[str]:
    """Places a ledger run could not count, from its provenance: the archive's search
    failed, or the outline file has no such place. A quiet page must not hide them."""

    meta = json.loads((folder / "provenance.json").read_text(encoding="utf-8"))["meta"]
    return list(meta.get("search_failed") or []) + list(meta.get("skipped_no_outline") or [])


def write(alerts: list[dict], out: Path, note: str, missing: list[str] | tuple = ()) -> Path:
    out.mkdir(parents=True, exist_ok=True)
    fields = ["code", "name", "change", "from_quarter", "from_share", "to_quarter", "to_share"]
    with (out / "alerts.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(alerts)
    lines = ["# Coverage watch", "", note, ""]
    if not alerts:
        lines.append("No watched place crossed the dark line or moved 15 points in the latest quarter.")
    else:
        lines += ["| Place | Change | Before | Latest |", "|---|---|---|---|"]
        lines += [f"| {a['name']} ({a['code']}) | {a['change']} | {a['from_quarter']}: {a['from_share']:.0%} | "
                  f"{a['to_quarter']}: {a['to_share']:.0%} |" for a in alerts]
    if missing:
        lines += ["", "Not checked this time (the search failed or there is no outline): " + ", ".join(missing) + "."]
    md = out / "alerts.md"
    md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return md


def main(argv=None, *, today=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--watchlist", type=Path)
    p.add_argument("--outlines", choices=["110m", "50m", "10m"], default="110m")
    p.add_argument("--zones", type=Path)
    p.add_argument("--local", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args(argv)
    today = today or date.today()
    first = str(today.year - 1)
    rows, missing = [], []
    if args.watchlist:
        target = args.out / "countries"
        gapwatch_main(["ledger", "--watchlist", str(args.watchlist), "--from-year", first, "--outlines", args.outlines,
                       "--local", str(args.local), "--out", str(target)])
        rows += list(csv.DictReader((target / "ledger.csv").open()))
        missing += left_out(target)
    if args.zones:
        spec = importlib.util.spec_from_file_location("sea_ledger", HERE.parent / "sea_ledger.py")
        sea = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sea)
        target = args.out / "sea"
        sea.main(["--zones", str(args.zones), "--from-year", first, "--local", str(args.local), "--out", str(target)])
        rows += list(csv.DictReader((target / "ledger.csv").open()))
        missing += left_out(target)
    alerts = transitions(rows)
    note = (f"Sentinel-1 on Microsoft Planetary Computer, read {today.isoformat()}. Latest finished quarter against "
            f"the one before; a place is dark when at least {DARK:.0%} of its squares had fewer than three passes.")
    print(write(alerts, args.out, note, missing).read_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
