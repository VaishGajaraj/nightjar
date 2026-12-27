"""Open records of fishing: tracked effort, boats going quiet, and reported tuna catch.

Three public files, each read as plain rows inside a box anywhere on Earth:

- `effort`: hours of apparent fishing by month, flag and gear in 0.1 degree squares, worked
  out by Global Fishing Watch from ships' tracking signals (AIS). 2012 to 2024. CC BY-NC.
- `switch_offs`: the 55,368 times in 2017 to 2019 when Welch and others (2022) judged that a
  fishing boat had probably turned its tracker off, more than 50 nautical miles from land.
- `tuna_catch`: tonnes of tuna by month and map square, as reported to the five tuna
  commissions and joined by FIRMS, a partnership run by the UN's food agency. 1950 to 2024.

Longitudes run from 0 to 360, so a box can cross the date line: (130, -20, 210, 20) is the
Pacific tuna belt. Standard library only.
"""

from __future__ import annotations

import csv
import io
import zipfile
from datetime import datetime
from operator import itemgetter
from pathlib import Path

from .http import fetch_cached

ZENODO = "https://zenodo.org/api/records/{record}/files/{name}/content"
EFFORT_RECORD = 14982712
SWITCH_OFF_RECORD = 6984506
CATCH_RECORD = 21115261
SWITCH_OFF_ZIP = "GlobalFishingWatch/AIS-disabling-high-seas-v1.0.0.zip"
CATCH_ZIP = "global_catch_firms_level0_public.zip"

TUNA_GEARS = {"drifting_longlines": "longline", "tuna_purse_seines": "purse seine",
              "purse_seines": "purse seine", "pole_and_line": "pole and line"}
TUNA_SPECIES = {"SKJ": "skipjack", "YFT": "yellowfin", "BET": "bigeye", "ALB": "albacore"}
# Size codes of the UN food agency's map-square system (CWP) that the catch file uses.
SQUARE_DEGREES = {"5": 1.0, "6": 5.0}


def in_box(lon: float, lat: float, box) -> bool:
    """Is a point in (west, south, east, north), with west and east in 0 to 360? A box that crosses
    Greenwich is written with east above 360: (330, -10, 370, 25)."""

    west, south, east, north = box
    lon %= 360.0
    return south <= lat < north and (west <= lon < east or west <= lon + 360.0 < east)


def effort_zip(year: int, cache: Path, **kwargs) -> Path:
    name = f"fleet-monthly-csvs-10-v3-{year}.zip"
    return fetch_cached(ZENODO.format(record=EFFORT_RECORD, name=name), cache / name, **kwargs)


def _columns(path: Path, wanted: list[str]):
    """The wanted columns of every table in a zip, as text. Reads by position, because these files
    run to millions of rows."""

    with zipfile.ZipFile(path) as folder:
        for name in sorted(n for n in folder.namelist() if n.endswith(".csv")):
            with folder.open(name) as handle:
                rows = csv.reader(io.TextIOWrapper(handle, encoding="utf-8", newline=""))
                header = next(rows)
                pick = itemgetter(*(header.index(column) for column in wanted))
                yield from map(pick, rows)


def effort(path: Path, box, gears=TUNA_GEARS):
    """Rows of one yearly effort file inside `box`: month, flag, gear, the square's middle, hours of
    fishing, and hours with the tracker on (`tracked`)."""

    columns = ["geartype", "cell_ll_lon", "cell_ll_lat", "month", "flag", "fishing_hours", "hours"]
    for kind, west, south, month, flag, fishing, tracked in _columns(path, columns):
        gear = gears.get(kind)
        if gear is None:
            continue
        lon, lat = float(west) + 0.05, float(south) + 0.05
        if in_box(lon, lat, box):
            yield {"month": int(month), "flag": flag or "UNKNOWN", "gear": gear, "lon": lon % 360.0, "lat": lat,
                   "fishing": float(fishing or 0), "tracked": float(tracked or 0)}


def _inside(outer: Path, suffix: str) -> bytes:
    with zipfile.ZipFile(outer) as folder:
        names = [n for n in folder.namelist() if n.endswith(suffix)]
        if len(names) != 1:
            raise ValueError(f"{outer.name}: expected one file ending in {suffix}, found {len(names)}")
        return folder.read(names[0])


def switch_off_zip(cache: Path, **kwargs) -> Path:
    return fetch_cached(ZENODO.format(record=SWITCH_OFF_RECORD, name=SWITCH_OFF_ZIP), cache / Path(SWITCH_OFF_ZIP).name, **kwargs)


def switch_offs(path: Path, box):
    """Likely switch-offs that began inside `box`. The boat's number is kept so a caller can count
    boats; never write it to a table."""

    inner = zipfile.ZipFile(io.BytesIO(_inside(path, "data/disabling_events.zip")))
    with inner.open("disabling_events.csv") as handle:
        for row in csv.DictReader(io.TextIOWrapper(handle, encoding="utf-8", newline="")):
            lon, lat = float(row["gap_start_lon"]), float(row["gap_start_lat"])
            if in_box(lon, lat, box):
                yield {"boat": row["mmsi"], "flag": row["flag"] or "UNKNOWN", "gear": row["vessel_class"],
                       "start": datetime.fromisoformat(row["gap_start_timestamp"]).timestamp(),
                       "end": datetime.fromisoformat(row["gap_end_timestamp"]).timestamp(),
                       "from": (lon % 360.0, lat),
                       "to": (float(row["gap_end_lon"]) % 360.0, float(row["gap_end_lat"])),
                       "hours": float(row["gap_hours"])}


def square(code: str) -> tuple[float, float, float, float]:
    """The box of a CWP map-square code: size, quarter of the globe, then the corner nearest to
    0 north 0 east. 6105160 is the 5 degree square from 5 to 10 north, 160 to 165 east."""

    code = str(code).split(".")[0]
    size = SQUARE_DEGREES[code[0]]
    lat, lon = float(code[2:4]), float(code[4:7])
    south = lat if code[1] in "14" else -lat - size
    west = lon if code[1] in "12" else -lon - size
    return west % 360.0, south, west % 360.0 + size, south + size


def catch_zip(cache: Path, **kwargs) -> Path:
    return fetch_cached(ZENODO.format(record=CATCH_RECORD, name=CATCH_ZIP), cache / CATCH_ZIP, **kwargs)


def tuna_catch(path: Path, years, species=TUNA_SPECIES):
    """Tonnes of tuna by year, gear code and map square. Rows counted in fish, not weight, are left out."""

    columns = ["time_start", "species", "measurement_unit", "geographic_identifier", "source_authority", "gear_type", "measurement_value"]
    years = {str(y) for y in years}
    for start, fish, unit, place, commission, gear, amount in _columns(path, columns):
        if start[:4] in years and fish in species and unit == "t" and place[0] in SQUARE_DEGREES:
            yield {"year": int(start[:4]), "commission": commission, "gear": gear, "species": fish,
                   "square": place.split(".")[0], "tonnes": float(amount)}
