"""Could the war deaths with no exact place have been where free radar was dark? The lowest and highest answer.

    python gapwatch/scripts/world_recount.py count --outlines gapwatch/local/ne_10m_admin_0_countries.geojson \\
        --cache gapwatch/local/recount 2021Q1 ... 2025Q4
    python gapwatch/scripts/unplaced_bounds.py gapwatch/local/ucdp/GEDEvent_v26_1.csv \\
        --regions gapwatch/local/ne_10m_admin_1_states_provinces.geojson \\
        --cache gapwatch/local/recount --out gapwatch/ledger/conflict/unplaced

UCDP ties some deaths only to a region or a country. We can't know where in it they happened, so
this does not guess. A death counts in the low number only if every square it could have been in was
dark, in every quarter the event touches. It counts in the high number if any square was, in any
of them. The truth lies between. The rules and the pass marks were written first, in
`gapwatch/docs/preregistration_unplaced.md`.

The events, the outlines and the radar counts stay in a folder named local, out of git. Only country
and year totals are written.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import numpy as np

CELL, SOUTH, NORTH, DARK = 0.25, -60, 84, 3  # the grid of world_recount.py
ROOT = Path(__file__).resolve().parents[2]
YEARS = range(2021, 2026)
PERIODS = [(str(y), {y}) for y in YEARS] + [("2022 to 2024", {2022, 2023, 2024}), ("2022 to 2025", {2022, 2023, 2024, 2025})]
# "wide" and "narrow" were set before the count. The other two were added after seeing it; the README says why.
RULES = ("wide", "wide, own land", "narrow", "narrow, own country")
CLEAR = 0.05  # a country is listed by name when at least this share of its unplaced deaths could have been dark


def quarters(first: str, last: str) -> list[tuple[int, int]]:
    """Every quarter an event touches."""

    a, b = date.fromisoformat(first[:10]), date.fromisoformat(last[:10])
    n = (b.year * 4 + (b.month - 1) // 3) - (a.year * 4 + (a.month - 1) // 3)
    start = a.year * 4 + (a.month - 1) // 3
    return [((start + i) // 4, (start + i) % 4 + 1) for i in range(max(n, 0) + 1)]


def bounds(dark: list[np.ndarray]) -> tuple[float, float, float]:
    """Dark or not, for each square an event could be in, one array a quarter -> low, middle, high."""

    every = np.concatenate(dark)
    return float(every.all()), float(every.mean()), float(every.any())


class Outlines:
    """Regions of the world, the grid squares in each, and which one a point is in."""

    def __init__(self, path: Path):
        import shapely
        from shapely.geometry import shape
        features = [f for f in json.loads(path.read_text(encoding="utf-8"))["features"] if f["geometry"]]
        self.country = [f["properties"]["adm0_a3"] for f in features]
        shapes = np.array([shape(f["geometry"]) for f in features], dtype=object)
        bad = ~shapely.is_valid(shapes)
        shapes[bad] = shapely.make_valid(shapes[bad])
        self.tree = shapely.STRtree(shapes)
        x, y = np.meshgrid(np.arange(-180, 180, CELL) + CELL / 2, np.arange(SOUTH, NORTH, CELL) + CELL / 2)
        square, region = self.tree.query(shapely.points(x.ravel(), y.ravel()), predicate="within")
        order = np.argsort(region, kind="stable")
        cut = np.searchsorted(region[order], np.arange(len(features) + 1))
        self.squares = [square[order][cut[i]:cut[i + 1]] for i in range(len(features))]
        for i, mine in enumerate(self.squares):  # a region too small to hold the middle of a square
            if not len(mine):
                p = shapes[i].representative_point()
                self.squares[i] = np.array([square_of(p.x, p.y)]) if SOUTH <= p.y < NORTH else mine

    def of(self, lon, lat) -> np.ndarray:
        """The region each point is in, or the nearest one within about 30 km, or -1."""

        import shapely
        points, out = shapely.points(lon, lat), np.full(len(lon), -1)
        near = self.tree.query_nearest(points, max_distance=0.3, all_matches=False)
        out[near[0]] = near[1]
        inside = self.tree.query(points, predicate="within")
        out[inside[0]] = inside[1]
        return out


def square_of(lon, lat):
    wide = round(360 / CELL)
    return (np.floor((np.asarray(lat) - SOUTH) / CELL).astype(int) * wide + np.floor((np.asarray(lon) + 180) / CELL).astype(int) % wide)


def read(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as handle:
        return [{"id": r["id"], "country": r["country"], "region": r["adm_1"].strip(), "sides": r["dyad_new_id"], "place": int(r["where_prec"]),
                 "lon": float(r["longitude"]), "lat": float(r["latitude"]), "year": int(r["date_start"][:4]),
                 "quarters": quarters(r["date_start"], r["date_end"]), "deaths": int(r["best"])} for r in csv.DictReader(handle)]


class Areas:
    """Which outlines make up each UCDP country and region, learned from where UCDP puts its own events."""

    def __init__(self, events: list[dict], outlines: Outlines):
        self.outlines, self.regions, countries = outlines, defaultdict(set), defaultdict(Counter)
        self.fought, belongs = defaultdict(Counter), defaultdict(Counter)
        for e in events:
            if e["in"] < 0:
                continue
            if e["place"] <= 3:
                countries[e["country"]][e["in"]] += 1
                belongs[e["in"]][e["country"]] += 1
                self.fought[(e["sides"], e["year"])][e["in"]] += 1
            if e["region"] and e["place"] <= 4:
                self.regions[(e["country"], e["region"])].add(e["in"])
        whole = defaultdict(set)
        for i, code in enumerate(outlines.country):
            whole[code].add(i)
        self.countries = {}
        for name, seen in countries.items():
            codes = Counter()
            for i, n in seen.items():
                codes[outlines.country[i]] += n
            self.countries[name] = set(seen) | whole[codes.most_common(1)[0][0]]
        # A country's own land: leave out each outline where UCDP puts more events under another country.
        most = {i: n.most_common(1)[0][0] for i, n in belongs.items()}
        self.own = {name: {i for i in mine if most.get(i, name) == name} for name, mine in self.countries.items()}

    def could_be(self, e: dict, rule: str, place: int | None = None) -> frozenset:
        """The outlines an event could be in. `place` pretends UCDP knew only that much."""

        place, assume = place or e["place"], rule.split(",")[0]
        within = self.countries if rule == "narrow, own country" else self.own if rule == "wide, own land" else None
        named = self.regions.get((e["country"], e["region"])) if e["region"] else None
        fought = self.fought.get((e["sides"], e["year"]))
        if named and (place == 4 or (place == 5 and assume == "narrow")):
            area = set(named)
        elif assume == "narrow" and fought:
            area = set(fought)
        else:
            area = self.countries.get(e["country"], set())
        inside = area & within.get(e["country"], set()) if within else area
        return frozenset(inside or area)


def judge(events: list[dict], areas: Areas, dark: dict, rule: str, place: int | None = None) -> list[tuple]:
    kept, out = {}, []
    for e in events:
        if (place or e["place"]) == 7:
            out.append((0.0, 0.5, 1.0))
            continue
        key = areas.could_be(e, rule, place), tuple(e["quarters"])
        if key not in kept:
            squares = np.concatenate([areas.outlines.squares[i] for i in key[0]]) if key[0] else np.array([], int)
            looked = [dark[q] for q in key[1] if q in dark]
            kept[key] = bounds([d[squares] for d in looked]) if len(squares) and looked else (0.0, 0.5, 1.0)
        out.append(kept[key])
    return out


def rate(a: float, b: float) -> float | None:
    return round(a / b, 4) if b else None


def placed(path: Path) -> dict:
    """The saved verdicts for deaths with a known place."""

    with path.open(newline="", encoding="utf-8") as handle:
        return {(r["scope"], r["period"]): (int(r["deaths"]), int(r["deaths_dark"])) for r in csv.DictReader(handle)}


def table(events: list[dict], verdicts: dict, known: dict) -> list[dict]:
    rows = []
    for rule, judged in verdicts.items():
        for area, mine in (("World", lambda e: True), ("Sudan", lambda e: e["country"] == "Sudan"), ("World without Sudan", lambda e: e["country"] != "Sudan")):
            for period, years in PERIODS:
                here = [(e["deaths"], v) for e, v in zip(events, judged) if mine(e) and e["year"] in years]
                spans = [period] if (area, period) in known else [str(y) for y in sorted(years)]
                seen, seen_dark = (sum(known[(area, s)][i] for s in spans) for i in (0, 1))
                unplaced = sum(d for d, _ in here)
                low, middle, high = (sum(d * v[i] for d, v in here) for i in range(3))
                rows.append({"rule": rule, "area": area, "period": period, "deaths_placed": seen, "deaths_placed_dark": seen_dark,
                             "deaths_unplaced": unplaced, "unplaced_dark_low": round(low), "unplaced_dark_middle": round(middle),
                             "unplaced_dark_high": round(high), "share_low": rate(seen_dark + low, seen + unplaced),
                             "share_middle": rate(seen_dark + middle, seen + unplaced), "share_high": rate(seen_dark + high, seen + unplaced)})
    return rows


def by_country(events: list[dict], verdicts: dict) -> list[dict]:
    """Countries with 100 or more unplaced deaths from 2022 to 2025, where a clear share could have been dark."""

    rows = []
    for name in sorted({e["country"] for e in events}):
        here = [i for i, e in enumerate(events) if e["country"] == name and e["year"] >= 2022]
        total = sum(events[i]["deaths"] for i in here)
        row = {"country": name, "deaths_unplaced": total}
        for rule, judged in verdicts.items():
            for n, k in enumerate(("low", "middle", "high")):
                row[f"{rule.replace(', ', '_').replace(' ', '_')}_{k}"] = round(sum(events[i]["deaths"] * judged[i][n] for i in here))
        if total >= 100 and row["wide_high"] >= CLEAR * total:
            rows.append(row)
    return sorted(rows, key=lambda r: -r["wide_high"])


def tests(events: list[dict], areas: Areas, dark: dict, known: dict) -> dict:
    sure = [e for e in events if e["place"] <= 3 and 2021 <= e["year"] <= 2025]
    truth = [float(dark[e["quarters"][0]][square_of(e["lon"], e["lat"])]) for e in sure]
    control = {}
    for area, points in (("World", 0.01), ("Sudan", 0.05)):
        for y in range(2022, 2026):
            mine = [(e["deaths"], t) for e, t in zip(sure, truth) if e["year"] == y and (area == "World" or e["country"] == area)]
            here, saved = sum(d * t for d, t in mine) / sum(d for d, _ in mine), known[(area, str(y))][1] / known[(area, str(y))][0]
            control[f"{area} {y}"] = {"by_square": round(here, 4), "saved": round(saved, 4), "passed": abs(here - saved) <= points}

    def hidden(place: int, rule: str, using: Areas) -> dict:
        groups = defaultdict(lambda: np.zeros(5))
        for e, t, v in zip(sure, truth, judge(sure, using, dark, rule, place)):
            groups[(e["country"], e["year"])] += np.array([1, t, v[0], v[1], v[2]]) * e["deaths"]
        big = {k: g for k, g in groups.items() if g[0] >= 100}
        inside = [k for k, g in big.items() if g[2] <= g[1] + 1e-9 and g[1] <= g[4] + 1e-9]
        total = sum(groups.values())
        return {"country_years": len(big), "true_share_between": len(inside), "share": rate(len(inside), len(big)),
                "all_deaths": {"true": rate(total[1], total[0]), "low": rate(total[2], total[0]), "middle": rate(total[3], total[0]), "high": rate(total[4], total[0])}}

    out = {"1_radar_count_is_right": {"passed": all(c["passed"] for c in control.values()), "rows": control}}
    region = hidden(4, "wide", areas)
    out["2_hidden_places"] = {"passed": region["share"] >= 0.95, "pass_mark": 0.95, "region_only": region}
    old = Areas([e for e in events if e["year"] < 2021], areas.outlines)
    out["2_hidden_places"]["not_planned"] = {"regions drawn only from events before 2021": hidden(4, "wide", old), "country only": hidden(6, "wide", areas),
                                            "country only, own land": hidden(6, "wide, own land", areas)}
    good = total = 0
    for e in sure:
        if e["year"] >= 2022 and e["in"] >= 0:
            others = areas.fought[(e["sides"], e["year"])]  # its own event is one of these, so one more is needed
            total += e["deaths"]
            good += e["deaths"] * (others[e["in"]] > 1)
    out["3_narrow_rule_is_fair"] = {"passed": good / total >= 0.95, "pass_mark": 0.95, "deaths": total, "true_region_in_the_set": rate(good, total)}
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("events", type=Path)
    p.add_argument("--regions", type=Path, required=True)
    p.add_argument("--cache", type=Path, required=True)
    p.add_argument("--known", type=Path, default=ROOT / "gapwatch/ledger/conflict/recount.csv")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args(argv)
    if "local" not in a.events.absolute().parts or "local" not in a.cache.absolute().parts:
        raise SystemExit("the events and the radar counts must sit in a folder named local")
    events, outlines, known = read(a.events), Outlines(a.regions), placed(a.known)
    for e, i in zip(events, outlines.of([e["lon"] for e in events], [e["lat"] for e in events])):
        e["in"] = int(i)
    dark = {(y, q): np.load(a.cache / f"{y}Q{q}.npz")["all"] < DARK for y in YEARS for q in range(1, 5)}
    areas = Areas(events, outlines)
    vague = [e for e in events if e["place"] > 3 and e["year"] in YEARS]
    verdicts = {rule: judge(vague, areas, dark, rule) for rule in RULES}
    a.out.mkdir(parents=True, exist_ok=True)
    for name, rows in (("bounds.csv", table(vague, verdicts, known)), ("countries.csv", by_country(vague, verdicts))):
        with (a.out / name).open("w", newline="", encoding="utf-8") as handle:
            w = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    (a.out / "tests.json").write_text(json.dumps(tests(events, areas, dark, known), indent=1) + "\n", encoding="utf-8")
    print(a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
