"""The events the coarse country map leaves out, counted with the finest one.

`gapwatch exposure` puts each event in a country with Natural Earth's coarse outlines (110m),
which drop small islands and stretches of coast. Two steps, with one search in between:

    python gapwatch/scripts/finer_outlines.py pick gapwatch/local/ucdp/GEDEvent_v26_1.csv \\
        --outlines gapwatch/local/ne_110m_admin_0_countries.geojson --from-year 2021 --to-year 2025 \\
        --out gapwatch/local/ucdp/outside110.csv
    gapwatch exposure --events gapwatch/local/ucdp/outside110.csv --from-year 2021 --to-year 2025 \\
        --at point --outlines 10m --local gapwatch/local/10m --out gapwatch/local/finer
    python gapwatch/scripts/finer_outlines.py join gapwatch/ledger/conflict/totals.csv \\
        gapwatch/local/finer/totals.csv --out gapwatch/ledger/conflict/finer_outlines/totals.csv

`pick` keeps positions, so it only writes inside a folder named local. `join` holds counts per
year only. Years with no coarse total (2026, whose events are UCDP's early list) keep their old row.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from hcommon.events import cell_of, place_in_areas, read_events
from hcommon.regions import load_countries

FIELDS = ["year", "added_countries", "added_events", "added_events_dark", "added_deaths", "added_deaths_dark",
          "share_events_dark_110m", "share_events_dark_10m", "share_deaths_dark_110m", "share_deaths_dark_10m"]


def pick(events_file: Path, outlines: Path, years: range, out: Path) -> int:
    if "local" not in out.resolve().parts:
        raise SystemExit("--out must sit in a folder named local: positions never go into git")
    events, _ = read_events(events_file, keep=lambda row: int(row["date_start"][:4]) in years)
    placed, _ = place_in_areas(events, load_countries(outlines))
    inside = {id(e) for group in placed.values() for e in group}
    left = [e for e in events if id(e) not in inside]
    with out.open("w", newline="", encoding="utf-8") as handle:
        w = csv.writer(handle, lineterminator="\n")
        w.writerow(["date_start", "latitude", "longitude", "best", "where_prec"])
        w.writerows([e.day.isoformat(), e.lat, e.lon, e.weight, 1] for e in left)
    return len(left)


def join(coarse: list[dict], finer: list[dict]) -> list[dict]:
    """The coarse map's yearly totals with the left-out events added."""

    out, base = [], {r["year"]: r for r in coarse}
    for f in finer:
        c = base[f["year"]]
        share = lambda part, whole: f"{part / whole if whole else 0:.3f}"
        n = lambda r, k: float(r[k])
        out.append({"year": f["year"], "added_countries": f["countries"], "added_events": f["events"],
                    "added_events_dark": f["events_dark"], "added_deaths": f["weight"], "added_deaths_dark": f["weight_dark"],
                    "share_events_dark_110m": share(n(c, "events_dark"), n(c, "events")),
                    "share_events_dark_10m": share(n(c, "events_dark") + n(f, "events_dark"), n(c, "events") + n(f, "events")),
                    "share_deaths_dark_110m": share(n(c, "weight_dark"), n(c, "weight")),
                    "share_deaths_dark_10m": share(n(c, "weight_dark") + n(f, "weight_dark"), n(c, "weight") + n(f, "weight"))})
    return out


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("pick")
    a.add_argument("events", type=Path)
    a.add_argument("--outlines", type=Path, required=True)
    a.add_argument("--from-year", type=int, required=True)
    a.add_argument("--to-year", type=int, required=True)
    a.add_argument("--out", type=Path, required=True)
    b = sub.add_parser("join")
    b.add_argument("coarse", type=Path)
    b.add_argument("finer", type=Path)
    b.add_argument("--out", type=Path, required=True)
    args = p.parse_args(argv)
    if args.cmd == "pick":
        print(pick(args.events, args.outlines, range(args.from_year, args.to_year + 1), args.out), "events outside every coarse outline")
        return
    read = lambda f: list(csv.DictReader(f.open(encoding="utf-8")))
    rows = join(read(args.coarse), read(args.finer))
    new = {r["year"] for r in rows}
    old = [r for r in read(args.out) if r["year"] not in new] if args.out.exists() else []
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        w = csv.DictWriter(handle, FIELDS)  # this table was saved with Windows line ends
        w.writeheader()
        w.writerows(sorted(rows + old, key=lambda r: r["year"]))


if __name__ == "__main__":
    main()
