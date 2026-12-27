"""Part 1's main test again, with a third rainfall record in place of each of the two.

    climex rain                                   # PERSIANN and CMORPH, about 17 GB
    python scripts/third_record.py                # fetches CHIRPS v3 (about 5.5 GB) and writes
                                                  # results/third_record.csv and .json

Part 1 compared two records, PERSIANN-CDR and CMORPH-CDR. If one of them were odd, one pair
could not show it. CHIRPS v3 is made by another group (UC Santa Barbara) from other
satellite data and its own set of rain gauges.

Written on 26 December 2026, before the CHIRPS comparison was run. CHIRPS season totals had
been used here before (part 2), but never this measure. Same areas, seasons, onset years,
measure D, bootstrap and pass rule as PREREGISTRATION.md. For CHIRPS against PERSIANN, and
for CHIRPS against CMORPH:

- Same answer as part 1 ("no sign of drift"): the test does not pass, and the 95% range of
  the mean change in D holds zero.
- Different answer: the test passes (D rises in at least 4 of 5 areas and the whole range is
  above zero), or the whole range is on one side of zero.

All three records lean on rain gauges, and some gauges are shared. So three records that
agree still cannot rule out that all three got worse together.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from climex import agreement, cli, rain, study
from hcommon import ledger_io, stats

FIELDS = ["records", "area", "season_year", "D", "cells"]


def pair_test(table: dict[str, dict[int, dict]]) -> dict:
    """H1 of PREREGISTRATION.md for one pair of records: {area: {season year: {"D": ...}}}."""

    rows, boot = [], []
    for pair in study.PAIRS:
        years = sorted(set(table[pair.treated]) & set(table[pair.control]))
        before, after = study.periods(pair, years)
        gap = stats.gap_series({y: table[pair.treated][y]["D"] for y in years},
                               {y: table[pair.control][y]["D"] for y in years})
        rows.append({"treated": pair.treated, "control": pair.control, "did_D": stats.did(gap, before, after)})
        boot.append((gap, before, after))
    mean, low, high = stats.bootstrap_mean_did(boot, draws=2000, seed=0)
    up = sum(r["did_D"] > 0 for r in rows)
    passes = up >= 4 and low > 0
    return {"pairs": rows, "areas_up": up, "mean_did": mean, "interval_95": [low, high], "passes": passes,
            "same_answer_as_part_1": not passes and low <= 0 <= high}


def season_z(product: str, shapes: dict, local: Path) -> dict:
    """Area to (season years, z per season and cell) for one record."""

    import numpy as np

    years = list(range(study.FIRST_YEAR, study.LAST_YEAR + 1))
    if product == "chirps":  # monthly already: a month is usable where every small square has a value
        import calendar

        sums = np.stack([np.load(local / "chirps" / f"{y}.npz")["sums"] for y in years])
        days = np.array([[calendar.monthrange(y, m)[1] for m in range(1, 13)] for y in years])
        valid = (~np.isnan(sums)) * days[:, :, None, None]
        sums = np.nan_to_num(sums)
    else:
        sums, valid = rain.load_months(product, years, local)
    out = {}
    for key, area in study.AREAS.items():
        rows, cols = agreement.area_cells(shapes[key], rain.STUDY_BOX)
        seasons = study.season_years(area)
        out[key] = (seasons, *agreement.season_totals(sums, valid, study.FIRST_YEAR, seasons, area.season, rows, cols))
    return out


def compare(a: dict, b: dict) -> dict:
    """Measure D per area and season, on cells usable in both records, as in part 1."""

    out = {}
    for key, (seasons, total_a, ok_a) in a.items():
        _, total_b, ok_b = b[key]
        ok = ok_a & ok_b
        found = agreement.measures(agreement.standardise(total_a, ok), agreement.standardise(total_b, ok))
        out[key] = dict(zip(seasons, found))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rain", type=Path, default=cli.LOCAL / "rain")
    ap.add_argument("--out", type=Path, default=cli.RESULTS)
    a = ap.parse_args()
    for year in range(study.FIRST_YEAR, study.LAST_YEAR + 1):
        print(rain.chirps_year(year, a.rain), flush=True)
    shapes = cli.outlines()
    z = {p: season_z(p, shapes, a.rain) for p in ("persiann", "cmorph", "chirps")}
    rows, tests = [], {}
    for one, two in (("persiann", "cmorph"), ("chirps", "persiann"), ("chirps", "cmorph")):
        table = compare(z[one], z[two])
        name = f"{one} and {two}"
        tests[name] = pair_test(table)
        rows += [{"records": name, "area": k, "season_year": y, "D": round(v["D"], 4), "cells": v["cells"]}
                 for k, by in table.items() for y, v in by.items()]
        print(name, tests[name], flush=True)
    ledger_io.write_table(rows, a.out / "third_record.csv", FIELDS,
                          sort_key=lambda r: (r["records"], r["area"], r["season_year"]))
    ledger_io.atomic_write_json(a.out / "third_record.json", tests)


if __name__ == "__main__":
    main()
