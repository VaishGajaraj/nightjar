"""The coverage ledger: for each country and each quarter, how well free radar saw it.

The monitor (`gapwatch run`) only raises flags about the latest window. A gap that
has already closed, like southern Libya's in 2022 to 2024, only shows up if someone
reads an old baseline column. The ledger walks back through every quarter instead,
so past gaps are listed, dated and attributable to satellites.

Radar only: it is the all-weather record, and its catalogue is small enough to read
a year at a time. Each country is searched once per year and the footprints are
split into quarters locally. Rows hold country codes, counts, shares and satellite
names; never shapes or coordinates.
"""

from __future__ import annotations

import csv
import json
from datetime import date
from pathlib import Path

from . import assess, boundaries, catalogue, coverage, report

# Shared with the other studies; see common/src/hcommon/periods.py.
from hcommon.periods import QUARTER_MONTHS, quarter_bounds, quarter_of  # noqa: E402,F401
from hcommon.grid import grouped_search_boxes  # noqa: E402

# More parts than any country has at 110m (Canada, 30): only fine outlines of archipelagos
# switch to grouped search boxes, so the committed 110m ledgers are searched as before.
MANY_PARTS = 32

FIELDS = ["iso3", "name", "year", "quarter", "cells", "median", "share_below_minimum",
          "share_with_none", "minimum", "passes", "platforms", "area_share_below_minimum",
          "area_share_with_none"]


def year_items(geometry, year: int, *, archive: str = "planetary", source=catalogue.RADAR,
               transport, only_touching: bool = False) -> tuple[list[dict], list[dict]]:
    """Every scene of one calendar year over the geometry, each counted once, and the
    search records behind them."""

    items, seen, records = [], set(), []
    many = len(boundaries.parts(geometry)) > MANY_PARTS
    boxes = grouped_search_boxes(geometry) if many else boundaries.search_boxes(geometry)
    # Keep only scenes that touch the place itself: always for grouped boxes, and on request
    # (sea zones, whose boxes take in coast and land that was cut out).
    keep_touching = many or only_touching
    if keep_touching:
        from shapely.geometry import shape
        from shapely.prepared import prep
        target = prep(geometry)
    for box_ in boxes:
        if archive in catalogue.ASF_ARCHIVES:
            found, record = catalogue.search_asf(box_, date(year, 1, 1), date(year, 12, 31), transport=transport,
                                                 mission=catalogue.ASF_ARCHIVES[archive])
        else:
            found, record = catalogue.search_split(source, box_, date(year, 1, 1), date(year, 12, 31),
                                                   transport=transport)
        records.append(record)
        for item in found:
            # Neighbouring boxes return the same scene; count it once.
            key = (item["pass"], json.dumps(item["geometry"], sort_keys=True))
            if key in seen:
                continue
            seen.add(key)
            # Grouped boxes take in open sea between islands; keep only scenes over the place.
            if keep_touching and not target.intersects(shape(item["geometry"])):
                continue
            items.append(item)
    return items, records


def rows_for_area(area, geometry, years, *, cell, transport, today, archive: str = "planetary",
                  source=catalogue.RADAR, only_touching: bool = False) -> tuple[list[dict], list[dict]]:
    """One row per finished quarter. A quarter that has not ended yet is left out,
    because a part-quarter would read as a gap."""

    from shapely.geometry import shape
    from shapely.prepared import prep

    cells = boundaries.grid_cells(geometry, cell)
    weights = coverage.cell_weights(cells, geometry)
    target = prep(geometry)
    rows, provenance = [], []
    for year in years:
        if date(year, 1, 1) > today:
            continue
        items, records = year_items(geometry, year, archive=archive, source=source, transport=transport,
                                    only_touching=only_touching)
        provenance += [{"iso3": area.iso3, "year": year, **record} for record in records]
        for quarter in QUARTER_MONTHS:
            start, end = quarter_bounds(year, quarter)
            if end >= today:
                continue
            in_quarter = [item for item in items if item["day"] and quarter_of(item["day"]) == quarter]
            counts = coverage.looks_per_cell(in_quarter, cells)
            # The search box is a rectangle, so it also returns scenes over the neighbours.
            # Only scenes that touch the place itself count as its passes and satellites.
            over = [item for item in in_quarter if target.intersects(shape(item["geometry"]))]
            summary = coverage.summarise(counts, minimum=assess.minimum_looks((end - start).days + 1),
                                         weights=weights)
            rows.append({
                "iso3": area.iso3, "name": area.name, "year": year, "quarter": quarter,
                "cells": summary["cells"], "median": summary["median"],
                "share_below_minimum": summary["share_below_minimum"],
                "share_with_none": summary.get("share_with_none"), "minimum": summary["minimum"],
                "passes": len({item["pass"] for item in over}),
                "platforms": " ".join(sorted({item["platform"] for item in over if item["platform"]})),
                "area_share_below_minimum": summary.get("area_share_below_minimum"),
                "area_share_with_none": summary.get("area_share_with_none"),
            })
    return rows, provenance


BLIND_FIELDS = ["iso3", "name", "year", "quarter", "cells", "minimum", "radar_dark", "optical_dark", "blind"]


def blind_rows(area, geometry, years, *, cell, transport, today) -> tuple[list[dict], list[dict]]:
    """Per finished quarter: the share of cells free radar missed, the share cloud-free
    optical missed, and the share both missed. The last is where nothing free saw."""

    cells = boundaries.grid_cells(geometry, cell)
    rows, provenance = [], []
    for year in years:
        if date(year, 1, 1) > today:
            continue
        found = {}
        for source in (catalogue.RADAR, catalogue.OPTICAL):
            items, seen = [], set()
            for box_ in boundaries.search_boxes(geometry):
                got, record = catalogue.search_split(source, box_, date(year, 1, 1), date(year, 12, 31),
                                                     transport=transport)
                provenance.append({"iso3": area.iso3, "year": year, **record})
                for item in got:
                    key = (item["pass"], json.dumps(item["geometry"], sort_keys=True))
                    if key not in seen:
                        seen.add(key)
                        items.append(item)
            found[source.kind] = items
        for quarter in QUARTER_MONTHS:
            start, end = quarter_bounds(year, quarter)
            if end >= today:
                continue
            minimum = assess.minimum_looks((end - start).days + 1)
            counts = {kind: coverage.looks_per_cell([i for i in items if i["day"] and quarter_of(i["day"]) == quarter],
                                                    cells) for kind, items in found.items()}
            n = len(cells) or 1
            rows.append({
                "iso3": area.iso3, "name": area.name, "year": year, "quarter": quarter, "cells": len(cells),
                "minimum": minimum,
                "radar_dark": round(sum(c < minimum for c in counts["radar"]) / n, 3),
                "optical_dark": round(sum(c < minimum for c in counts["optical"]) / n, 3),
                "blind": assess.joint_blind_share(counts["radar"], counts["optical"], minimum) or 0.0,
            })
    return rows, provenance


def write_blind(rows: list[dict], meta: dict, provenance: list[dict], out: Path) -> Path:
    report.assert_no_shapes({"rows": rows, "meta": meta, "provenance": provenance})
    out.mkdir(parents=True, exist_ok=True)
    with (out / "blind.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=BLIND_FIELDS)
        writer.writeheader()
        for row in sorted(rows, key=lambda r: (r["iso3"], r["year"], r["quarter"])):
            writer.writerow({k: row[k] for k in BLIND_FIELDS})
    (out / "provenance.json").write_text(json.dumps({"meta": meta, "searches": provenance}, indent=1) + "\n")
    worst = sorted(rows, key=lambda r: -r["blind"])[:15]
    lines = ["# Where neither free radar nor clear free photos looked three times", "",
             f"Read {meta['ran_at']}. Grid {meta['cell_degrees']} degrees. A cell is blind in a quarter if neither "
             f"Sentinel-1 radar nor a Sentinel-2 scene with at most {catalogue.OPTICAL.max_cloud:g}% cloud gave it "
             f"{meta['minimum']} looks. Scene cloud is a whole-scene figure, so a cell can be cloudy in a scene "
             "counted as clear, and clear in one left out.", "",
             "| Country | Quarter | Radar dark | Optical dark | Blind (neither) |", "|---|---|---|---|---|"]
    lines += [f"| {r['name']} ({r['iso3']}) | {r['year']} Q{r['quarter']} | {r['radar_dark']:.0%} | "
              f"{r['optical_dark']:.0%} | {r['blind']:.0%} |" for r in worst]
    md = out / "BLIND.md"
    md.write_text("\n".join(lines + ["", "Full table: `blind.csv`.", ""]))
    return md


def dark_spells(rows: list[dict], *, threshold: float = assess.DARK_SHARE) -> list[dict]:
    """Runs of consecutive quarters in which at least `threshold` of a country's cells
    fell below the minimum. Longest and darkest first."""

    spells: list[dict] = []
    by_area: dict[str, list[dict]] = {}
    for row in rows:
        by_area.setdefault(row["iso3"], []).append(row)
    for iso3, area_rows in by_area.items():
        area_rows.sort(key=lambda r: (r["year"], r["quarter"]))
        current: list[dict] = []
        previous_index = None
        for row in area_rows + [None]:
            index = None if row is None else row["year"] * 4 + row["quarter"]
            dark = row is not None and (row["share_below_minimum"] or 0) >= threshold
            contiguous = previous_index is not None and index == previous_index + 1
            if current and (not dark or not contiguous):
                spells.append({
                    "iso3": iso3, "name": current[0]["name"],
                    "from": f"{current[0]['year']} Q{current[0]['quarter']}",
                    "to": f"{current[-1]['year']} Q{current[-1]['quarter']}",
                    "quarters": len(current),
                    "worst_share": max(r["share_below_minimum"] for r in current),
                })
                current = []
            if dark:
                current.append(row)
            previous_index = index
    spells.sort(key=lambda s: (-s["quarters"], -s["worst_share"], s["iso3"]))
    return spells


def to_markdown(rows: list[dict], spells: list[dict], meta: dict) -> str:
    optical = meta.get("source", "sentinel-1") != "sentinel-1"
    looks = "distinct days with a mostly cloud-free scene" if optical else "distinct passes"
    lines = [
        "# Free optical coverage ledger" if optical else "# Free radar coverage ledger",
        "",
        f"Footprints from {meta['catalogue']}, read {meta['ran_at']}. "
        f"Grid {meta['cell_degrees']} degrees. A cell is dark in a quarter if it got fewer than "
        f"{meta['minimum']} {looks} over its centre. A spell is a run of quarters in which "
        f"at least {int(assess.DARK_SHARE * 100)}% of a country's cells were dark.",
        "",
        "Counts are of catalogued products in one archive. A country with no spell can still have dark "
        "strips smaller than the threshold.",
        "",
        "## Dark spells",
        "",
    ]
    if not spells:
        lines.append("None.")
    else:
        lines += ["| Country | From | To | Quarters | Worst share dark |", "|---|---|---|---|---|"]
        lines += [f"| {s['name']} ({s['iso3']}) | {s['from']} | {s['to']} | {s['quarters']} | {s['worst_share']:.0%} |"
                  for s in spells]
    if meta.get("search_failed"):
        lines += ["", "Left out because the archive's search kept failing during this run: "
                  + ", ".join(meta["search_failed"]) + "."]
    lines += ["", "Full table: `ledger.csv` (one row per country and quarter).", ""]
    return "\n".join(lines)


def write(rows: list[dict], spells: list[dict], meta: dict, provenance: list[dict], out: Path) -> Path:
    report.assert_no_shapes({"rows": rows, "spells": spells, "meta": meta, "provenance": provenance})
    out.mkdir(parents=True, exist_ok=True)
    with (out / "ledger.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for row in sorted(rows, key=lambda r: (r["iso3"], r["year"], r["quarter"])):
            writer.writerow({k: row[k] for k in FIELDS})
    with (out / "spells.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["iso3", "name", "from", "to", "quarters", "worst_share"])
        writer.writeheader()
        writer.writerows(spells)
    import json
    (out / "provenance.json").write_text(json.dumps({"meta": meta, "searches": provenance}, indent=1) + "\n")
    md = out / "LEDGER.md"
    md.write_text(to_markdown(rows, spells, meta))
    return md


def compare(first: list[dict], second: list[dict], *, threshold: float = 0.10) -> list[dict]:
    """Quarters where two archives disagree about how dark a country was: the share of
    cells below the minimum differs by more than `threshold`, or one calls it a dark
    quarter (at least DARK_SHARE) and the other does not. Rows present in only one
    archive are listed too."""

    key = lambda r: (r["iso3"], int(r["year"]), int(r["quarter"]))
    a = {key(r): r for r in first}
    b = {key(r): r for r in second}
    out = []
    for k in sorted(set(a) | set(b)):
        if k not in a or k not in b:
            out.append({"iso3": k[0], "year": k[1], "quarter": k[2], "first": a.get(k, {}).get("share_below_minimum"),
                        "second": b.get(k, {}).get("share_below_minimum"), "reason": "missing in one archive"})
            continue
        x, y = float(a[k]["share_below_minimum"]), float(b[k]["share_below_minimum"])
        dark_x, dark_y = x >= assess.DARK_SHARE, y >= assess.DARK_SHARE
        if abs(x - y) > threshold or dark_x != dark_y:
            out.append({"iso3": k[0], "year": k[1], "quarter": k[2], "first": x, "second": y,
                        "reason": "dark in one archive only" if dark_x != dark_y else "shares differ"})
    return out


def read_csv(path: Path) -> list[dict]:
    with path.open() as handle:
        return list(csv.DictReader(handle))


# --- Resuming a long run --------------------------------------------------------
#
# A full ledger takes hours. Each country is saved as soon as it is counted, in
# <out>/areas/, so a run that stops can be started again and skips what is done.
# A saved country is reused only if it was counted from the same archive, years and
# grid, and its last quarter is still the last finished one.

def _area_path(out: Path, iso3: str) -> Path:
    return out / "areas" / f"{iso3}.json"


def save_area(out: Path, iso3: str, rows: list[dict], provenance: list[dict], *, archive: str, years, cell: float,
              today: date) -> None:
    import json
    record = {"iso3": iso3, "archive": archive, "years": [years.start, years.stop - 1], "cell": cell,
              "last_quarter": _last_finished_quarter(today), "rows": rows, "provenance": provenance}
    report.assert_no_shapes(record)
    path = _area_path(out, iso3)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(record))
    temporary.replace(path)


def load_area(out: Path, iso3: str, *, archive: str, years, cell: float, today: date | None = None):
    import json
    path = _area_path(out, iso3)
    if not path.exists():
        return None
    record = json.loads(path.read_text())
    same = (record.get("archive") == archive and record.get("years") == [years.start, years.stop - 1]
            and record.get("cell") == cell
            and record.get("last_quarter") == _last_finished_quarter(today or date.today()))
    return (record["rows"], record["provenance"]) if same else None


def _last_finished_quarter(today: date) -> str:
    quarter = (today.month - 1) // 3  # the quarter before the current one, 0 meaning Q4 of last year
    return f"{today.year - 1} Q4" if quarter == 0 else f"{today.year} Q{quarter}"
