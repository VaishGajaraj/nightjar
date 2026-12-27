"""Lay out the four tables of people living where free radar was dark (the EU's population map).

`scripts/ghsl_cells.py` makes one row per populated map square and quarter, `gapwatch exposure`
says which are dark, and `gapwatch exposure-merge` joins the parts. This is the last step.

    python gapwatch/scripts/ghsl_tables.py years local/ghsl/years_merged --out gapwatch/ledger/people
    python gapwatch/scripts/ghsl_tables.py quarters local/ghsl/2025q1 local/ghsl/2025q2 \\
        local/ghsl/2025q3 local/ghsl/2025q4 --year 2025 --out gapwatch/ledger/people
    python gapwatch/scripts/ghsl_tables.py check --out gapwatch/ledger/people

`years` takes one merged folder that counted every quarter of each year, so its people are divided
by four. `quarters` takes one merged folder per quarter, in order. `check` needs no population map:
it adds the saved country tables up again and sets them beside the saved world tables, and sets the
four quarters of 2025 beside the row for the whole year.

Written on 26 December 2026, a week after the tables. How they were laid out that day was not saved
as code, so this was worked out from the tables. It has not been run on the EU's map, because the
EU's server is down. Country and world totals only.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path


def read(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        out = csv.DictWriter(handle, fieldnames=list(rows[0]))  # line ends as in the saved tables
        out.writeheader()
        out.writerows(rows)


def share(dark: float, everyone: float) -> float:
    return round(dark / everyone, 4) if everyone else 0.0


def by_year(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    """Countries and the world, per year, from a merged run over all four quarters."""

    countries, world = [], {}
    for r in sorted(rows, key=lambda r: (r["iso3"], int(r["year"]))):
        squares, people, dark = int(r["events"]), int(r["weight"]), int(r["weight_dark"])
        if squares % 4:
            raise SystemExit(f"{r['iso3']} {r['year']}: {squares} square-quarters is not four full quarters")
        countries.append({"iso3": r["iso3"], "year": r["year"], "squares": squares // 4, "people_per_quarter": round(people / 4),
                          "people_dark_per_quarter": round(dark / 4), "share_people_dark": share(dark, people)})
        total = world.setdefault(r["year"], [0, 0, 0])
        for i, value in enumerate((1, people, dark)):
            total[i] += value
    return countries, [{"year": year, "countries": n, "people_per_quarter": round(people / 4), "people_dark_per_quarter": round(dark / 4),
                        "share_people_dark": share(dark, people)} for year, (n, people, dark) in sorted(world.items())]


def by_quarter(runs: list[list[dict]], year: str) -> tuple[list[dict], list[dict]]:
    """Countries and the world, per quarter, from one merged run for each quarter."""

    countries, world = [], []
    for q, rows in enumerate(runs, 1):
        mine = [r for r in rows if r["year"] == year]
        countries += [{"iso3": r["iso3"], "period": f"{year} Q{q}", "people": int(r["weight"]), "people_dark": int(r["weight_dark"]),
                       "share_people_dark": share(int(r["weight_dark"]), int(r["weight"]))} for r in mine]
        people, dark = (sum(int(r[k]) for r in mine) for k in ("weight", "weight_dark"))
        world.append({"period": f"{year} Q{q}", "countries": len(mine), "people": people, "people_dark": dark, "share_people_dark": share(dark, people)})
    return sorted(countries, key=lambda r: (r["iso3"], r["period"])), world


def check(folder: Path) -> list[str]:
    """What the saved tables say about each other. One line per comparison, marked OK or DIFFERS."""

    out = []

    def line(what: str, mine: float, saved: float, slack: float) -> None:
        out.append(f"{'OK     ' if abs(mine - saved) <= slack else 'DIFFERS'} {what}: {mine:,.10g} added up, {saved:,.10g} saved")
    countries, world = read(folder / "ghsl_countries.csv"), read(folder / "ghsl_global.csv")
    quarter_countries, quarters = read(folder / "ghsl_2025_quarter_countries.csv"), read(folder / "ghsl_2025_quarters.csv")
    for w in world:
        mine = [r for r in countries if r["year"] == w["year"]]
        line(f"{w['year']} countries", len(mine), int(w["countries"]), 0)
        for column in ("people_per_quarter", "people_dark_per_quarter"):  # each country is rounded to a whole person
            line(f"{w['year']} {column}", sum(int(r[column]) for r in mine), int(w[column]), len(mine) / 2)
        line(f"{w['year']} share", share(int(w["people_dark_per_quarter"]), int(w["people_per_quarter"])), float(w["share_people_dark"]), 0)
    for w in quarters:
        mine = [r for r in quarter_countries if r["period"] == w["period"]]
        line(f"{w['period']} countries", len(mine), int(w["countries"]), 0)
        for column in ("people", "people_dark"):
            line(f"{w['period']} {column}", sum(int(r[column]) for r in mine), int(w[column]), 0)
        line(f"{w['period']} share", share(int(w["people_dark"]), int(w["people"])), float(w["share_people_dark"]), 0)
    year = quarters[0]["period"][:4]
    four = {}
    for r in quarter_countries:
        four.setdefault(r["iso3"], []).append(int(r["people_dark"]))
    far = [r["iso3"] for r in countries if r["year"] == year
           and (len(four.get(r["iso3"], [])) != 4 or abs(sum(four[r["iso3"]]) / 4 - int(r["people_dark_per_quarter"])) > 0.5)]
    line(f"{year} countries whose four quarters do not average to the year ({', '.join(far) or 'none'})", len(far), 0, 0)
    wrong = [r["iso3"] for r in countries if abs(share(int(r["people_dark_per_quarter"]), int(r["people_per_quarter"])) - float(r["share_people_dark"]))
             > 0.0001 + 0.5 / int(r["people_per_quarter"])]
    line("country shares that do not follow from their own row", len(wrong), 0, 0)
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("step", choices=["years", "quarters", "check"])
    p.add_argument("merged", nargs="*", type=Path, help="folders written by gapwatch exposure-merge")
    p.add_argument("--year", default="2025")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args(argv)
    if a.step == "check":
        lines = check(a.out)
        print("\n".join(lines))
        return sum(line.startswith("DIFFERS") for line in lines)
    if len(a.merged) != {"years": 1, "quarters": 4}[a.step]:
        raise SystemExit("years takes one merged folder, quarters takes four in order")
    runs = [read(folder / "exposure.csv") for folder in a.merged]
    if a.step == "years":
        tables = dict(zip(("ghsl_countries.csv", "ghsl_global.csv"), by_year(runs[0])))
    else:
        tables = dict(zip((f"ghsl_{a.year}_quarter_countries.csv", f"ghsl_{a.year}_quarters.csv"), by_quarter(runs, a.year)))
    for name, rows in tables.items():
        write(a.out / name, rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
