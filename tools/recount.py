"""Count the Sudan and war-death claims again, from the live archive, sharing no code with `gapwatch`.

    python tools/recount.py cities --places ne_10m_populated_places.geojson
    python tools/recount.py land   --countries ne_110m_admin_0_countries.geojson --states ne_10m_admin_1_states_provinces.geojson
    python tools/recount.py deaths --events GEDEvent_v26_1.csv --cache local/recount
    python tools/recount.py wait   --events GEDEvent_v26_1.csv --cache local/recount

A check is worth more when it can't repeat the first count's mistakes. So this file has its own
archive reader and its own geometry. It is still the same archive (Microsoft Planetary Computer),
so it can catch a mistake of ours but not a gap in Microsoft's copy.

cities   images and passes over each city's listed centre, per year; the first image of the war
land     share of the land (0.25 degree squares whose centre is inside) with no image in a period
deaths   UCDP events and deaths with a usable place, by looks in the event's own quarter
wait     days from each single-day event to the first image of its place, capped at 121

Outlines and towns are Natural Earth's; events are UCDP GED 26.1. Those files, and the cache, stay
out of git. Only city names, countries, years and counts are written.
"""

from __future__ import annotations

import argparse
import calendar
import csv
import json
import math
import pickle
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from statistics import median

import requests
from shapely.geometry import Point, mapping, shape
from shapely.ops import unary_union
from shapely.strtree import STRtree

SEARCH = "https://planetarycomputer.microsoft.com/api/stac/v1/search"
ROOT = Path(__file__).resolve().parents[1]
WAR = "2023-04-15"
CITIES = {"Khartoum": "SDN", "Medani": "SDN", "Al-Ubayyid": "SDN", "El Fasher": "SDN", "Nyala": "SDN", "Geneina": "SDN",
          "Port Sudan": "SDN", "Sabha": "LBY", "Puerto Carreño": "COL", "Kyiv": "UKR"}
COMMON = {"Medani": "Wad Madani", "Al-Ubayyid": "El Obeid", "Geneina": "El Geneina"}
CAP = 121


def search(collection: str, start: str, end: str, *, bbox=None, point=None, clouds=None) -> list[tuple]:
    """Every scene, following the archive's own next links: (id, day, satellite, outline)."""

    body = {"collections": [collection], "datetime": f"{start}T00:00:00Z/{end}T23:59:59.999Z", "limit": 1000,
            "fields": {"include": ["id", "geometry", "properties.datetime", "properties.platform"], "exclude": ["assets", "links"]}}
    if bbox:
        body["bbox"] = list(bbox)
    if point:
        body["intersects"] = mapping(Point(point))
    if clouds is not None:
        body["query"] = {"eo:cloud_cover": {"lte": clouds}}
    found, url = {}, SEARCH
    while True:
        for attempt in range(8):
            try:
                answer = requests.post(url, json=body, timeout=120)
                if answer.status_code == 200:
                    page = answer.json()
                    break
            except (requests.RequestException, ValueError):
                pass
            time.sleep(2 + 3 * attempt)
        else:
            raise SystemExit("the archive did not answer; nothing was written")
        for f in page["features"]:
            p = f["properties"]
            found[f["id"]] = (f["id"], p["datetime"][:10], p["platform"].upper()[-2:], f["geometry"])
        after = [x for x in page.get("links", []) if x["rel"] == "next"]
        if not after or not page["features"]:
            return list(found.values())
        url = after[0]["href"]
        if after[0].get("body"):
            body = {**body, **after[0]["body"]} if after[0].get("merge") else after[0]["body"]


def by_month(first: int, last: int, **where) -> list[tuple]:
    spans = [(f"{y}-{m:02d}-01", f"{y}-{m:02d}-{calendar.monthrange(y, m)[1]}") for y in range(first, last + 1) for m in range(1, 13)]
    with ThreadPoolExecutor(6) as pool:
        found = pool.map(lambda s: search("sentinel-1-grd", *s, **where), spans)
        return list({scene[0]: scene for part in found for scene in part}.values())


def looks(scenes: list[tuple], places: list[tuple]) -> list[set]:
    """For each place, the passes that cover it: one per satellite per day."""

    tree = STRtree([shape(s[3]) for s in scenes])
    return [{scenes[i][1:3] for i in tree.query(Point(p), predicate="intersects")} for p in places]


def quarter(day: str) -> tuple[int, int]:
    return int(day[:4]), (int(day[5:7]) + 2) // 3


def write(path: str, rows: list[dict]) -> None:
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as handle:
        w = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(path, len(rows), "rows")


def outline(path: Path, keep) -> object:
    return unary_union([shape(f["geometry"]) for f in json.loads(path.read_text(encoding="utf-8"))["features"] if keep(f["properties"])])


def cities(a) -> None:
    towns = {(p.get("NAME") or p.get("name")): (p.get("ADM0_A3") or p.get("adm0_a3"), f["geometry"]["coordinates"][:2])
             for f in json.loads(a.places.read_text(encoding="utf-8"))["features"] for p in [f["properties"]]
             if CITIES.get(p.get("NAME") or p.get("name")) == (p.get("ADM0_A3") or p.get("adm0_a3"))}
    last = date.today().isoformat()
    rows = []
    for name, iso3 in CITIES.items():
        scenes = search("sentinel-1-grd", "2014-01-01", last, point=towns[name][1])
        since = min((s[1] for s in scenes if s[1] >= WAR), default="")
        for year in range(2015, int(last[:4]) + 1):
            mine = [s for s in scenes if s[1][:4] == str(year)]
            made = Counter(s[2] for s in mine)
            rows.append({"city": COMMON.get(name, name), "iso3": iso3, "year": year, "images": len(mine), "passes": len({s[1:3] for s in mine}),
                         **{f"images_{k.lower()}": made[k] for k in ("1A", "1B", "1C", "1D")}, "first_image_since_war_began": since})
    write("sudan_radar/results/recount/city_images.csv", rows)


def land(a) -> None:
    sudan = outline(a.countries, lambda p: p["ADM0_A3"] == "SDN")
    areas = {"Sudan": sudan, "Darfur": outline(a.states, lambda p: p["adm0_a3"] == "SDN" and p["region"] == "Darfur")}
    whole = unary_union(list(areas.values()))
    scenes = by_month(2021, 2025, bbox=whole.bounds) + by_month(2016, 2016, bbox=whole.bounds)
    rows = []
    for name, area in areas.items():
        w, s, e, n = (math.floor(x * 4) for x in area.bounds)
        squares = [((i + .5) / 4, (j + .5) / 4) for i in range(w, e + 1) for j in range(s, n + 1)]
        squares = [c for c in squares if area.contains(Point(c))]
        seen = looks(scenes, squares)
        spans = [("2016 Q1", lambda d: quarter(d) == (2016, 1)), ("2016 Q2", lambda d: quarter(d) == (2016, 2))]
        spans += [(str(y), lambda d, y=y: d[:4] == str(y)) for y in range(2021, 2026)]
        spans += [("2023 and 2024", lambda d: d[:4] in ("2023", "2024"))]
        for label, inside in spans:
            none = sum(not any(inside(day) for day, _ in passes) for passes in seen)
            rows.append({"area": name, "period": label, "squares": len(squares), "squares_with_no_image": none,
                         "share_with_no_image": round(none / len(squares), 3)})
    write("sudan_radar/results/recount/land_without_image.csv", rows)


def events(path: Path) -> list[dict]:
    """UCDP events of 2021 to 2025 placed better than a region (where_prec 1 to 3)."""

    with path.open(newline="", encoding="utf-8") as handle:
        return [{"country": r["country"], "at": (float(r["longitude"]), float(r["latitude"])), "day": r["date_start"][:10],
                 "single": r["date_start"][:10] == r["date_end"][:10], "exact": int(r["where_prec"]), "deaths": int(r["best"])}
                for r in csv.DictReader(handle) if 2021 <= int(r["date_start"][:4]) <= 2025 and int(r["where_prec"]) <= 3]


def deaths(a) -> None:
    every = events(a.events)
    tiles = defaultdict(list)
    for e in every:
        tiles[(math.floor(e["at"][0]), math.floor(e["at"][1]))].append(e)

    def count(item):
        tile, mine = item
        kept = a.cache / "tiles" / f"{tile[0]}_{tile[1]}.pkl"
        spots = sorted({(e["at"], quarter(e["day"])) for e in mine})
        if kept.exists():
            return pickle.loads(kept.read_bytes())
        xs, ys = [s[0][0] for s in spots], [s[0][1] for s in spots]
        box = (min(xs) - 1e-4, min(ys) - 1e-4, max(xs) + 1e-4, max(ys) + 1e-4)
        scenes = [s for y in sorted({q[0] for _, q in spots}) for s in search("sentinel-1-grd", f"{y}-01-01", f"{y}-12-31", bbox=box)]
        places = sorted({s[0] for s in spots})
        seen = dict(zip(places, looks(scenes, places))) if scenes else {}
        out = {s: sum(quarter(day) == s[1] for day, _ in seen.get(s[0], ())) for s in spots}
        kept.parent.mkdir(parents=True, exist_ok=True)
        kept.write_bytes(pickle.dumps(out))
        return out

    n = {}
    with ThreadPoolExecutor(12) as pool:
        for part in pool.map(count, tiles.items()):
            n.update(part)
    spans = [(str(y), f"{y}-01-01", f"{y}-12-31") for y in range(2021, 2026)]
    spans += [("2022 to 2024", "2022-01-01", "2024-12-31")]
    rows = []
    for scope, keep in (("World", lambda e: True), ("World without Sudan", lambda e: e["country"] != "Sudan"),
                        ("Sudan", lambda e: e["country"] == "Sudan"),
                        ("Sudan, exact place only", lambda e: e["country"] == "Sudan" and e["exact"] == 1)):
        # The war's first two years, to the last quarter before the radar came back over Sudan.
        war = [("15 April 2023 to 31 March 2025", WAR, "2025-03-31")] if scope == "Sudan" else []
        for period, start, end in spans + war:
            mine = [(e["deaths"], n[(e["at"], quarter(e["day"]))]) for e in every if keep(e) and start <= e["day"] <= end]
            total = sum(d for d, _ in mine)
            dark, none = sum(d for d, k in mine if k < 3), sum(d for d, k in mine if k == 0)
            events_dark = sum(k < 3 for _, k in mine)
            rows.append({"scope": scope, "period": period, "events": len(mine), "events_dark": events_dark,
                         "share_events_dark": round(events_dark / len(mine), 4), "deaths": total, "deaths_dark": dark,
                         "deaths_no_pass": none, "share_deaths_dark": round(dark / total, 4), "share_deaths_no_pass": round(none / total, 4)})
    write("gapwatch/ledger/conflict/recount.csv", rows)


def wait(a) -> None:
    rows = []
    every = [e for e in events(a.events) if e["single"] and e["exact"] <= 2 and e["day"] >= "2022"]
    for country in ("Sudan", "Ukraine"):
        mine = [e for e in every if e["country"] == country]
        places = sorted({e["at"] for e in mine})
        xs, ys = [p[0] for p in places], [p[1] for p in places]
        kept = a.cache / f"{country}_radar.pkl"
        if not kept.exists():
            kept.parent.mkdir(parents=True, exist_ok=True)
            kept.write_bytes(pickle.dumps(by_month(2022, 2026, bbox=(min(xs) - 1e-4, min(ys) - 1e-4, max(xs) + 1e-4, max(ys) + 1e-4))))
        sensors = {"radar": dict(zip(places, looks(pickle.loads(kept.read_bytes()), places)))}
        if country == "Sudan":  # the photo claim is only about Sudan
            with ThreadPoolExecutor(5) as pool:
                photos = pool.map(lambda p: {s[1:3] for s in search("sentinel-2-l2a", "2022-01-01", "2026-05-01", point=p, clouds=30)}, places)
                sensors["photo, 30% cloud or less"] = dict(zip(places, photos))
        for sensor, seen in sensors.items():
            days = {p: sorted({date.fromisoformat(d) for d, _ in s}) for p, s in seen.items()}
            waits = []
            for e in mine:
                gone = [(d - date.fromisoformat(e["day"])).days for d in days[e["at"]]]
                waits.append((e["day"][:4], min((g for g in gone if 0 <= g < CAP), default=CAP)))
            for label, some in [("2022 to 2025", waits)] + [(str(y), [w for w in waits if w[0] == str(y)]) for y in range(2022, 2026)]:
                v = [w for _, w in some]
                rows.append({"country": country, "sensor": sensor, "period": label, "events": len(v), "median_days": median(v),
                             "share_none_in_120_days": round(sum(w == CAP for w in v) / len(v), 3)})
    write("gapwatch/ledger/latency/recount.csv", rows)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(required=True)
    for run, needs in ((cities, ("places",)), (land, ("countries", "states")), (deaths, ("events", "cache")), (wait, ("events", "cache"))):
        s = sub.add_parser(run.__name__)
        s.set_defaults(run=run)
        for need in needs:
            s.add_argument(f"--{need}", type=Path, required=True)
    a = p.parse_args()
    a.run(a)


if __name__ == "__main__":
    main()
