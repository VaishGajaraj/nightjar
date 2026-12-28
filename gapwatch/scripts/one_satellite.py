"""Was the 2022-2025 radar hole new, or the one-satellite map coming back?

    python scripts/one_satellite.py --early local/early2016/*/ledger.csv \
        --later ledger/world/ledger.csv ledger/ledger.csv --outlines local/ne_110m_admin_0_countries.geojson \
        --out ledger/world/one_satellite.csv

Sentinel-1 flew alone twice: Sentinel-1A from its start until Sentinel-1B's data
opened on 26 September 2016, and again after Sentinel-1B failed on 23 December 2021
until Sentinel-1C's data arrived in spring 2025. An ESA talk described the
second period's plan as "tuned to preserve time series worldwide", "compared to 2016"
(FRINGE 2023, slide 8). This compares each country's dark share in the first half of
2016 (one satellite, after the first year of ramp-up) with 2023 (one satellite) and
with 2019 to 2021 (two satellites).

Dark share is the ledger's share of 0.25 degree squares with fewer passes than its
minimum in a quarter, averaged over the quarters named. The "none_" columns use the
ledger's share of squares with no pass at all, which matters here: in 2016 one
satellite still glanced at much of the land once or twice a quarter, while in 2023
most of what fell below the minimum got nothing. Country areas, for the global
figure, are taken on the ellipsoid from the same Natural Earth outlines. Countries only.
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

PERIODS = {
    "one_2016h1": [(2016, 1), (2016, 2)],
    "two_2019_2021": [(y, q) for y in (2019, 2020, 2021) for q in (1, 2, 3, 4)],
    "one_2023": [(2023, q) for q in (1, 2, 3, 4)],
}


def read(paths) -> dict:
    out: dict = {}
    for path in paths:
        for r in csv.DictReader(open(path)):
            out[(r["iso3"], int(r["year"]), int(r["quarter"]))] = (r["name"], float(r["share_below_minimum"]),
                                                               float(r["share_with_none"]))
    return out


def areas(outlines: Path) -> dict:
    from gapwatch.weigh import country_areas  # shared with other projects

    return country_areas(outlines)


def spearman(x: list, y: list) -> float:
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    rx, ry = ranks(x), ranks(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    return cov / math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))


def compare(rows: dict, area: dict) -> list[dict]:
    codes = sorted({k[0] for k in rows})
    table = []
    for code in codes:
        vals = {}
        for col, prefix in ((1, ""), (2, "none_")):
            for name, quarters in PERIODS.items():
                got = [rows[(code, y, q)][col] for y, q in quarters if (code, y, q) in rows]
                vals[prefix + name] = sum(got) / len(got) if len(got) == len(quarters) else None
        if None in vals.values() or code not in area:
            continue
        table.append({"iso3": code, "name": next(v[0] for k, v in rows.items() if k[0] == code),
                      "area_km2": round(area[code]), **{k: round(v, 3) for k, v in vals.items()}})
    return table


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--early", nargs="+", required=True)
    ap.add_argument("--later", nargs="+", required=True)
    ap.add_argument("--outlines", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    rows = read(a.early)
    rows.update(read(a.later))
    table = compare(rows, areas(a.outlines))
    left_out = sorted({k[0] for k in rows} - {r["iso3"] for r in table})
    if left_out:  # a country missing a quarter would otherwise vanish from the world share unseen
        print("LEFT OUT, not every quarter present: " + ", ".join(left_out))
    with open(a.out, "w", newline="") as handle:
        w = csv.DictWriter(handle, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    land = sum(r["area_km2"] for r in table)
    print(f"{len(table)} countries, {land / 1e6:.1f} million km2")
    for name in PERIODS:
        dark = sum(r["area_km2"] * r[name] for r in table)
        none = sum(r["area_km2"] * r["none_" + name] for r in table)
        print(f"{name}: {dark / land:.1%} of land dark ({dark / 1e6:.1f} million km2), "
              f"{none / land:.1%} with no pass at all")
    d16 = sum(r["area_km2"] * r["one_2016h1"] for r in table)
    d23 = sum(r["area_km2"] * r["one_2023"] for r in table)
    most = sum(r["area_km2"] * min(r["one_2016h1"], r["one_2023"]) for r in table)
    least = sum(r["area_km2"] * max(0.0, r["one_2016h1"] + r["one_2023"] - 1) for r in table)
    print(f"2023 dark land also dark in 2016 H1, within each country: between {least / d23:.0%} and {most / d23:.0%}")
    print(f"Spearman rank correlation across countries, 2016 H1 vs 2023: "
          f"{spearman([r['one_2016h1'] for r in table], [r['one_2023'] for r in table]):.2f}")
    big = sorted(table, key=lambda r: -r["area_km2"] * r["one_2023"])[:12]
    print("largest dark areas in 2023 (country: 2016 H1 / 2019-21 / 2023):")
    for r in big:
        print(f"  {r['name']}: {r['one_2016h1']:.0%} / {r['two_2019_2021']:.0%} / {r['one_2023']:.0%}")
    new = [r for r in table if r["one_2023"] >= 0.25 and r["one_2016h1"] < 0.10]
    print("dark (25%+) in 2023 but under 10% in 2016 H1: " + ", ".join(f"{r['name']} {r['one_2016h1']:.0%}->{r['one_2023']:.0%}" for r in sorted(new, key=lambda r: -r['one_2023'])))
    gone = [r for r in table if r["one_2016h1"] >= 0.25 and r["one_2023"] < 0.10]
    print(f"dark (25%+) in 2016 H1 but under 10% in 2023: {len(gone)} countries, " + ", ".join(r["name"] for r in sorted(gone, key=lambda r: -r['area_km2'])[:15]))

    lost = sorted(table, key=lambda r: -r["area_km2"] * (r["none_one_2023"] - r["none_one_2016h1"]))[:10]
    print("most land newly without any pass, 2016 H1 to 2023 (share with no pass, and dark share):")
    for r in lost:
        print(f"  {r['name']}: none {r['none_one_2016h1']:.0%}->{r['none_one_2023']:.0%}, "
              f"dark {r['one_2016h1']:.0%}->{r['one_2023']:.0%}")


if __name__ == "__main__":
    main()
