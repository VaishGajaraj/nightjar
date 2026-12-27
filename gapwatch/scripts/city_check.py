"""Free radar passes over single places, quarter by quarter, in either archive.

    python scripts/city_check.py local/cities/ne_places.geojson --country VEN --top 8 --year 2022
    python scripts/city_check.py local/cities/ne_places.geojson --names "Caracas,Rosario" --archive asf
    python scripts/city_check.py local/cities/ne_places.geojson --names "Antelope Reef" --archive asf-all \\
        --year 2025,2026 --passes

A town is checked in the 0.25 degree square around its listed centre, the same square the
people ledger uses, and a pass counts if it covers the square's centre. Natural Earth's
populated places are public.

A place that is not a town (a reef, an island) comes from `data/named_places.csv`, which holds
positions rounded to a tenth of a degree. There a pass counts if it touches any part of the
0.1 degree square around that position. That can count a pass that just missed the place,
so a zero is a safe zero.

`--archive asf` counts the usual land mode only (IW). `--archive asf-all` counts every mode,
which matters at sea; `planetary` always counts every mode.

Prints the place's name, country code and pass counts only, never its position. A name found
in neither list stops the run, because a missing row would read as "no passes".
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common" / "src"))

from gapwatch import catalogue, ledger  # noqa: E402

NAMED = Path(__file__).resolve().parents[1] / "data" / "named_places.csv"


def pick(places: list[dict], names: list[str], country: str, top: int) -> list[dict]:
    wanted = {n.strip().lower() for n in names if n.strip()}
    if wanted:
        return [p for p in places if p["properties"]["name"].lower() in wanted]
    mine = [p for p in places if p["properties"]["adm0_a3"] == country]
    return sorted(mine, key=lambda p: -float(p["properties"].get("pop_max") or 0))[:top]


def load_named(path: Path) -> list[dict]:
    """The rounded places, in the same shape as Natural Earth's, marked `tenth`. Refuses a
    position finer than a tenth of a degree, so a precise one cannot be committed by mistake."""

    from shapely.geometry import Point, mapping
    with open(path, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(line for line in handle if not line.startswith("#")))
    found = []
    for row in rows:
        position = []
        for key in ("x_tenth", "y_tenth"):
            if len(row[key].partition(".")[2]) > 1:
                raise ValueError(f"{row['name']}: round its position to a tenth of a degree")
            position.append(float(row[key]))
        found.append({"properties": {"name": row["name"], "adm0_a3": row["held_by"], "tenth": True},
                      "geometry": mapping(Point(position))})
    return found


def choose(places: list[dict], named: list[dict], names: list[str], country: str, top: int) -> list[dict]:
    """Named places first, then towns. Stops if a name is in neither list."""

    wanted = [n for n in names if n.strip()]
    chosen = (pick(named, wanted, "", top) if wanted else []) + pick(places, names, country, top)
    missing = {n.strip().lower() for n in wanted} - {p["properties"]["name"].lower() for p in chosen}
    if missing:
        raise SystemExit(f"no such place in Natural Earth or {NAMED.name}: {', '.join(sorted(missing))}")
    return chosen


def square(lon: float, lat: float, cell: float = 0.25):
    from shapely.geometry import box
    x, y = math.floor(lon / cell), math.floor(lat / cell)
    return box(x * cell, y * cell, (x + 1) * cell, (y + 1) * cell)


def tenth_square(lon: float, lat: float):
    from shapely.geometry import box
    return box(lon - 0.05, lat - 0.05, lon + 0.05, lat + 0.05)


def passes_over(items: list[dict], cell, *, touching: bool = False) -> list[tuple[str, str, str]]:
    """The distinct passes over the square, as text, in date order: those whose footprint
    covers its centre (the rule the quarterly counts use), or with `touching`, any part."""

    from shapely.geometry import shape
    target = cell if touching else cell.centroid
    found = {item["pass"] for item in items if item["day"] and shape(item["geometry"]).intersects(target)}
    return sorted((str(day), str(platform), str(track)) for day, platform, track in found)


def years(text: str) -> list[int]:
    return [int(part) for part in text.split(",") if part.strip()]


def main(argv: list[str] | None = None, *, transport=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("places", type=Path)
    parser.add_argument("--named", type=Path, default=NAMED, help="rounded places that are not towns")
    parser.add_argument("--names", default="")
    parser.add_argument("--country", default="")
    parser.add_argument("--top", type=int, default=8)
    parser.add_argument("--year", type=years, default=[2022], help="one year, or several with commas")
    parser.add_argument("--archive", choices=["planetary", "asf", "asf-all"], default="planetary")
    parser.add_argument("--passes", action="store_true",
                        help="list each pass (date, satellite, orbit track) and a total instead of quarterly counts")
    args = parser.parse_args(argv)
    places = json.loads(args.places.read_text(encoding="utf-8"))["features"]
    chosen = choose(places, load_named(args.named), args.names.split(","), args.country, args.top)
    search = transport or (catalogue.default_transport if args.archive == "planetary" else catalogue.asf_transport)
    print("city,country,year,archive,day,platform,track" if args.passes
          else "city,country,population,year,archive,q1,q2,q3,q4")
    for place in chosen:
        props = place["properties"]
        lon, lat = place["geometry"]["coordinates"][:2]
        touching = bool(props.get("tenth"))
        cell = tenth_square(lon, lat) if touching else square(lon, lat)
        for year in args.year:
            items, _ = ledger.year_items(cell, year, archive=args.archive, transport=search)
            found = passes_over(items, cell, touching=touching)
            if args.passes:
                for row in found:
                    print(f"{props['name']},{props['adm0_a3']},{year},{args.archive},{','.join(row)}")
                print(f"{props['name']},{props['adm0_a3']},{year},{args.archive},total,{len(found)},")
                continue
            counts = [sum(ledger.quarter_of(day) == quarter for day, _, _ in found)
                      for quarter in ledger.QUARTER_MONTHS]
            print(f"{props['name']},{props['adm0_a3']},{int(float(props.get('pop_max') or 0))},{year},"
                  f"{args.archive},{','.join(str(c) for c in counts)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
