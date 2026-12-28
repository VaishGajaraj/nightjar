"""How often do the fire satellites flag villages nobody listed as burned?

``fire_check.py`` compares burned villages with points on the map 5 km away. Those points
are mostly open land, so they cannot say how often an ordinary village gets a flag. This
script asks that, with real villages. The rules are fixed in docs/preregistration_fire.md,
amendment 1.

  fire_villages.py pick   choose the comparison villages from a public village list. It
                          reads no fire data. Positions go to local/villages/ only
  fire_villages.py count  count the flags at both kinds of village from the fire pixels that
                          ``fire_check.py fires`` saved, and write totals to --write

The village list is the US State Department's "Darfur Damaged and Destroyed Villages"
(December 2010, public domain, on the Humanitarian Data Exchange), saved under local/. Any
list with the same LAT_DD, LONG_DD, STATUS and SEC_TOWN columns works. Whether a village
still had buildings lately comes from Google's Open Buildings v3 (hcommon.buildings).

It also splits the 5 km points by whether another burned village lies close by, which shows
why they are flagged more often than villages are (added after the count, not pre-registered).

Only totals are printed or written outside local/. Groups under five places are left out.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fire_check as fc  # noqa: E402

MIN_KM, MAX_KM, WIDER_KM = 2.0, 10.0, 14.0
BUILDINGS_M, MIN_CONFIDENCE = 200.0, 0.7
BLOCK_DEG, RESAMPLES, SEED = 0.1, 2000, 7
SAVED = fc.ROOT / "local" / "villages" / "comparison.json"
BURNED, OTHER = "burned", "other villages 2 to 10 km away"
YEAR = ", same weeks a year later"
ANY_BUILDING = "other villages 2 to 10 km away, with or without a mapped building"
WIDER = "other villages 2 to 14 km away"
# Under SAME_KM a listed village is taken to be the burned one. From there to MIN_KM its circle
# overlaps the burned village's, so a flag cannot be told apart from the neighbour's fire.
SAME_KM, CLOSE = 0.5, "other villages 0.5 to 2 km away, too close to tell apart"


def km(lon1: float, lat1: float, lon2: float, lat2: float) -> float:
    return math.hypot((lon1 - lon2) * 111.32 * math.cos(math.radians((lat1 + lat2) / 2)), (lat1 - lat2) * 110.57)


def candidates(rows: list[dict], sites: list[dict], max_km: float = WIDER_KM, min_km: float = MIN_KM) -> list[dict]:
    """Listed villages with no recorded damage, at least ``min_km`` from every burned village and
    at most ``max_km`` from the nearest one, whose dates they take."""
    out = []
    for i, row in enumerate(rows):
        if row["STATUS"].strip().upper() != "NO DAMAGE" or row.get("SEC_TOWN", "").strip():
            continue
        try:
            lat, lon = float(row["LAT_DD"]), float(row["LONG_DD"])
        except (TypeError, ValueError):
            continue
        near = min(sites, key=lambda s: km(lon, lat, s["lon"], s["lat"]))
        gap = km(lon, lat, near["lon"], near["lat"])
        if min_km <= gap <= max_km:
            out.append({"id": f"v{i}", "group": near["group"], "lon": lon, "lat": lat, "km": gap,
                        "start": near["start"].isoformat(), "end": near["end"].isoformat()})
    return out


def pick(village_csv: Path) -> None:
    if "local" not in village_csv.resolve().parts:
        raise SystemExit("the village list must be read from a local/ folder")
    from hcommon.buildings import area_near_from_v3

    sites = fc.load_sites()
    with village_csv.open(encoding="latin-1", newline="") as handle:
        got = candidates(list(csv.DictReader(handle)), sites)
    points = {v["id"]: (v["lon"], v["lat"]) for v in got} | {s["id"]: (s["lon"], s["lat"]) for s in sites}
    built = area_near_from_v3(points, radius_m=BUILDINGS_M, min_confidence=MIN_CONFIDENCE)
    for v in got:
        v["buildings"] = built[v["id"]]["buildings"]
    SAVED.parent.mkdir(parents=True, exist_ok=True)
    SAVED.write_text(json.dumps({"villages": got, "burned_buildings": {s["id"]: built[s["id"]]["buildings"] for s in sites}}))
    for group in dict.fromkeys(s["group"] for s in sites):
        mine = [v for v in got if v["group"] == group]
        near = [v for v in mine if v["km"] <= MAX_KM]
        ours = [built[s["id"]]["buildings"] for s in sites if s["group"] == group]
        print(f"{group}: listed within {MAX_KM:g} km {len(near)}, with a building {sum(v['buildings'] > 0 for v in near)}; "
              f"within {WIDER_KM:g} km {len(mine)}, with a building {sum(v['buildings'] > 0 for v in mine)}; "
              f"burned villages with a building {sum(b > 0 for b in ours)} of {len(ours)}")


def next_year(place: dict) -> dict:
    return {**place, "start": place["start"].replace(year=place["start"].year + 1),
            "end": place["end"].replace(year=place["end"].year + 1)}


def block(place: dict) -> tuple[int, int]:
    return math.floor(place["lon"] / BLOCK_DEG), math.floor(place["lat"] / BLOCK_DEG)


def gap_interval(burned: list[tuple], other: list[tuple], resamples: int = RESAMPLES, seed: int = SEED):
    """95% range of (burned rate minus other rate), drawing whole map blocks again and again,
    because neighbouring villages share fires. Items are (block, flagged)."""
    cells = defaultdict(lambda: [0, 0, 0, 0])
    for k, rows in ((0, burned), (2, other)):
        for b, hit in rows:
            cells[b][k] += 1
            cells[b][k + 1] += hit
    keys, rng, out = sorted(cells), random.Random(seed), []
    while len(out) < resamples:
        n1, f1, n2, f2 = (sum(c) for c in zip(*(cells[rng.choice(keys)] for _ in keys)))
        if n1 and n2:
            out.append(f1 / n1 - f2 / n2)
    out.sort()
    return out[int(0.025 * resamples)], out[int(0.975 * resamples) - 1]


def split_points(discs: list[dict], sites: list[dict]) -> tuple[list[dict], list[dict]]:
    """The 5 km points of fire_check.py, split by whether some other burned village lies
    within MIN_KM of the point. Those near one can pick up that village's fire."""
    near, far = [], []
    for d in discs:
        gap = min(km(d["lon"], d["lat"], s["lon"], s["lat"]) for s in sites if s["id"] != d["site"])
        (near if gap < MIN_KM else far).append(d)
    return near, far


def flags(places: list[dict], days: list[dict], radius_km: float, min_class: int = 7) -> list[bool]:
    got = fc.flagged_places([{**p, "n": i} for i, p in enumerate(places)], days, radius_km, min_class)
    return [got[i] for i in range(len(places))]


def with_dates(villages: list[dict]) -> list[dict]:
    return [{**v, "start": date.fromisoformat(v["start"]), "end": date.fromisoformat(v["end"])} for v in villages]


def count(village_csv: Path, write: Path | None) -> None:
    villages = with_dates(json.loads(SAVED.read_text())["villages"])
    sites = fc.load_sites()
    with village_csv.open(encoding="latin-1", newline="") as handle:
        close = with_dates(candidates(list(csv.DictReader(handle)), sites, MIN_KM, SAME_KM))
    days = [json.loads(line) for line in (fc.LOCAL / "fires.jsonl").read_text().splitlines()]
    if any(r["failed"] for r in days):
        raise SystemExit("some fire files failed; run 'fire_check.py fires' again")
    rows, checks, tests, points = [], [], [], []
    for group in dict.fromkeys(s["group"] for s in sites):
        area = group.replace("_", " ").title()
        burned = [s for s in sites if s["group"] == group]
        listed = [v for v in villages if v["group"] == group]
        main = [v for v in listed if v["km"] <= MAX_KM and v["buildings"] > 0]
        sets = [(BURNED, burned), (OTHER, main),
                (BURNED + YEAR, [next_year(s) for s in burned]), (OTHER + YEAR, [next_year(v) for v in main]),
                (ANY_BUILDING, [v for v in listed if v["km"] <= MAX_KM]),
                (WIDER, [v for v in listed if v["buildings"] > 0]),
                (CLOSE, [v for v in close if v["group"] == group and v["km"] < MIN_KM])]
        for kind, places in sets:
            if len(places) < 5:
                print(f"{area}, {kind}: fewer than five places, left out")
                continue
            one = flags(places, days, 1.0)
            row = {"area": area, "kind": kind, "places": len(places), "flagged": sum(one),
                   "flagged_nominal_or_high": sum(flags(places, days, 1.0, 8))}
            # The saved fire pixels reach 2 km past the 10 km ring but not past the 14 km one.
            row["flagged_within_2km"] = "" if kind == WIDER else sum(flags(places, days, 2.0))
            (checks if kind in (ANY_BUILDING, WIDER, CLOSE) else rows).append(row)
        if len(main) >= 5:
            a, b = flags(burned, days, 1.0), flags(main, days, 1.0)
            low, high = gap_interval(list(zip(map(block, burned), a)), list(zip(map(block, main), b)))
            tests.append({"area": area, "burned_rate": round(sum(a) / len(a), 4), "other_rate": round(sum(b) / len(b), 4),
                          "difference": round(sum(a) / len(a) - sum(b) / len(b), 4),
                          "low": round(low, 4), "high": round(high, 4),
                          "fisher_p": float(f"{fc.fisher_one_sided(sum(a), len(a) - sum(a), sum(b), len(b) - sum(b)):.2g}")})
        near, far = split_points([d for d in fc.discs(sites) if d["group"] == group and d["kind"].startswith("shift")], sites)
        for where, places in (("less than 2 km from another burned village", near), ("2 km or more", far)):
            if len(places) >= 5:
                points.append({"area": area, "distance": where, "places": len(places), "flagged": sum(flags(places, days, 1.0))})
    for name, table in (("villages.csv", rows), ("villages_checks.csv", checks), ("villages_test.csv", tests),
                        ("map_points.csv", points)):
        print(name)
        for row in table:
            print("  " + ", ".join(f"{k} {v}" for k, v in row.items()))
        if write and table:
            write.mkdir(parents=True, exist_ok=True)
            with (write / name).open("w", newline="", encoding="utf-8") as handle:
                out = csv.DictWriter(handle, fieldnames=list(table[0]), lineterminator="\n")
                out.writeheader()
                out.writerows(table)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["pick", "count"])
    ap.add_argument("--villages", type=Path, default=fc.ROOT / "local" / "villages" / "list.csv")
    ap.add_argument("--write", type=Path, help="folder for the totals, e.g. sudan_radar/results/fire")
    args = ap.parse_args(argv)
    if args.step == "pick":
        pick(args.villages)
    else:
        count(args.villages, args.write)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
