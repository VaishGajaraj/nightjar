"""Did Mali's rain gauges fall silent, or only drop out of one archive?

    python scripts/gauges_other_archives.py      # about 650 MB; writes results/gauges_other_archives.csv

Part 1 counted gauge days in NOAA's GHCN-Daily. This counts the same area, June to
September of 1998 to 2025, in other archives, with the rest of Mali beside it:

- GSOD, NOAA's Global Summary of the Day: days with a rain amount, and days on which the
  station sent any weather report at all.
- The station lists of CHIRPS v3, from the Climate Hazards Center at UC Santa Barbara. The
  center gathers gauges from many places, some of them national or regional collections.
  "used" is every gauge that went into the map. The rest is the center's public table,
  split by the archive each reading came from.

Written on 26 December 2026, before any count for Mali was made in either.

- Same answer as part 1: the mean number of station-months a season that CHIRPS v3 used in
  central and northern Mali after 2012 is at most half of the mean before 2012.
- A hole in one archive, not in the world: it is still at least three quarters.
- Anything between is a partial answer.

Known before the count (the figures were filled in after it): 2,640 of the 2,854 Mali rain days that part 1 counted, and all of them
since 2004, carry GHCN's source flag "S", which means GSOD. So GSOD is where part 1's numbers
come from, not a second opinion. It is read here only to see whether the stations stopped
sending everything or only rain. The CHIRPS lists draw on GSOD too, among others.

Counts only. No station is named and no position is written.
"""

from __future__ import annotations

import argparse
import csv
import io
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from climex import cli, gauges, study
from hcommon import ledger_io, regions, s3
from hcommon.http import fetch

CHC = "https://data.chc.ucsb.edu/products/CHIRPS/v3.0/diagnostics"
USED = CHC + "/list_of_stations_used/monthly/global.stationsUsed.v3.{year}.{month:02d}.csv"
PUBLIC = CHC + "/monthly_station_data/{year}.{month:02d}.csv"
GSOD = "noaa-gsod-pds"
MONTHS = study.SAHEL_SEASON
CENTRE_NORTH, REST = "Central and northern Mali", "The rest of Mali"
FIELDS = ["area", "season_year", "archive", "unit", "stations", "reports"]


def rain_reported(row: dict) -> bool:
    """A GSOD day with a rain amount the station sent. 99.99 means none. Flag I means the
    station sent no rain report and NOAA filled in a zero."""

    return row["PRCP"].strip() not in ("", "99.99") and row["PRCP_ATTRIBUTES"].strip() not in ("", "I")


def in_area(lon: float, lat: float, shapes: dict) -> str | None:
    from shapely import contains_xy

    return next((name for name, shape in shapes.items() if contains_xy(shape, lon, lat)), None)


def gsod_counts(text: str, months=MONTHS) -> tuple[tuple[float, float] | None, int, int]:
    """(lon, lat), days with a rain amount, days with any report, in the season's months."""

    place, rain, any_report = None, 0, 0
    for row in csv.DictReader(io.StringIO(text)):
        if row["LATITUDE"].strip() and row["LONGITUDE"].strip():
            place = (float(row["LONGITUDE"]), float(row["LATITUDE"]))
        if int(row["DATE"][5:7]) in months:
            any_report += 1
            rain += rain_reported(row)
    return place, rain, any_report


def listed_places(text: str, shapes: dict) -> list[tuple[str, str, tuple[float, float]]]:
    """(area, source or "", place) of every line of a CHC station table inside the areas.
    Tables of gauge readings hold a "value"; missing readings are negative or blank."""

    found = []
    for row in csv.DictReader(io.StringIO(text)):
        try:
            lon, lat = float(row["longitude"]), float(row["latitude"])
            if "value" in row and float(row["value"]) < 0:
                continue
        except (TypeError, ValueError):
            continue
        if -13 < lon < 5 and 10 < lat < 25.5:
            area = in_area(lon, lat, shapes)
            if area:
                found.append((area, row.get("source", ""), (round(lon, 1), round(lat, 1))))
    return found


def add(rows: list, area: str, year: int, archive: str, unit: str, by_station: dict) -> None:
    rows.append({"area": area, "season_year": year, "archive": archive, "unit": unit,
                 "stations": sum(v > 0 for v in by_station.values()), "reports": sum(by_station.values())})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=cli.RESULTS)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    admin1 = regions.load_admin1(cli.LOCAL / "cache" / "ne_10m_admin_1.geojson")
    ours = [regions.normalise(name) for _, name in study.AREAS["mali_north_centre"].members]
    others = [name for country, name in admin1 if country == "MLI" and name not in ours]
    shapes = {CENTRE_NORTH: regions.union_of(admin1, [("MLI", n) for n in ours]),
              REST: regions.union_of(admin1, [("MLI", n) for n in others])}
    years = range(study.FIRST_YEAR, study.LAST_YEAR + 1)
    rows: list[dict] = []

    # GHCN-Daily, as in part 1.
    stations, spans = gauges.load_metadata(cli.LOCAL / "ghcn")
    inside = gauges.stations_in_areas(stations, spans, shapes, study.FIRST_YEAR)
    for area, ids in inside.items():
        counts = {s: gauges.station_counts(s, cli.LOCAL / "ghcn", years[0], years[-1]) for s in ids}
        for year in years:
            add(rows, area, year, "GHCN-Daily", "days with rain data",
                {s: sum(c.get((year, m), 0) for m in MONTHS) for s, c in counts.items()})

    def gsod_year(year: int):
        keys = [o["key"] for o in s3.list_objects(GSOD, f"{year}/612")[0]]  # Mali's block of WMO numbers
        got = {}
        for key in keys:
            place, rain, reports = gsod_counts(fetch(s3.object_url(GSOD, key), timeout=120).decode("utf-8", "replace"))
            area = in_area(*place, shapes) if place else None
            if area:
                got[(area, key)] = (rain, reports)
        return year, got

    def chc_month(when: tuple[int, int]):
        year, month = when
        texts = [fetch(url.format(year=year, month=month), timeout=300, retries=8).decode("utf-8", "replace")
                 for url in (USED, PUBLIC)]
        return year, [listed_places(t, shapes) for t in texts]

    with ThreadPoolExecutor(8) as pool:
        for year, got in pool.map(gsod_year, years):
            for area in shapes:
                mine = {k: v for (where, k), v in got.items() if where == area}
                add(rows, area, year, "GSOD, rain", "days with rain data", {k: v[0] for k, v in mine.items()})
                add(rows, area, year, "GSOD, any report", "days with any report", {k: v[1] for k, v in mine.items()})
            print("GSOD", year, flush=True)

    used = defaultdict(lambda: defaultdict(set))
    with ThreadPoolExecutor(a.workers) as pool:
        for year, (in_map, public) in pool.map(chc_month, [(y, m) for y in years for m in MONTHS]):
            tag = object()  # one per month, so that a station counts once in each month
            for area, _, place in in_map:
                used[(area, year, "CHIRPS v3, used")][place].add(tag)
            for area, source, place in public:
                used[(area, year, "CHIRPS v3, public")][place].add(tag)
                used[(area, year, f"CHIRPS v3, public: {source}")][place].add(tag)
            print("CHIRPS", year, len(in_map), flush=True)
    for area, archive in {(a_, k) for a_, _, k in used}:
        for year in years:
            add(rows, area, year, archive, "months with a station",
                {p: len(tags) for p, tags in used.get((area, year, archive), {}).items()})
    ledger_io.write_table(rows, a.out / "gauges_other_archives.csv", FIELDS,
                          sort_key=lambda r: (r["area"], r["archive"], r["season_year"]))
    for area in shapes:
        for archive in sorted({r["archive"] for r in rows}):
            mine = [r for r in rows if r["area"] == area and r["archive"] == archive]
            if mine:
                mean = lambda keep: sum(r["reports"] for r in mine if keep(r["season_year"])) / max(1, sum(keep(r["season_year"]) for r in mine))  # noqa: E731
                print(f"{area}: {archive}: {mean(lambda y: y < 2012):.1f} before, {mean(lambda y: y > 2012):.1f} after")


if __name__ == "__main__":
    main()
