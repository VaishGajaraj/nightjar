"""Test the war-in-the-dark claims with a second event list, one that does not come from UCDP.

    python gapwatch/scripts/second_list.py fetch  --cache local/second_list
    python gapwatch/scripts/second_list.py radar  --cache local/second_list --states sdn_admin1.geojson
    python gapwatch/scripts/second_list.py more   --cache local/second_list --outlines ne_10m_admin_1_states_provinces.geojson
    python gapwatch/scripts/second_list.py count  --cache local/second_list --states sdn_admin1.geojson \
        --ucdp GEDEvent_v26_1.csv --out gapwatch/ledger/conflict/second_list

The list is Insecurity Insight's: attacks on health care, schools, aid workers and camps, and
explosive weapons that hit them (HDX, CC BY-SA). It is a different publisher with its own team.
It is not a list of all war deaths, so it can test where the violence was, not how many died.
Since it hides exact places, each incident is spread over its state: an incident in a state that
was 80% dark that quarter counts as 0.8 dark. The low count takes only states that were wholly
dark. The high count takes every state with any dark land.

What would count as agreement, written on 26 December 2026 (the same day as the count) after
seeing the column names and row counts but before counting anything by state, year or radar:

1. Control. The same state method on UCDP's own events lands within 10 points of UCDP's count at
   the exact place: 63% of events dark in 2023, 91% in 2024 and 37% in 2025. If it does not, the
   method is too rough and the rest proves nothing.
2. Sudan 2024: at least 80% of the second list's incidents were dark.
3. Order: 2024 is darker than 2023 and darker than 2025.
4. Sudan 2023 and 2025: within 15 points of UCDP's share of events.
5. World without Sudan: at most 3% of incidents dark in each year 2022 to 2025.
6. Sudan holds at least half of the world's dark incidents, 2022 to 2024.
Deaths named in the second list are few and one-sided, so they are shown with no pass mark.

Added the same day, after seeing the count: test 5 failed in 2022, by half a point. The `more`
step splits the seven countries that added most to it by state too, to see if the rough
whole-country share was the reason. It was not planned, so it does not turn the failure into a pass.

Rows for Israel and Palestine are left out of the world count. Other countries use the share of
the whole country that was dark, from the two saved radar ledgers. That can be far too high where
people live in the part that was seen. Only country and year totals are written. The files, and
the counts by state, stay in the cache, out of git.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import pickle
import sys
import unicodedata
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

import requests
from shapely.geometry import Point, shape

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import recount  # noqa: E402  its archive reader and geometry share no code with gapwatch

HDX = "https://data.humdata.org/api/3/action/package_show"
# HDX dataset -> the start of the one file we read in it. All are worldwide and reach back to 2020.
FILES = {
    "sind-safeguarding-healthcare-monthly-news-briefs-dataset": "2016-2026 Attacks on Health Care Incident Data",
    "sind-education-in-danger-monthly-news-briefs-dataset": "2017-2026 Education in Danger Incident Data",
    "sind-aid-worker-kka-dataset": "1997-2026 Aid Worker KIKA Incident Data",
    "sind-protection-in-danger-monthly-news-briefs-dataset": "2020-2026 Protection in Danger Incident Data",
    "explosive-weapons-use-affecting-aid-access-education-and-healthcare-services": "2020-2026 Explosive Weapons Incident Data",
}
KILLED = ("Aid Workers Killed", "Health Workers Killed", "Educators Killed", "Students Killed", "Camp Resident Killed")
LEFT_OUT = {"ISR", "PSE"}
MINIMUM = 3
LEDGERS = ("gapwatch/ledger/world/ledger.csv", "gapwatch/ledger/ledger.csv")  # crisis countries are in the second
MORE = ("SSD", "LBY", "COL", "CAF", "YEM", "TCD", "RUS")
WATCHED = {"SDN", "TCD", "SSD", "ETH", "UKR", "MMR"}
SAME_PLACE = {"al khartum": "khartoum", "al jazirah": "aj jazirah", "al qadarif": "gedaref", "abyei administrative area": "abyei"}


def fetch(a) -> None:
    a.cache.mkdir(parents=True, exist_ok=True)
    for name, start in FILES.items():
        found = requests.get(HDX, params={"id": name}, timeout=60).json()["result"]
        url = next(r["download_url"] for r in found["resources"] if r["name"].startswith(start))
        (a.cache / f"{name}.xlsx").write_bytes(requests.get(url, timeout=300).content)
        print(name, found["license_title"], url)


def incidents(cache: Path) -> list[dict]:
    """Each incident once, by the publisher's own number. One incident can be in several files."""

    import openpyxl

    out = {}
    for name in FILES:
        rows = openpyxl.load_workbook(cache / f"{name}.xlsx", read_only=True).worksheets[0].iter_rows(values_only=True)
        head = [str(h).strip() for h in next(rows)]
        number = next(h for h in head if h.upper().startswith("SIND"))
        for values in rows:
            r = dict(zip(head, values))
            if not isinstance(r["Date"], datetime) or not r["Country ISO"]:
                continue
            e = out.setdefault(str(r[number]), {"iso3": r["Country ISO"], "state": r["Admin 1"] or "", "day": r["Date"].date().isoformat(), "killed": Counter()})
            for k in KILLED:
                if isinstance(r.get(k), (int, float)):
                    e["killed"][k] = max(e["killed"][k], int(r[k]))
    return list(out.values())


def clean(name: str) -> str:
    name = " ".join(name.lower().replace("-", " ").replace("kordufan", "kordofan").removesuffix(" state").split())
    return SAME_PLACE.get(name, name)


def outlines(path: Path) -> dict:
    return {clean(f["properties"]["adm1_name"]): shape(f["geometry"]) for f in json.loads(path.read_text(encoding="utf-8"))["features"]}


def radar(a) -> None:
    """The dark share of each state's land, each quarter: 0.25 degree squares whose centre is inside."""

    states = outlines(a.states)
    w, s = (math.floor(4 * min(g.bounds[i] for g in states.values())) for i in (0, 1))
    e, n = (math.ceil(4 * max(g.bounds[i] for g in states.values())) for i in (2, 3))
    scenes = recount.by_month(2021, 2025, bbox=(w / 4, s / 4, e / 4, n / 4))
    dark = {}
    for name, area in states.items():
        squares = [p for i in range(w, e) for j in range(s, n) if area.contains(Point(p := ((i + .5) / 4, (j + .5) / 4)))]
        seen = [Counter(recount.quarter(day) for day, _ in passes) for passes in recount.looks(scenes, squares)]
        for y in range(2021, 2026):
            for q in range(1, 5):
                dark[(name, (y, q))] = sum(c[(y, q)] < MINIMUM for c in seen) / len(squares) if squares else None
    (a.cache / "states.pkl").write_bytes(pickle.dumps(dark))
    print(len(scenes), "scenes,", len(states), "states")


def plain(name: str) -> str:
    """A state's name without accents or words like Governorate, so two lists can be matched."""

    name = "".join(c for c in unicodedata.normalize("NFKD", name.lower().replace("-", " ")) if c.isascii() and (c.isalnum() or c == " "))
    return " ".join(w for w in name.split() if w not in ("governorate", "state", "department", "oblast", "region", "republic", "of", "krai"))


def more(a) -> None:
    """The same dark share for the states of MORE that have incidents and can be matched by name."""

    wanted = {(i["iso3"], plain(i["state"])) for i in incidents(a.cache) if i["iso3"] in MORE and "2022" <= i["day"][:4] <= "2025"}
    areas = {}
    for f in json.loads(a.outlines.read_text(encoding="utf-8"))["features"]:
        p = f["properties"]
        for name in {p.get("name"), p.get("name_en"), p.get("gn_name"), *(p.get("name_alt") or "").split("|")} - {None, ""}:
            if (p["adm0_a3"].replace("SDS", "SSD"), plain(name)) in wanted:
                areas[(p["adm0_a3"].replace("SDS", "SSD"), plain(name))] = shape(f["geometry"])

    def one(item):
        key, area = item
        scenes = [s for y in range(2022, 2026) for s in recount.search("sentinel-1-grd", f"{y}-01-01", f"{y}-12-31", bbox=area.bounds)]
        w, s, e, n = (math.floor(4 * v) for v in area.bounds)
        squares = [p for i in range(w, e + 1) for j in range(s, n + 1) if area.contains(Point(p := ((i + .5) / 4, (j + .5) / 4)))]
        squares = squares or [area.representative_point().coords[0]]
        seen = [Counter(recount.quarter(day) for day, _ in passes) for passes in recount.looks(scenes, squares)]
        return {(*key, (y, q)): sum(c[(y, q)] < MINIMUM for c in seen) / len(squares) for y in range(2022, 2026) for q in range(1, 5)}

    dark = {}
    with ThreadPoolExecutor(8) as pool:
        for part in pool.map(one, areas.items()):
            dark.update(part)
    (a.cache / "more.pkl").write_bytes(pickle.dumps(dark))
    print(len(areas), "states matched of", len(wanted))


def spread(rows: list[tuple[float, float]]) -> dict:
    """(weight, dark share of its area) -> how much of the weight was dark: low, middle, high."""

    total = sum(w for w, _ in rows)
    if not total:
        return {"total": 0, "low": None, "middle": None, "high": None}
    return {"total": total, "low": round(sum(w for w, d in rows if d >= 0.995) / total, 4),
            "middle": round(sum(w * d for w, d in rows) / total, 4), "high": round(sum(w for w, d in rows if d > 0) / total, 4)}


def count(a) -> None:
    dark = pickle.loads((a.cache / "states.pkl").read_bytes())
    states = outlines(a.states)
    every = [i for i in incidents(a.cache) if "2021" <= i["day"][:4] <= "2025"]
    spans = [(str(y), f"{y}-01-01", f"{y}-12-31") for y in range(2021, 2026)]
    spans += [("15 April 2023 to 31 March 2025", recount.WAR, "2025-03-31")]
    rows, lost = [], Counter()

    def add(source, measure, period, items, left_out):
        rows.append({"list": source, "measure": measure, "area": "Sudan", "period": period, **spread(items), "no_state_known": left_out})

    sudan = [i for i in every if i["iso3"] == "SDN"]
    for i in sudan:
        if (clean(i["state"]), (2024, 1)) not in dark:
            lost[i["state"]] += 1
    print("state names not matched:", dict(lost))
    recorded = [e for e in recount.events(a.ucdp) if e["country"] == "Sudan"]
    for e in recorded:
        at = Point(e["at"])
        e["state"] = next((n for n, g in states.items() if g.contains(at)), "")
    for period, start, end in spans:
        mine = [i for i in sudan if start <= i["day"] <= end]
        known = [(i, dark.get((clean(i["state"]), recount.quarter(i["day"])))) for i in mine]
        add("Insecurity Insight", "incidents", period, [(1, d) for _, d in known if d is not None], sum(d is None for _, d in known))
        add("Insecurity Insight", "named groups killed", period, [(sum(i["killed"].values()), d) for i, d in known if d is not None],
            sum(sum(i["killed"].values()) for i, d in known if d is None))
        theirs = [(e, dark.get((e["state"], recount.quarter(e["day"])))) for e in recorded if start <= e["day"] <= end]
        add("UCDP, same method", "events", period, [(1, d) for _, d in theirs if d is not None], sum(d is None for _, d in theirs))
        add("UCDP, same method", "deaths", period, [(e["deaths"], d) for e, d in theirs if d is not None], sum(e["deaths"] for e, d in theirs if d is None))
    a.out.mkdir(parents=True, exist_ok=True)
    recount.write(a.out / "sudan.csv", rows)

    land = {}
    for saved in LEDGERS:
        with (ROOT / saved).open(newline="", encoding="utf-8") as handle:
            for r in csv.DictReader(handle):
                land[(r["iso3"], (int(r["year"]), int(r["quarter"])))] = float(r["share_below_minimum"])
    finer = pickle.loads((a.cache / "more.pkl").read_bytes())
    tally, missing = defaultdict(list), Counter()
    for i in every:
        if i["iso3"] in LEFT_OUT:
            continue
        q = recount.quarter(i["day"])
        d = dark.get((clean(i["state"]), q)) if i["iso3"] == "SDN" else None
        d = land.get((i["iso3"], q)) if d is None else d
        if d is None:
            missing[i["iso3"]] += 1
            continue
        by_state = finer.get((i["iso3"], plain(i["state"]), q), d)
        areas = {"World", i["iso3"] if i["iso3"] in WATCHED else "World", "World" if i["iso3"] == "SDN" else "World without Sudan"}
        periods = [i["day"][:4]] + ["2022 to 2024"] * ("2022" <= i["day"][:4] <= "2024")
        for area in areas:
            for period in periods:
                tally[("as planned", area, period)].append((1, d))
                tally[("seven more countries by state", area, period)].append((1, by_state))
    print("countries with no radar ledger:", dict(missing))
    rows = []
    for method, area, period in sorted(tally):
        s = spread(tally[(method, area, period)])
        if s["total"] < 5:  # too few to publish; they still count in the world rows
            continue
        rows.append({"method": method, "area": area, "period": period, "incidents": s["total"], "low": s["low"], "middle": s["middle"], "high": s["high"],
                     "dark_incidents": round(sum(w * d for w, d in tally[(method, area, period)]), 1)})
    recount.write(a.out / "world.csv", rows)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(required=True)
    for run, needs in ((fetch, ()), (radar, ("states",)), (more, ("outlines",)), (count, ("states", "ucdp", "out"))):
        s = sub.add_parser(run.__name__)
        s.set_defaults(run=run)
        for need in ("cache", *needs):
            s.add_argument(f"--{need}", type=Path, required=True)
    a = p.parse_args()
    a.run(a)


if __name__ == "__main__":
    main()
