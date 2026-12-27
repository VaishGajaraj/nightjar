"""Does the crisis-country gap also show on a second flight-tracking network (OpenSky)?

    python second_network.py EXPOSURE_FOLDER [--cells cache/cells] [--squares cache/squares.csv]

Everything else in this folder rests on one network, adsb.lol. This script asks the same
question of the OpenSky Network, which has its own receivers and its own database. OpenSky's
history needs a login, but a researcher (Eugene Pik) published what it heard on every day of
2025 as open files: seconds of airborne flight time heard in each 0.1 degree cell. No aircraft
ids. Zenodo record 19557474, "GET-25", CC BY 4.0, files exposure_grids_2025_MM.zip. Unpack
them into EXPOSURE_FOLDER.

Written down on 26 December 2026, after reading the files' layout and the author's query, and
before any country or square was added up:

- Days: the same 12 days the ledger already used in 2025, the 15th of each month. Three a
  quarter, four quarters.
- Squares: OpenSky's 0.1 degree cells are added into the ledger's 1 degree squares.
- Enough planes on adsb.lol: at least 8 plane sightings a sample day (the ledger's own
  minimum; a sighting is one plane in one 15-minute slot).
- Enough planes on OpenSky: at least 2,400 seconds of heard flight a sample day. OpenSky's
  files hold seconds, not sightings. An airliner needs about 8 minutes to cross a square, and
  that is split over about 1.5 slots, so a sighting is worth about 300 seconds. 8 x 300 = 2,400.
  Half and double (1,200 and 4,800) are reported beside it.
- Divided by: the ledger's own flown land, so both networks are asked about the same land.
- Not compared: the ledger's second rule (at least half of the flights heard). OpenSky's files
  do not say what it missed.
- Countries: the 36 crisis countries, and the EU 27, Norway and Iceland.

What counts as agreement:
 1. The contrast holds if, on OpenSky, the middle crisis country-quarter is below 50% and the
    middle EU, Norway and Iceland one is at 90% or more.
 2. "Most crisis country-quarters are below half" holds if at least 75% of them are.
 3. "2%" holds as a rough size if OpenSky's middle value is between 0% and 15%, the range the
    ledger's own figure moves in from quarter to quarter.
 4. Sudan, Chad, Libya and South Sudan in January to March 2025 count as dark on OpenSky too if
    under 75% of the country's land was heard well enough (the ledger's own "dark" line).
Described, not tested: what the two networks hear together; every day of 2025 in place of the
15ths; each crisis country's own figure on both networks.
Added after the first run, so not a test: land where OpenSky heard a plane and adsb.lol neither
heard nor guessed one (the ledger can not know what it never heard), and which EU countries,
Norway and Iceland fall below 90% on each network.

The two networks have their own receivers and code, but a volunteer can feed both, so
some receivers are shared. OpenSky's files leave out positions without a satellite altitude and
stretches with more than 60 seconds between messages, so they can only read low.

Writes results/second_network.csv (one row per country and quarter, no squares) and
results/second_network.md.
"""
from __future__ import annotations

import argparse
import csv
import statistics
from collections import defaultdict
from pathlib import Path

import numpy as np

from aggregate import COPERNICUS, PER_DAY
from coverage_ledger import load_squares, load_watchlist, quarter_of

HERE = Path(__file__).resolve().parent.parent
PER_DAY_SECONDS = 2400.0
FIELDS = ["iso3", "group", "quarter", "days", "land_km2", "flown_km2", "adsblol_enough_km2", "opensky_enough_km2",
          "opensky_enough_1200_km2", "opensky_enough_4800_km2", "either_enough_km2", "opensky_enough_all_days_km2",
          "opensky_enough_of_all_land_km2", "opensky_only_km2"]


def square_of(lat, lon):
    """The south-west corner of the 1 degree square holding a 0.1 degree cell. The cell is given
    by its centre, rounded to 0.1, so whole tenths are used to avoid 9.999999. Takes arrays."""

    tenth_lat, tenth_lon = np.rint(np.asarray(lat) * 10).astype(int), np.rint(np.asarray(lon) * 10).astype(int)
    return np.minimum(tenth_lat // 10, 89), (tenth_lon // 10 + 180) % 360 - 180


def day_seconds(path: Path) -> dict:
    import pyarrow.parquet as pq

    table = pq.read_table(path, columns=["grid_lat", "grid_lon", "total_seconds"])
    lat, lon = square_of(table["grid_lat"].to_numpy(), table["grid_lon"].to_numpy())
    total = np.bincount((lat + 90) * 360 + lon + 180, weights=table["total_seconds"].to_numpy(), minlength=180 * 360)
    return {(int(i) // 360 - 90, int(i) % 360 - 180): float(total[i]) for i in np.flatnonzero(total)}


def compare(squares: dict, land: dict, adsb: dict, osky: dict, osky_all: dict, days: dict, all_days: dict, group: dict):
    """Rows per country and quarter. adsb[q][square] = (heard, unheard); osky[q][square] = seconds."""

    rows = []
    for q in sorted(adsb):
        t = defaultdict(lambda: defaultdict(float))
        for key, parts in squares.items():
            heard, unheard = adsb[q].get(key, (0, 0))
            flown = heard + unheard > 0
            sec = osky[q].get(key, 0.0)
            a = heard >= PER_DAY * days[q]
            o = sec >= PER_DAY_SECONDS * days[q]
            whole = osky_all[q].get(key, 0.0) >= PER_DAY_SECONDS * all_days[q]
            for iso, km2, _ in parts:
                if iso not in group:
                    continue
                r = t[iso]
                if o:
                    r["opensky_enough_of_all_land_km2"] += km2
                if not flown:
                    r["opensky_only_km2"] += km2 * (sec > 0)
                    continue
                r["flown_km2"] += km2
                r["adsblol_enough_km2"] += km2 * a
                r["opensky_enough_km2"] += km2 * o
                r["opensky_enough_1200_km2"] += km2 * (sec >= PER_DAY_SECONDS / 2 * days[q])
                r["opensky_enough_4800_km2"] += km2 * (sec >= PER_DAY_SECONDS * 2 * days[q])
                r["either_enough_km2"] += km2 * (a or o)
                r["opensky_enough_all_days_km2"] += km2 * whole
        for iso in sorted(group):
            rows.append({"iso3": iso, "group": group[iso], "quarter": q, "days": days[q], "land_km2": round(land[iso]),
                         **{f: round(t[iso][f]) for f in FIELDS[5:]}})
    return rows


def shares(rows, group, col):
    return [r[col] / r["flown_km2"] for r in rows if r["group"] == group and r["flown_km2"] > 0]


def report(rows, names) -> str:
    cols = [("adsblol_enough_km2", "adsb.lol, at least 8 sightings a day"), ("opensky_enough_km2", "OpenSky, at least 2,400 seconds a day"),
            ("opensky_enough_1200_km2", "OpenSky, at least 1,200 seconds"), ("opensky_enough_4800_km2", "OpenSky, at least 4,800 seconds"),
            ("either_enough_km2", "Either network (8 sightings or 2,400 seconds)"),
            ("opensky_enough_all_days_km2", "OpenSky, every day of 2025, not only the 15ths")]
    out = ["# The same question on a second network (OpenSky), 2025", "",
           "Written by `scripts/second_network.py`. The rules and what counts as agreement are at the top of that script and were",
           "written down on 26 December 2026 before anything was added up. Each figure is the share of the land planes flew over",
           "where enough planes were heard. One country in one quarter is one case.", "",
           "| Rule | Crisis countries: middle case | Crisis cases below half | EU, Norway, Iceland: middle case | EU, Norway, Iceland cases below 90% |",
           "|---|---|---|---|---|"]
    stat = {}
    for col, label in cols:
        c, e = shares(rows, "crisis", col), shares(rows, "copernicus", col)
        stat[col] = (statistics.median(c), sum(x < 0.5 for x in c) / len(c), statistics.median(e))
        out.append(f"| {label} | {statistics.median(c):.1%} | {sum(x < 0.5 for x in c)} of {len(c)} | {statistics.median(e):.1%} "
                   f"| {sum(x < 0.9 for x in e)} of {len(e)} |")
    med, below, eu = stat["opensky_enough_km2"]
    say = lambda ok: "agrees" if ok else "does not agree"
    out += ["", "## Against what was written down", "",
            f"1. The contrast: OpenSky {say(med < 0.5 and eu >= 0.9)} ({med:.1%} against {eu:.1%}).",
            f"2. Most crisis cases below half: OpenSky {say(below >= 0.75)} ({below:.0%} of them; the line was 75%).",
            f"3. The size of the middle value: OpenSky {say(med <= 0.15)} ({med:.1%}; the range was 0% to 15%)."]
    dark = []
    for iso in ("SDN", "TCD", "LBY", "SSD"):
        r = next(r for r in rows if r["iso3"] == iso and r["quarter"] == "2025Q1")
        dark.append((names[iso], r["opensky_enough_of_all_land_km2"] / r["land_km2"]))
    out.append(f"4. Dark to flight tracking in January to March 2025: OpenSky {say(all(s < 0.75 for _, s in dark))}. Share of all land "
               "heard well enough: " + ", ".join(f"{n} {s:.0%}" for n, s in dark) + " (the line was 75%).")
    seen = sum(r["opensky_only_km2"] for r in rows if r["group"] == "crisis")
    flown = sum(r["flown_km2"] for r in rows if r["group"] == "crisis")
    out += ["", "## Planes the first network never saw (added after the first run)", "",
            f"Over the four quarters, OpenSky heard at least one plane over crisis-country land equal to {seen / flown:.0%} of the ledger's",
            "flown land, in squares where adsb.lol neither heard a plane nor guessed one. So the ledger's \"flown land\" is too small.",
            "", "## Below 90% in Europe (added after the first run)", "",
            "Quarters of 2025, out of four, in which a country falls below 90%.", "", "| Country | adsb.lol | OpenSky |", "|---|---|---|"]
    for iso in sorted({r["iso3"] for r in rows if r["group"] == "copernicus"}):
        mine = [r for r in rows if r["iso3"] == iso and r["flown_km2"]]
        a, o = (sum(r[c] < 0.9 * r["flown_km2"] for r in mine) for c in ("adsblol_enough_km2", "opensky_enough_km2"))
        if a or o:
            out.append(f"| {iso} | {a} | {o} |")
    none = [i for i in {r["iso3"] for r in rows if r["group"] == "crisis"} if any(r["flown_km2"] for r in rows if r["iso3"] == i)
            and not any(r["either_enough_km2"] for r in rows if r["iso3"] == i)]
    out += ["", f"In {len(none)} crisis countries neither network heard enough planes over any land in any quarter of 2025: "
            + ", ".join(sorted(names[i] for i in none)) + "."]
    out += ["", "## Crisis countries, all four quarters of 2025 added together", "",
            "Lebanon and the Palestinian territories are left out: at this grid they only show their neighbours' squares.", "",
            "| Country | adsb.lol | OpenSky | Either |", "|---|---|---|---|"]
    for iso in sorted({r["iso3"] for r in rows if r["group"] == "crisis"}, key=lambda i: names[i]):
        mine = [r for r in rows if r["iso3"] == iso]
        flown = sum(r["flown_km2"] for r in mine)
        if flown and iso not in ("LBN", "PSE"):
            out.append(f"| {names[iso]} | " + " | ".join(f"{sum(r[c] for r in mine) / flown:.0%}" for c in
                       ("adsblol_enough_km2", "opensky_enough_km2", "either_enough_km2")) + " |")
    return "\n".join(out) + "\n"


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("exposure", type=Path)
    ap.add_argument("--cells", type=Path, default=HERE / "cache/cells")
    ap.add_argument("--squares", type=Path, default=HERE / "cache/squares.csv")
    a = ap.parse_args(argv)
    squares, land = load_squares(a.squares)
    crisis = load_watchlist()
    group = {**{i: "crisis" for i in crisis}, **{i: "copernicus" for i in COPERNICUS}}
    names = dict(crisis)
    adsb = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    osky, osky_all = defaultdict(lambda: defaultdict(float)), defaultdict(lambda: defaultdict(float))
    days, all_days = defaultdict(int), defaultdict(int)
    for path in sorted(a.exposure.rglob("exposure_grid_2025*.parquet")):
        d = path.stem[-8:]
        q, seconds, sample = quarter_of(f"{d[:4]}-{d[4:6]}-{d[6:]}"), day_seconds(path), d[6:] == "15"
        all_days[q] += 1
        for key, s in seconds.items():
            osky_all[q][key] += s
            if sample:
                osky[q][key] += s
        if sample:
            days[q] += 1
            with open(a.cells / f"{d[:4]}-{d[4:6]}-{d[6:]}.csv", newline="") as fh:
                for r in csv.DictReader(fh):
                    cell = adsb[q][(int(r["lat0"]), int(r["lon0"]))]
                    cell[0] += int(r["heard"])
                    cell[1] += int(r["unheard"])
    if sorted(days.items()) != [(f"2025Q{i}", 3) for i in (1, 2, 3, 4)]:
        raise SystemExit(f"expected the 15th of all 12 months of 2025, got {dict(days)}")
    print("days of OpenSky read per quarter:", dict(all_days))
    rows = compare(squares, land, adsb, osky, osky_all, days, all_days, group)
    with open(HERE / "results/second_network.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    (HERE / "results/second_network.md").write_text(report(rows, names), encoding="utf-8")


if __name__ == "__main__":
    main()
