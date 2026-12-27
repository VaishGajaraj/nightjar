"""Work out findings O, P and Q a second time, with code that shares nothing with the first.

    python recount_tests.py --squares SQUARES.csv --cells DIR [--gaps DIR] --name "which day counts"

The rules are the pre-registered ones in ../README.md. Only numpy is used: not hcommon.stats
and not the self_blinding or jamming_gaps scripts, so a slip there would show up as a
difference. SQUARES.csv comes from country_squares.py. Adds one row per test to
results/tests_recount.csv (rows with the same name are replaced). The first run's day counts
are public, on this repository's adsb-ledger branch, so anyone can repeat O and P with

    git archive origin/adsb-ledger adsb_ledger/results/cells | tar -x -C SOME_FOLDER

Totals only: no square, coordinate or list of jammed places is written.
"""
from __future__ import annotations

import argparse
import csv
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "results/tests_recount.csv"
FIELDS = ["name", "test", "days", "squares", "jammed_square_days", "clean_square_days", "median_difference",
          "squares_lower", "squares_higher", "p", "inside_easa_median", "elsewhere_median", "bar", "supported"]
EASA = set("EST LVA LTU POL FIN SWE DNK DEU RUS UKR ROU BGR TUR GEO MDA CYP CYN ISR LBN SYR EGY LBY GRC MLT TUN DZA "
           "MAR PSE IRQ IRN JOR SAU KWT ARE QAT BHR OMN YEM NOR ISL".split())
DRAWS = 5000


def table(folder: Path, cols: list[str]) -> dict:
    out = {}
    for path in sorted(folder.glob("*.csv")):
        with open(path, newline="") as fh:
            out[path.stem[:10]] = {(int(r["lat0"]), int(r["lon0"])): [int(r[c]) for c in cols] for r in csv.DictReader(fh)}
    return out


def jammed(low: int, n: int):
    """True for a jammed day, False for a clean one, None when it is neither or cannot be judged."""
    if n < 200 or 0.02 < low / n < 0.10:
        return None
    return low / n >= 0.10


def observations(cells: dict, gaps: dict) -> dict:
    o, p, q = defaultdict(list), defaultdict(list), defaultdict(list)
    for day, squares in cells.items():
        for (la, lo), (heard, unheard, n, low) in squares.items():
            if heard + unheard < 50:
                continue
            share = heard / (heard + unheard)
            own = jammed(low, n)
            if own is not None:
                o[la, lo].append((own, share))
                cruise, count = gaps.get(day, {}).get((la, lo), (0, 0))
                if cruise >= 3600:
                    q[la, lo].append((own, math.log2((count + 0.5) * 3600 / cruise)))
            ring = [squares.get((la + a, (lo + b + 180) % 360 - 180), (0, 0, 0, 0))
                    for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
            around = jammed(sum(r[3] for r in ring), sum(r[2] for r in ring))
            if around is not None:
                p[la, lo].append((around, share))
    return {"O": o, "P": p, "Q": q}


def test(units: dict, which: str, country: dict, seed: int = 1) -> dict:
    units = {k: (np.array([f for f, _ in v]), np.array([x for _, x in v])) for k, v in units.items()
             if sum(f for f, _ in v) >= 3 and sum(not f for f, _ in v) >= 3}
    if len(units) < 20:
        return {"test": which, "squares": len(units), "supported": "too few squares"}
    d = np.round([x[f].mean() - x[~f].mean() for f, x in units.values()], 12)
    rng, shuffled = np.random.default_rng(seed), np.empty((DRAWS, len(units)))
    for i, (f, x) in enumerate(units.values()):
        n1 = int(f.sum())
        s = x[np.argsort(rng.random((DRAWS, len(x))), axis=1)[:, :n1]].sum(1)
        shuffled[:, i] = s / n1 - (x.sum() - s) / (len(x) - n1)
    m, medians = np.median(d), np.median(np.round(shuffled, 12), axis=1)
    beyond = (medians >= m) if which == "Q" else (medians <= m)
    p, bar = (1 + beyond.sum()) / (DRAWS + 1), 1.0 if which == "Q" else -0.02
    inside = np.array([country.get(k) in EASA for k in units])
    land = np.array([k in country for k in units])
    mid = lambda mask: f"{np.median(d[mask]):.3f}" if mask.any() else ""
    return {"test": which, "squares": len(units), "jammed_square_days": sum(int(f.sum()) for f, _ in units.values()),
            "clean_square_days": sum(int((~f).sum()) for f, _ in units.values()), "median_difference": f"{m:.3f}",
            "squares_lower": int((d < 0).sum()), "squares_higher": int((d > 0).sum()), "p": f"{p:.4f}",
            "inside_easa_median": mid(inside), "elsewhere_median": mid(land & ~inside), "bar": bar,
            "supported": "yes" if p < 0.05 and (m >= bar if which == "Q" else m <= bar) else "no"}


def main(argv=None) -> None:
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("--squares", type=Path, required=True)
    a.add_argument("--cells", type=Path, required=True)
    a.add_argument("--gaps", type=Path)
    a.add_argument("--name", required=True)
    a.add_argument("--out", type=Path, default=OUT)
    args = a.parse_args(argv)
    best: dict = {}
    with open(args.squares, newline="") as fh:
        for r in csv.DictReader(fh):
            k = int(r["lat0"]), int(r["lon0"])
            best[k] = max(best.get(k, (0.0, "")), (float(r["frac"]), r["iso3"]))
    country = {k: v[1] for k, v in best.items()}
    cells = table(args.cells, ["heard", "unheard", "nic_n", "nic_low"])
    gaps = table(args.gaps, ["cruise_s", "gaps"]) if args.gaps else {}
    kept = []
    if args.out.exists():
        with open(args.out, newline="") as fh:
            kept = [r for r in csv.DictReader(fh) if r["name"] != args.name]
    new = [{"name": args.name, "days": len(cells), **test(u, w, country)}
           for w, u in observations(cells, gaps).items() if w != "Q" or gaps]
    with open(args.out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, restval="")
        w.writeheader()
        w.writerows(kept + new)
    for r in new:
        print(r)


if __name__ == "__main__":
    main()
