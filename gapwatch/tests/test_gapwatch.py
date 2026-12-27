import re
import csv
import json
from datetime import date

import pytest

from gapwatch import assess, coverage, exposure, report
from gapwatch.cli import main
from gapwatch.watchlist import load_watchlist

from conftest import FakeCatalogue

AAA = (-20, -40, -19, -39)
BBB = (-10, -40, -9, -39)
HALF_AAA = (-20, -40, -19.5, -39)  # covers the west half only


def watchlist(tmp_path):
    path = tmp_path / "watch.csv"
    path.write_text("# test\niso3,name,stake,stake_label,stake_source\n"
                    "AAA,Alpha,9.5,Very High,test\nBBB,Bravo,6.0,High,test\n", encoding="utf-8")
    return path


def months(year, bounds, n=3, day=10):
    return [(f"{year}-{m:02d}-{day:02d}", bounds) for m in (1, 2, 3)[:n]]


def table():
    t = {}
    for year in (2024, 2025):  # baselines: both areas well covered by radar and optical
        t[("sentinel-1-grd", year)] = months(year, AAA) + months(year, BBB)
        t[("sentinel-2-l2a", year)] = months(year, AAA) + months(year, BBB)
    # This year: Alpha loses all radar and keeps optical only over its west half.
    t[("sentinel-1-grd", 2026)] = months(2026, BBB)
    t[("sentinel-2-l2a", 2026)] = months(2026, HALF_AAA) + months(2026, BBB)
    return t


def run(tmp_path, catalogue, end="2026-03-31", extra=()):
    local = tmp_path / "local"
    code = main(["run", "--watchlist", str(watchlist(tmp_path)), "--end", end, "--days", "90",
                 "--cell", "0.25", "--local", str(local), "--out", str(local / "reports"), *extra],
                transport=catalogue, fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode())
    assert code == 0
    return json.loads((local / "reports" / f"gapwatch_{end}.json").read_text())


def test_flags_and_ranks_the_area_that_went_dark(tmp_path):
    out = run(tmp_path, FakeCatalogue(table()))
    alpha, bravo = out["areas"]
    assert alpha["iso3"] == "AAA" and bravo["iso3"] == "BBB"
    codes = {f["code"] for f in alpha["flags"]}
    assert {"RADAR_DARK", "RADAR_DROP", "OPTICAL_DARK", "NO_FREE_VIEW"} <= codes
    assert alpha["current"]["radar"]["share_below_minimum"] == 1.0
    assert alpha["no_free_view_share"] == 0.5
    assert alpha["priority"] == pytest.approx(9.5 * (0.5 + 0.25 * 0.5), abs=0.001)
    assert bravo["flags"] == [] and bravo["priority"] == 0
    assert any("NISAR" in a for a in alpha["alternatives"])
    assert out["run"]["baseline_years"] == [2024, 2025]
    assert out["run"]["minimum"] == 3


def test_report_has_provenance_and_no_shapes(tmp_path):
    out = run(tmp_path, FakeCatalogue(table()))
    report.assert_no_shapes(out)
    alpha = out["areas"][0]
    assert {p["source"] for p in alpha["provenance"]} == {"sentinel-1", "sentinel-2"}
    assert all("bbox" not in p["query"] for p in alpha["provenance"])
    md = (tmp_path / "local" / "reports" / "gapwatch_2026-03-31.md").read_text()
    assert "Alpha (AAA)" in md and "What may still be used" in md
    # No coordinate of the test squares may leak. Dates and times (2026-12-19T...)
    # carry "-19" or "-40" too, so match only a minus sign that no digit precedes.
    assert not re.search(r"(?<![0-9])-(?:40|39|20|19)(?![0-9])", md)


def test_paging_is_followed(tmp_path):
    fake = FakeCatalogue(table())
    run(tmp_path, fake)
    assert any(call.get("token") for call in fake.calls)


def test_changes_since_previous_run(tmp_path):
    t = table()
    run(tmp_path, FakeCatalogue(t), end="2026-03-31")
    # Next run: radar comes back over Alpha.
    t[("sentinel-1-grd", 2026)] = months(2026, AAA, day=20) + months(2026, AAA, day=25) + months(2026, BBB)
    out = run(tmp_path, FakeCatalogue(t), end="2026-04-07")
    assert out["changes"]["previous_run"] == "2026-03-31"
    assert "RADAR_DARK" in out["changes"]["cleared"]["AAA"]


def test_local_folder_is_required(tmp_path):
    with pytest.raises(SystemExit):
        main(["run", "--watchlist", str(watchlist(tmp_path)), "--local", str(tmp_path / "cache"),
              "--out", str(tmp_path / "out")], transport=FakeCatalogue({}))


def test_report_refuses_shapes():
    with pytest.raises(ValueError):
        report.assert_no_shapes({"areas": [{"geometry": {}}]})


def test_minimum_and_summary():
    assert assess.minimum_looks(90) == 3 and assess.minimum_looks(10) == 1
    s = coverage.summarise([0, 1, 3, 5], minimum=3)
    assert s["share_below_minimum"] == 0.5 and s["share_with_none"] == 0.25


def test_drop_needs_a_real_baseline():
    now = {"radar": {"cells": 4, "median": 0, "share_below_minimum": 0.0, "minimum": 3}}
    flags = assess.flags_for(now, {"radar": [{"cells": 4, "median": 1}]}, joint_blind=0.0)
    assert not any(f.code == "RADAR_DROP" for f in flags)


def test_watchlist_rejects_unknown_columns(tmp_path):
    path = tmp_path / "w.csv"
    path.write_text("iso3,name,stake,stake_label,stake_source,lat\nAAA,A,1,x,y,0\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_watchlist(path)


def test_shipped_watchlist_loads():
    from pathlib import Path
    areas = load_watchlist(Path(__file__).resolve().parents[1] / "data" / "watchlist.csv")
    assert len(areas) == 36 and len({a.iso3 for a in areas}) == 36


def test_flagged_rows_sort_above_quiet_ones_at_equal_priority():
    from gapwatch.assess import sort_key
    rows = [
        {"iso3": "AAA", "priority": 0.0, "stake": 5.0, "flags": []},
        {"iso3": "BBB", "priority": 0.0, "stake": 3.0, "flags": [{"code": "OPTICAL_DARK"}]},
        {"iso3": "CCC", "priority": 1.2, "stake": 2.0, "flags": [{"code": "RADAR_DARK"}]},
    ]
    assert [r["iso3"] for r in sorted(rows, key=sort_key)] == ["CCC", "BBB", "AAA"]


def every_month(year, bounds, months_=range(1, 13)):
    return [(f"{year}-{m:02d}-{d:02d}", bounds) for m in months_ for d in (5, 15)]


def test_ledger_lists_a_closed_gap_as_a_dated_spell(tmp_path):
    from gapwatch import ledger
    t = {
        ("sentinel-1-grd", 2021): every_month(2021, AAA) + every_month(2021, BBB),
        # Alpha goes dark for three quarters of 2022, then comes back in October.
        ("sentinel-1-grd", 2022): every_month(2022, AAA, range(10, 13)) + every_month(2022, BBB),
        ("sentinel-1-grd", 2023): every_month(2023, AAA) + every_month(2023, BBB),
    }
    local = tmp_path / "local"
    out = local / "ledger"
    code = main(["ledger", "--watchlist", str(watchlist(tmp_path)), "--from-year", "2021", "--to-year", "2023",
                 "--local", str(local), "--out", str(out)],
                transport=FakeCatalogue(t), fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode(),
                today=date(2023, 5, 2))
    assert code == 0
    rows = list(__import__("csv").DictReader((out / "ledger.csv").open()))
    # 2021 and 2022 have 4 quarters each; 2023 only Q1 has ended.
    assert len([r for r in rows if r["iso3"] == "AAA"]) == 9
    spells = list(__import__("csv").DictReader((out / "spells.csv").open()))
    assert [(s["iso3"], s["from"], s["to"], s["quarters"]) for s in spells] == [("AAA", "2022 Q1", "2022 Q3", "3")]
    assert "Dark spells" in (out / "LEDGER.md").read_text()
    assert ledger.quarter_bounds(2024, 1) == (date(2024, 1, 1), date(2024, 3, 31))


def test_dark_spells_break_on_a_missing_quarter():
    from gapwatch.ledger import dark_spells
    row = lambda y, q, s: {"iso3": "AAA", "name": "Alpha", "year": y, "quarter": q, "share_below_minimum": s}
    spells = dark_spells([row(2022, 1, 0.9), row(2022, 2, 0.8), row(2022, 4, 0.7), row(2023, 1, 0.1)])
    assert [(s["from"], s["to"], s["quarters"]) for s in spells] == [("2022 Q1", "2022 Q2", 2), ("2022 Q4", "2022 Q4", 1)]


class FakeASF:
    """Answers ASF param-API GET requests from the same table shape as FakeCatalogue,
    in ASF's GeoJSON form (startTime, platform, pathNumber)."""

    def __init__(self, table):
        self.table = table
        self.urls = []

    def __call__(self, url):
        from urllib.parse import parse_qs, urlparse
        self.urls.append(url)
        q = {k: v[0] for k, v in parse_qs(urlparse(url).query).items()}
        assert q["processingLevel"] == "GRD_HD" and q["output"] == "geojson"
        year = int(q["start"][:4])
        coords = q["intersectsWith"][len("POLYGON(("):-2].split(",")
        xs = [float(c.split()[0]) for c in coords]
        ys = [float(c.split()[1]) for c in coords]
        west, east, south, north = min(xs), max(xs), min(ys), max(ys)
        rows = [r for r in self.table.get(("sentinel-1-grd", year), [])
                if not (r[1][2] < west or r[1][0] > east or r[1][3] < south or r[1][1] > north)
                and q["start"][:10] <= r[0] <= q["end"][:10]]
        return json.dumps({"type": "FeatureCollection", "features": [
            {"type": "Feature", "geometry": __import__("conftest").square(*bounds),
             "properties": {"startTime": f"{day}T10:00:00Z", "platform": "Sentinel-1A", "pathNumber": i}}
            for i, (day, bounds) in enumerate(rows)]}).encode()


def ledger_table():
    return {
        ("sentinel-1-grd", 2021): every_month(2021, AAA) + every_month(2021, BBB),
        ("sentinel-1-grd", 2022): every_month(2022, AAA, range(10, 13)) + every_month(2022, BBB),
    }


def run_ledger(tmp_path, name, **kwargs):
    local = tmp_path / "local"
    out = local / name
    extra = ["--archive", "asf"] if "asf_transport" in kwargs else []
    assert main(["ledger", "--watchlist", str(watchlist(tmp_path)), "--from-year", "2021", "--to-year", "2022",
                 "--local", str(local), "--out", str(out), *extra],
                fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode(),
                today=date(2023, 1, 5), **kwargs) == 0
    return out


def test_asf_ledger_matches_and_compare_is_quiet(tmp_path, capsys):
    t = ledger_table()
    planetary = run_ledger(tmp_path, "pc", transport=FakeCatalogue(t))
    asf = FakeASF(t)
    other = run_ledger(tmp_path, "asf", asf_transport=asf)
    assert asf.urls, "the ASF archive was not asked"
    spells = list(__import__("csv").DictReader((other / "spells.csv").open()))
    assert [(s["iso3"], s["from"], s["to"]) for s in spells] == [("AAA", "2022 Q1", "2022 Q3")]
    assert "Alaska Satellite Facility" in (other / "LEDGER.md").read_text()
    capsys.readouterr()
    assert main(["compare", str(planetary / "ledger.csv"), str(other / "ledger.csv")]) == 0
    assert "0 quarters disagree" in capsys.readouterr().err


def test_compare_names_a_quarter_dark_in_one_archive_only():
    from gapwatch.ledger import compare
    row = lambda s: [{"iso3": "AAA", "year": "2022", "quarter": "1", "share_below_minimum": str(s)}]
    out = compare(row(0.30), row(0.22))
    assert [(r["year"], r["quarter"], r["reason"]) for r in out] == [(2022, 1, "dark in one archive only")]
    assert compare(row(0.05), row(0.10)) == []


def test_asf_refuses_a_full_answer():
    from gapwatch import catalogue
    full = lambda url: json.dumps({"features": [{"geometry": None, "properties": {}}] * 3}).encode()
    with pytest.raises(RuntimeError):
        catalogue.search_asf((-20, -40, -19, -39), date(2022, 1, 1), date(2022, 12, 31), transport=full, max_results=3)


def test_asf_asks_in_month_sized_pieces():
    from gapwatch import catalogue
    asked = []
    def empty(url):
        asked.append(url)
        return b'{"features": []}'
    items, record = catalogue.search_asf((-20, -40, -19, -39), date(2022, 1, 1), date(2022, 12, 31), transport=empty)
    assert len(asked) == 12 and record["pages"] == 12 and items == []
    assert record["query"]["start"].startswith("2022-01-01") and record["query"]["end"].startswith("2022-12-31")


def test_ledger_resumes_from_saved_countries(tmp_path):
    t = ledger_table()
    first = FakeCatalogue(t)
    out = run_ledger(tmp_path, "pc", transport=first)
    assert (out / "areas" / "AAA.json").exists() and first.calls
    again = FakeCatalogue(t)
    run_ledger(tmp_path, "pc", transport=again)
    assert again.calls == [], "saved countries were searched again"
    spells = list(__import__("csv").DictReader((out / "spells.csv").open()))
    assert [(s["iso3"], s["from"], s["to"]) for s in spells] == [("AAA", "2022 Q1", "2022 Q3")]


def test_saved_country_is_not_reused_after_a_new_quarter_ends(tmp_path):
    from gapwatch import ledger
    ledger.save_area(tmp_path, "AAA", [], [], archive="planetary", years=range(2021, 2023), cell=0.25,
                     today=date(2023, 1, 5))
    assert ledger.load_area(tmp_path, "AAA", archive="planetary", years=range(2021, 2023), cell=0.25,
                            today=date(2023, 2, 1)) is not None
    assert ledger.load_area(tmp_path, "AAA", archive="planetary", years=range(2021, 2023), cell=0.25,
                            today=date(2023, 4, 2)) is None
    assert ledger.load_area(tmp_path, "AAA", archive="asf", years=range(2021, 2023), cell=0.25,
                            today=date(2023, 2, 1)) is None


def test_wide_outlines_are_searched_in_pieces():
    from shapely.geometry import MultiPolygon, box
    from gapwatch.boundaries import grid_cells, search_boxes
    # A made-up country split by the date line, like Russia's far east, plus a wide band.
    far_east = box(170, 60, 180, 62)
    far_west = box(-180, 60, -175, 62)
    wide = box(20, 50, 120, 51)
    boxes = search_boxes(MultiPolygon([far_east, far_west, wide]), max_width=60)
    assert all(east - west <= 60 for west, _, east, _ in boxes)
    assert (170, 60, 180, 62) in boxes and (-180, 60, -175, 62) in boxes
    assert len([b for b in boxes if b[1] == 50]) == 2
    # Cells come from each piece, not from a box spanning the whole globe.
    cells = grid_cells(MultiPolygon([far_east, far_west]), 1.0)
    assert len(cells) == (10 + 5) * 2


def test_ledger_counts_a_scene_once_when_two_search_pieces_return_it(tmp_path):
    from shapely.geometry import box
    from gapwatch import ledger
    from gapwatch.watchlist import Area
    geometry = box(0, 0, 100, 1)  # wider than one search piece
    scene = (0, 0, 100, 1)
    t = {("sentinel-1-grd", 2021): [(f"2021-0{m}-05", scene) for m in range(1, 4)]}
    fake = FakeCatalogue(t)
    rows, provenance = ledger.rows_for_area(Area("WWW", "Wide", 0, "", ""), geometry, [2021], cell=1.0,
                                            transport=fake, today=date(2021, 4, 2))
    assert len({tuple(call["bbox"]) for call in fake.calls}) >= 2
    assert rows[0]["passes"] == 3
    assert rows[0]["share_below_minimum"] == 0.0


def test_ledger_can_count_cloud_free_optical_instead_of_radar(tmp_path):
    t = {
        ("sentinel-2-l2a", 2021): every_month(2021, AAA) + every_month(2021, BBB),
        ("sentinel-1-grd", 2021): [],
    }
    local = tmp_path / "local"
    out = local / "optical"
    fake = FakeCatalogue(t)
    code = main(["ledger", "--source", "sentinel-2", "--watchlist", str(watchlist(tmp_path)), "--from-year", "2021",
                 "--to-year", "2021", "--local", str(local), "--out", str(out)],
                transport=fake, fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode(),
                today=date(2022, 1, 5))
    assert code == 0
    assert {call["collections"][0] for call in fake.calls} == {"sentinel-2-l2a"}
    assert all(call["query"]["eo:cloud_cover"]["lte"] == 30.0 for call in fake.calls)
    rows = list(__import__("csv").DictReader((out / "ledger.csv").open()))
    assert rows and all(float(r["share_below_minimum"]) == 0.0 for r in rows)
    assert "Free optical coverage ledger" in (out / "LEDGER.md").read_text()


def test_asf_counts_radar_only(tmp_path):
    import pytest
    with pytest.raises(SystemExit):
        main(["ledger", "--archive", "asf", "--source", "sentinel-2", "--watchlist", str(watchlist(tmp_path)),
              "--local", str(tmp_path), "--out", str(tmp_path / "o")], transport=FakeCatalogue({}))


def test_a_search_too_long_for_its_pages_is_split_in_halves():
    from gapwatch import catalogue
    rows = [(f"2021-{m:02d}-{d:02d}", (-20, -40, -19, -39)) for m in range(1, 13) for d in (3, 13, 23)]
    fake = FakeCatalogue({("sentinel-1-grd", 2021): rows})

    def dated(url, body):
        query = json.loads(body)
        start, end = query["datetime"][:10], query["datetime"].split("/")[1][:10]
        keep = [r for r in rows if start <= r[0] <= end]
        return FakeCatalogue({("sentinel-1-grd", 2021): keep})(url, body)

    items, record = catalogue.search_split(catalogue.RADAR, (-21, -41, -18, -38), date(2021, 1, 1),
                                           date(2021, 12, 31), transport=dated, max_pages=4)
    assert len(items) == 36
    assert record["windows"] > 1


def test_blind_counts_cells_neither_radar_nor_clear_optical_saw(tmp_path):
    # Alpha: radar dark all year, optical dark in Q1 only -> blind in Q1 only.
    t = {
        ("sentinel-1-grd", 2021): every_month(2021, BBB),
        ("sentinel-2-l2a", 2021): every_month(2021, AAA, range(4, 13)) + every_month(2021, BBB),
    }
    local = tmp_path / "local"
    out = local / "blind"
    code = main(["blind", "--watchlist", str(watchlist(tmp_path)), "--from-year", "2021", "--to-year", "2021",
                 "--local", str(local), "--out", str(out)],
                transport=FakeCatalogue(t), fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode(),
                today=date(2022, 1, 5))
    assert code == 0
    rows = {(r["iso3"], r["quarter"]): r for r in __import__("csv").DictReader((out / "blind.csv").open())}
    assert float(rows[("AAA", "1")]["radar_dark"]) == 1.0
    assert float(rows[("AAA", "1")]["blind"]) == 1.0
    assert float(rows[("AAA", "2")]["blind"]) == 0.0
    assert float(rows[("BBB", "1")]["blind"]) == 0.0
    assert "neither" in (out / "BLIND.md").read_text()


def test_pick_shard_splits_the_list_without_overlap():
    from gapwatch.cli import pick_shard

    codes = [f"C{i:02d}" for i in range(14)]
    shards = [pick_shard(codes, f"{k}/4") for k in range(1, 5)]
    assert sorted(sum(shards, [])) == codes
    assert pick_shard(codes, "") == codes
    with pytest.raises(SystemExit):
        pick_shard(codes, "5/4")


def test_world_watchlist_loads_and_leaves_out_the_crisis_list():
    from pathlib import Path
    from gapwatch.watchlist import load_watchlist

    here = Path(__file__).resolve().parents[1] / "data"
    world = {a.iso3 for a in load_watchlist(here / "world_watchlist.csv")}
    crisis = {a.iso3 for a in load_watchlist(here / "watchlist.csv")}
    assert len(world) == 140 and not world & crisis
    assert {"RUS", "USA"} <= world and "ATA" not in world


def test_an_archive_outage_drops_one_area_not_the_run(tmp_path, capsys):
    import urllib.error
    working, calls = FakeASF(ledger_table()), []
    def down_once(url):  # the first search fails (as after all retries), the rest answer
        calls.append(url)
        if len(calls) == 1:
            raise urllib.error.URLError("connection reset")
        return working(url)
    out = run_ledger(tmp_path, "asf", asf_transport=down_once)
    provenance = json.loads((out / "provenance.json").read_text())
    assert provenance["meta"]["search_failed"] == ["AAA"]
    assert "AAA" in (out / "LEDGER.md").read_text()
    assert {row["iso3"] for row in __import__("csv").DictReader((out / "ledger.csv").open())} == {"BBB"}
    assert "search failed after retries" in capsys.readouterr().err


def test_exposure_counts_events_in_dark_cells_and_publishes_only_counts(tmp_path):
    import csv as csv_
    # Country AAA is the square -20..-19, -40..-39. Radar covers only its western half
    # (cells west of -19.5) in 2022, every month.
    west = (-20, -40, -19.5, -39)
    t = {("sentinel-1-grd", 2022): every_month(2022, west)}
    local = tmp_path / "local"
    local.mkdir()
    events = local / "events.csv"
    with events.open("w", newline="") as handle:
        w = csv_.writer(handle)
        w.writerow(["date_start", "latitude", "longitude", "best", "where_prec"])
        w.writerow(["2022-02-10", "-39.6", "-19.9", "5", "1"])   # covered cell
        w.writerow(["2022-05-10", "-39.6", "-19.2", "10", "1"])  # dark cell
        w.writerow(["2022-08-10", "-39.6", "-19.1", "1", "2"])   # dark cell
        w.writerow(["2022-08-10", "-39.6", "-19.1", "50", "6"])  # vague location: left out
        w.writerow(["2022-08-10", "-30.0", "0.0", "3", "1"])     # outside every outline
    out = local / "exposure"
    code = main(["exposure", "--events", str(events), "--from-year", "2022", "--to-year", "2022",
                 "--local", str(local), "--out", str(out)],
                transport=FakeCatalogue(t), fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode(),
                today=date(2023, 1, 5))
    assert code == 0
    rows = list(csv_.DictReader((out / "exposure.csv").open()))
    assert rows == [{"iso3": "AAA", "year": "2022", "events": "3", "events_dark": "2", "share_events_dark": "0.667",
                     "weight": "16", "weight_dark": "11", "share_weight_dark": "0.688"}]
    meta = json.loads((out / "meta.json").read_text())
    assert meta["left_out_vague_location"] == 1 and meta["outside_every_outline"] == 1
    published = "".join(p.read_text() for p in out.iterdir())
    assert "-39.6" not in published and "-19.1" not in published


def test_exposure_minimum_one_counts_only_places_with_no_pass(tmp_path):
    import csv as csv_
    # One pass over the western half in May 2022: below the usual line of three, but not none.
    west = (-20, -40, -19.5, -39)
    t = {("sentinel-1-grd", 2022): [("2022-05-05", west)]}
    local = tmp_path / "local"
    local.mkdir()
    events = local / "events.csv"
    with events.open("w", newline="") as handle:
        w = csv_.writer(handle)
        w.writerow(["date_start", "latitude", "longitude", "best", "where_prec"])
        w.writerow(["2022-05-10", "-39.6", "-19.9", "5", "1"])   # one pass this quarter
        w.writerow(["2022-05-10", "-39.6", "-19.2", "10", "1"])  # no pass
    found = {}
    for line in (None, 1):
        out = local / f"exposure{line}"
        extra = ["--minimum", str(line)] if line else []
        assert main(["exposure", "--events", str(events), "--from-year", "2022", "--to-year", "2022",
                     "--local", str(local), "--out", str(out), *extra],
                    transport=FakeCatalogue(t),
                    fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode(),
                    today=date(2023, 1, 5)) == 0
        found[line] = list(csv_.DictReader((out / "exposure.csv").open()))[0]["events_dark"]
        assert json.loads((out / "meta.json").read_text())["minimum"] == (line or 3)
    assert found == {None: "2", 1: "1"}


def test_exposure_edge_range_grows_and_shrinks_the_outlines(tmp_path):
    import csv as csv_
    # As above: radar covers only the western half of AAA (west of -19.5). The dark
    # cell's centre lies about 32 km east of that edge; the covered cell's centre lies
    # about 11 km inside the footprint's western edge. So at 40 km, grown outlines
    # reach the dark cell and shrunk outlines drop the covered one.
    t = {("sentinel-1-grd", 2022): every_month(2022, (-20, -40, -19.5, -39))}
    local = tmp_path / "local"
    local.mkdir()
    events = local / "events.csv"
    with events.open("w", newline="") as handle:
        w = csv_.writer(handle)
        w.writerow(["date_start", "latitude", "longitude", "best", "where_prec"])
        w.writerow(["2022-02-10", "-39.6", "-19.9", "5", "1"])
        w.writerow(["2022-05-10", "-39.6", "-19.2", "10", "1"])
    out = local / "exposure"
    code = main(["exposure", "--events", str(events), "--from-year", "2022", "--to-year", "2022",
                 "--local", str(local), "--out", str(out), "--edge-km", "40"],
                transport=FakeCatalogue(t), fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode(),
                today=date(2023, 1, 5))
    assert code == 0
    row = next(csv_.DictReader((out / "exposure.csv").open()))
    assert (row["weight_dark"], row["weight_dark_wide"], row["weight_dark_narrow"]) == ("10", "0", "15")
    assert json.loads((out / "meta.json").read_text())["edge_km"] == 40.0


def test_exposure_wide_outlines_see_a_pass_that_stops_outside_the_square(tmp_path):
    import csv as csv_
    # Radar stops at -19.3, about 4 km west of the event's square (-19.25..-19.0) and
    # about 9 km from the event. Grown by 15 km, that pass reaches the event, but only if
    # the search itself looked beyond the square.
    t = {("sentinel-1-grd", 2022): every_month(2022, (-20, -40, -19.3, -39))}
    local = tmp_path / "local"
    local.mkdir()
    events = local / "events.csv"
    with events.open("w", newline="") as handle:
        w = csv_.writer(handle)
        w.writerow(["date_start", "latitude", "longitude", "best", "where_prec"])
        w.writerow(["2022-05-10", "-39.6", "-19.2", "10", "1"])
    out = local / "exposure"
    assert main(["exposure", "--events", str(events), "--from-year", "2022", "--to-year", "2022",
                 "--local", str(local), "--out", str(out), "--edge-km", "15", "--at", "point"],
                transport=FakeCatalogue(t), fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode(),
                today=date(2023, 1, 5)) == 0
    row = next(csv_.DictReader((out / "exposure.csv").open()))
    assert (row["weight_dark"], row["weight_dark_wide"]) == ("10", "0")


def test_exposure_at_point_judges_the_event_not_its_square_centre(tmp_path):
    import csv as csv_
    # Radar covers west of -19.64. The event at -19.65 is covered, but its square
    # (-19.75..-19.5) is centred at -19.625, outside the footprint.
    t = {("sentinel-1-grd", 2022): every_month(2022, (-20, -40, -19.64, -39))}
    local = tmp_path / "local"
    local.mkdir()
    events = local / "events.csv"
    with events.open("w", newline="") as handle:
        w = csv_.writer(handle)
        w.writerow(["date_start", "latitude", "longitude", "best", "where_prec"])
        w.writerow(["2022-02-10", "-39.6", "-19.65", "7", "1"])
    darks = []
    for at in ("square", "point"):
        out = local / f"exposure_{at}"
        assert main(["exposure", "--events", str(events), "--from-year", "2022", "--to-year", "2022",
                     "--local", str(local), "--out", str(out), "--at", at],
                    transport=FakeCatalogue(t), fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode(),
                    today=date(2023, 1, 5)) == 0
        darks.append(next(csv_.DictReader((out / "exposure.csv").open()))["weight_dark"])
        assert json.loads((out / "meta.json").read_text())["at"] == at
    assert darks == ["7", "0"]


def test_exposure_refuses_an_events_file_outside_local(tmp_path):
    events = tmp_path / "events.csv"
    events.write_text("date_start,latitude,longitude\n2022-01-01,0,0\n")
    (tmp_path / "local").mkdir()
    with pytest.raises(SystemExit):
        main(["exposure", "--events", str(events), "--local", str(tmp_path / "local"), "--out", str(tmp_path / "o")],
             transport=FakeCatalogue({}))


def test_chart_shades_the_dark_run_and_labels_its_edges(tmp_path):
    from gapwatch import chart
    points = [("2021 Q3", 0.01), ("2021 Q4", 0.006), ("2022 Q1", 0.25), ("2022 Q2", 0.24), ("2022 Q3", 0.03)]
    assert chart.dark_run(points, 0.10) == (2, 3)
    svg = chart.share_svg(points, title="T", subtitle="S", source="Src", band_note="One; Two")
    assert svg.startswith("<svg") and svg.count("<path") == 1
    assert "2021 Q4: under 1%" in svg and "2022 Q1: 25%" in svg and "2022 Q3: 3%" in svg
    assert ">One<" in svg and ">Two<" in svg


def test_a_footprint_across_the_date_line_covers_cells_on_both_sides():
    from shapely.geometry import box, shape
    from gapwatch import catalogue, coverage
    crossing = {"type": "Polygon", "coordinates": [[[179.0, -18.0], [-179.0, -18.0], [-179.0, -16.0],
                                                    [179.0, -16.0], [179.0, -18.0]]]}
    fixed = catalogue.split_at_date_line(crossing)
    assert shape(fixed).area == 4.0
    cells = [box(179.5, -17.25, 179.75, -17.0), box(-179.75, -17.25, -179.5, -17.0), box(0, 0, 0.25, 0.25)]
    items = [{"geometry": fixed, "pass": 1}]
    assert coverage.looks_per_cell(items, cells) == [1, 1, 0]
    plain = {"type": "Polygon", "coordinates": [[[10, 0], [11, 0], [11, 1], [10, 1], [10, 0]]]}
    assert catalogue.split_at_date_line(plain) is plain


def test_exposure_reads_a_plain_weight_column(tmp_path):
    from gapwatch import exposure
    local = tmp_path / "local"
    local.mkdir()
    events = local / "places.csv"
    events.write_text("date,latitude,longitude,weight\n2022-02-15,1,1,2500\n")
    read, note = exposure.read_events(events)
    assert note["weight_column"] == "weight" and read[0].weight == 2500


def test_asf_halves_a_window_the_gateway_keeps_failing():
    import urllib.error
    from urllib.parse import parse_qs, urlparse
    from gapwatch import catalogue
    asked = []
    def flaky(url):
        q = parse_qs(urlparse(url).query)
        start, end = q["start"][0][:10], q["end"][0][:10]
        asked.append((start, end))
        if (start, end) == ("2022-02-01", "2022-03-03"):
            raise urllib.error.HTTPError(url, 502, "Bad Gateway", {}, None)
        return b'{"features": []}'
    items, record = catalogue.search_asf((-20, -40, -19, -39), date(2022, 1, 1), date(2022, 4, 30), transport=flaky)
    assert ("2022-02-01", "2022-02-16") in asked and ("2022-02-17", "2022-03-03") in asked
    assert record["pages"] == 5

    def refused(url):
        raise urllib.error.HTTPError(url, 400, "Bad Request", {}, None)
    with pytest.raises(urllib.error.HTTPError):
        catalogue.search_asf((-20, -40, -19, -39), date(2022, 1, 1), date(2022, 1, 31), transport=refused)


def test_exposure_parts_split_whole_countries_and_cover_each_once():
    from gapwatch import exposure

    grouped = {"AAA": [1] * 10, "BBB": [1] * 6, "CCC": [1] * 5, "DDD": [1] * 1}
    parts = [exposure.countries_for_part(grouped, n, 2) for n in range(2)]
    assert sorted(parts[0] + parts[1]) == sorted(grouped)
    assert not set(parts[0]) & set(parts[1])
    assert parts == [["AAA", "DDD"], ["BBB", "CCC"]]
    import pytest
    with pytest.raises(ValueError):
        exposure.countries_for_part(grouped, 2, 2)


def test_asf_nisar_search_asks_for_nisar_products_not_sentinel_1():
    from datetime import date
    from urllib.parse import parse_qs, urlparse

    from gapwatch import catalogue

    asked = []

    def transport(url):
        asked.append(parse_qs(urlparse(url).query))
        return b'{"features": [{"properties": {"startTime": "2026-08-01T00:00:00Z", "platform": "NISAR", "pathNumber": 7}, "geometry": {"type": "Polygon", "coordinates": [[[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]]}}]}'

    items, _ = catalogue.search_asf((0, 0, 1, 1), date(2026, 8, 1), date(2026, 8, 10), transport=transport, mission="nisar")
    assert asked[0]["dataset"] == ["NISAR"] and asked[0]["processingLevel"] == ["GCOV"]
    assert "platform" not in asked[0] and "beamMode" not in asked[0]
    assert items[0]["platform"] == "nisar"
    catalogue.search_asf((0, 0, 1, 1), date(2026, 8, 1), date(2026, 8, 10), transport=transport)
    assert asked[1]["platform"] == ["SENTINEL-1"] and asked[1]["beamMode"] == ["IW"]


def test_land_mode_source_asks_the_catalogue_for_iw_scenes_only():
    from gapwatch import catalogue
    sent = []

    def transport(url, body):
        sent.append(json.loads(body))
        return json.dumps({"features": [], "links": []}).encode()

    catalogue.search(catalogue.RADAR_IW, (30, 10, 31, 11), date(2023, 1, 1), date(2023, 3, 31), transport=transport)
    catalogue.search(catalogue.RADAR, (30, 10, 31, 11), date(2023, 1, 1), date(2023, 3, 31), transport=transport)
    assert sent[0]["query"] == {"sar:instrument_mode": {"eq": "IW"}}
    assert "query" not in sent[1]
    assert catalogue.SOURCES["sentinel-1-iw"] is catalogue.RADAR_IW


def test_asf_refusal_says_why_without_numbers(capsys):
    import io
    import urllib.error
    from gapwatch import catalogue

    def refused(url):
        body = io.BytesIO(b'{"error": {"report": "Polygon POLYGON((51.2 43.6, 52 43.6)) is not valid"}}')
        raise urllib.error.HTTPError(url, 400, "Bad Request", {}, body)
    with pytest.raises(urllib.error.HTTPError):
        catalogue.search_asf((50, 43, 51, 44), date(2022, 1, 1), date(2022, 1, 31), transport=refused)
    said = capsys.readouterr().err
    assert "ASF refused a search with 400" in said and "not valid" in said
    assert not any(ch.isdigit() for ch in said.split("400", 1)[1])


def test_city_check_picks_by_name_or_by_size_and_ignores_a_blank_list():
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("city_check", Path(__file__).resolve().parents[1] / "scripts" / "city_check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    places = [{"properties": {"name": n, "adm0_a3": c, "pop_max": p}} for n, c, p in
              [("Alpha", "AAA", 10), ("Beta", "AAA", 30), ("Gamma", "BBB", 20)]]
    assert [p["properties"]["name"] for p in module.pick(places, [""], "AAA", 5)] == ["Beta", "Alpha"]
    assert [p["properties"]["name"] for p in module.pick(places, ["gamma"], "", 5)] == ["Gamma"]
    assert module.square(0.3, -0.1).bounds == (0.25, -0.25, 0.5, 0.0)
    cell = module.square(0.3, -0.1)
    over = {"type": "Polygon", "coordinates": [[[0, -1], [1, -1], [1, 1], [0, 1], [0, -1]]]}
    beside = {"type": "Polygon", "coordinates": [[[2, -1], [3, -1], [3, 1], [2, 1], [2, -1]]]}
    items = [{"day": "2022-01-02", "pass": ("2022-01-02", "sentinel-1a", 5), "geometry": over},
             {"day": "2022-01-02", "pass": ("2022-01-02", "sentinel-1a", 5), "geometry": over},
             {"day": "2022-01-03", "pass": ("2022-01-03", "sentinel-1a", 9), "geometry": beside}]
    assert module.passes_over(items, cell) == [("2022-01-02", "sentinel-1a", "5")]


def _city_check():
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("city_check", Path(__file__).resolve().parents[1] / "scripts" / "city_check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _named(path, x="10.1", y="-20.2"):
    path.write_text(f"# rounded places\nname,held_by,x_tenth,y_tenth,source\nTest Reef,AAA,{x},{y},a gazetteer\n")
    return path


def test_named_places_load_and_refuse_a_position_finer_than_a_tenth(tmp_path):
    module = _city_check()
    shipped = module.load_named(module.NAMED)
    assert "Antelope Reef" in [p["properties"]["name"] for p in shipped]
    place = module.load_named(_named(tmp_path / "ok.csv"))[0]
    assert place["geometry"]["coordinates"] == (10.1, -20.2) and place["properties"]["tenth"]
    with pytest.raises(ValueError, match="tenth of a degree"):
        module.load_named(_named(tmp_path / "fine.csv", x="10.12"))


def test_city_check_stops_on_a_name_it_does_not_know():
    module = _city_check()
    towns = [{"properties": {"name": "Alpha", "adm0_a3": "AAA", "pop_max": 1}}]
    named = [{"properties": {"name": "Test Reef", "adm0_a3": "BBB", "tenth": True}}]
    chosen = module.choose(towns, named, ["test reef", "ALPHA"], "", 5)
    assert [p["properties"]["name"] for p in chosen] == ["Test Reef", "Alpha"]
    assert [p["properties"]["name"] for p in module.choose(towns, named, [""], "AAA", 5)] == ["Alpha"]
    with pytest.raises(SystemExit, match="nowhere"):
        module.choose(towns, named, ["Alpha", "Nowhere"], "", 5)


def test_named_place_counts_any_touch_in_every_mode_and_prints_a_zero(tmp_path, capsys):
    from urllib.parse import parse_qs, urlparse
    module = _city_check()
    towns = tmp_path / "towns.geojson"
    towns.write_text(json.dumps({"features": []}))
    # Clips the west side of the square (10.05 to 10.15) without reaching its centre.
    clips = {"type": "Polygon", "coordinates": [[[9, -21], [10.07, -21], [10.07, -19], [9, -19], [9, -21]]]}
    asked = []

    def transport(url):
        query = parse_qs(urlparse(url).query)
        asked.append(query)
        hit = query["start"][0].startswith("2025-01")
        return json.dumps({"features": [{"geometry": clips, "properties": {
            "startTime": "2025-01-05T00:00:00Z", "platform": "Sentinel-1A", "pathNumber": 7}}] if hit else []}).encode()

    module.main([str(towns), "--named", str(_named(tmp_path / "n.csv")), "--names", "Test Reef",
                 "--archive", "asf-all", "--year", "2025,2026", "--passes"], transport=transport)
    out = capsys.readouterr().out
    assert "Test Reef,AAA,2025,asf-all,2025-01-05,sentinel-1a,7" in out
    assert "Test Reef,AAA,2025,asf-all,total,1," in out and "Test Reef,AAA,2026,asf-all,total,0," in out
    assert "10.1" not in out and "20.2" not in out  # never a position
    assert "beamMode" not in asked[0] and "GRD_MD" in asked[0]["processingLevel"][0]


def test_one_satellite_compare_needs_every_quarter_and_ranks_ties():
    import importlib.util
    from pathlib import Path

    spec = importlib.util.spec_from_file_location(
        "one_satellite", Path(__file__).resolve().parents[1] / "scripts" / "one_satellite.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    rows = {}
    for (y, q) in m.PERIODS["one_2016h1"] + m.PERIODS["two_2019_2021"] + m.PERIODS["one_2023"]:
        rows[("AAA", y, q)] = ("Testland", 0.5 if y in (2016, 2023) else 0.0, 0.25 if y == 2023 else 0.0)
    rows[("BBB", 2016, 1)] = ("Partland", 1.0, 1.0)  # incomplete: left out
    table = m.compare(rows, {"AAA": 100.0, "BBB": 50.0})
    assert [r["iso3"] for r in table] == ["AAA"]
    assert table[0]["one_2016h1"] == 0.5 and table[0]["two_2019_2021"] == 0.0
    assert table[0]["none_one_2016h1"] == 0.0 and table[0]["none_one_2023"] == 0.25
    assert m.spearman([1, 2, 3, 4], [10, 20, 30, 40]) == 1.0
    assert m.spearman([1, 1, 2], [2, 2, 1]) == -1.0


def test_weigh_quarters_means_and_land_share():
    from gapwatch import weigh
    assert weigh.quarters(2024, 3, 2025, 2) == [(2024, 3), (2024, 4), (2025, 1), (2025, 2)]
    rows = {("AAA", 2023, q): {"share_with_none": "0.5"} for q in (1, 2)}
    rows.update({("BBB", 2023, q): {"share_with_none": "0.0"} for q in (1, 2)})
    rows[("CCC", 2023, 1)] = {"share_with_none": "1.0"}  # incomplete: left out
    period = weigh.quarters(2023, 1, 2023, 2)
    assert weigh.country_mean(rows, "CCC", period, "share_with_none") is None
    share, land = weigh.land_share(rows, {"AAA": 300.0, "BBB": 100.0, "CCC": 1e6}, period, "share_with_none")
    assert share == 0.375 and land == 400.0


def _plan_kml(start, end, takes):
    marks = "".join(
        f"""<Placemark><ExtendedData>
        <Data name="SatelliteId"><value>{sat}</value></Data><Data name="DatatakeId"><value>{dt}</value></Data>
        <Data name="Mode"><value>{mode}</value></Data><Data name="OrbitRelative"><value>{orbit}</value></Data>
        <Data name="ObservationTimeStart"><value>{when}</value></Data></ExtendedData>
        <LinearRing><coordinates>{ring}</coordinates></LinearRing></Placemark>"""
        for sat, dt, mode, orbit, when, ring in takes)
    return (f'<?xml version="1.0" encoding="iso-8859-1"?><kml xmlns="http://www.opengis.net/kml/2.2"><Document>'
            f"<name>Planned from {start} to {end}</name><Folder>{marks}</Folder></Document></kml>").encode("iso-8859-1")


def test_plans_read_combine_and_count():
    from datetime import date

    from shapely.geometry import box

    from gapwatch import plans

    square = "0,0 2,0 2,2 0,2 0,0"
    left = "0,0 1,0 1,2 0,2"  # not closed: the reader closes it
    old = plans.read_plan(_plan_kml("2030-01-01T00:00:00", "2030-01-21T00:00:00", [
        ("S1X", "A1", "IW", "10", "2030-01-02T10:00:00", square),
        ("S1X", "A2", "IW", "11", "2030-01-12T10:00:00", square),   # dropped by the newer plan
        ("S1X", "A3", "WV", "12", "2030-01-03T10:00:00", square),   # wave mode: not imaging land
    ]))
    new = plans.read_plan(_plan_kml("2030-01-10T00:00:00", "2030-01-30T00:00:00", [
        ("S1X", "B1", "IW", "20", "2030-01-15T10:00:00", left),
    ]))
    assert old.satellite == "S1X" and len(old.datatakes) == 3
    kept = plans.combine([new, old])
    assert sorted(d["datatake"] for d in kept) == ["A1", "B1"]
    assert plans.covered_until([old, new])["S1X"].day == 30
    window = plans.in_window(kept, date(2030, 1, 10), date(2030, 1, 31))
    rows = plans.count_by_country(window, {"AAA": box(0, 0, 2, 2)}, cell=1.0)
    assert rows == [{"iso3": "AAA", "cells": 4, "share_with_none": 0.5, "share_below_minimum": 0.5,
                     "minimum": 1, "passes": 1}]


def _part(folder, part, rows, **meta):
    import json
    folder.mkdir()
    with (folder / "exposure.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=exposure.FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    base = {"archive": "planetary", "at": "point", "cell_degrees": 0.25, "minimum": 3, "events_file": "e.csv",
            "weight_column": "best", "years": [2021, 2022], "edge_km": 0.0, "part": part, "ran_at": "2026-12-17T00:00:00Z",
            "search_failed": [], "read": 10, "left_out_vague_location": 1, "left_out_unreadable": 0,
            "outside_every_outline": 2}
    base.update(meta)
    (folder / "meta.json").write_text(json.dumps(base))


def _row(iso3, year, events, dark, weight, weight_dark):
    return {"iso3": iso3, "year": year, "events": events, "events_dark": dark,
            "share_events_dark": round(dark / events, 3), "weight": weight, "weight_dark": weight_dark,
            "share_weight_dark": round(weight_dark / weight, 3) if weight else ""}


def test_exposure_merge_joins_parts_and_refuses_mixed_settings(tmp_path):
    _part(tmp_path / "p1", "1/2", [_row("AAA", 2021, 4, 1, 10, 5)])
    _part(tmp_path / "p2", "2/2", [_row("BBB", 2021, 6, 0, 0, 0)], search_failed=["CCC"])
    rows, meta = exposure.merge_parts([tmp_path / "p1", tmp_path / "p2"])
    assert [r["iso3"] for r in rows] == ["AAA", "BBB"]
    assert meta["countries"] == ["AAA", "BBB"] and meta["search_failed"] == ["CCC"]
    assert meta["parts"] == ["1/2", "2/2"] and meta["read"] == 10
    total = exposure.totals(rows)[0]
    assert (total["events"], total["events_dark"], total["weight"], total["weight_dark"]) == (10, 1, 10, 5)
    exposure.write(rows, meta, tmp_path / "out")
    assert "10.0%" in (tmp_path / "out" / "EXPOSURE.md").read_text()

    _part(tmp_path / "p3", "2/2", [_row("BBB", 2021, 6, 0, 0, 0)], minimum=1)
    with pytest.raises(ValueError, match="minimum"):
        exposure.merge_parts([tmp_path / "p1", tmp_path / "p3"])
    _part(tmp_path / "p4", "2/2", [_row("AAA", 2022, 6, 0, 0, 0)])
    with pytest.raises(ValueError, match="AAA"):
        exposure.merge_parts([tmp_path / "p1", tmp_path / "p4"])


def test_exposure_summary_says_how_events_were_judged(tmp_path):
    meta = {"cell_degrees": 0.25, "minimum": 3}
    rows = [_row("AAA", 2021, 4, 1, 10, 5)]
    point = exposure.write(rows, {**meta, "at": "point"}, tmp_path / "p").read_text()
    square = exposure.write(rows, {**meta, "at": "square"}, tmp_path / "s").read_text()
    assert "at the event's own position" in point
    assert "at the centre of the event's own 0.25 degree square" in square


def test_exposure_verdicts_stay_in_local_and_match_the_counts(tmp_path):
    t = {("sentinel-1-grd", 2022): every_month(2022, (-20, -40, -19.64, -39))}
    local = tmp_path / "local"
    local.mkdir()
    events = local / "events.csv"
    with events.open("w", newline="") as handle:
        w = csv.writer(handle)
        w.writerow(["date_start", "latitude", "longitude", "best", "where_prec"])
        w.writerow(["2022-02-10", "-39.6", "-19.65", "7", "1"])
        w.writerow(["2022-02-11", "-39.6", "-19.55", "5", "1"])
    kwargs = dict(transport=FakeCatalogue(t), today=date(2023, 1, 5),
                  fetch_boundaries=lambda url: json.dumps(__import__("conftest").ATLANTIC).encode())
    base = ["exposure", "--events", str(events), "--from-year", "2022", "--to-year", "2022",
            "--local", str(local), "--at", "point"]
    assert main(base + ["--out", str(local / "out"), "--verdicts", str(local / "v.csv")], **kwargs) == 0
    rows = list(csv.DictReader((local / "v.csv").open()))
    assert sorted((r["lon"], r["dark"]) for r in rows) == [("-19.55", "1"), ("-19.65", "0")]
    assert next(csv.DictReader((local / "out" / "exposure.csv").open()))["weight_dark"] == "5"
    with pytest.raises(SystemExit):
        main(base + ["--out", str(local / "out2"), "--verdicts", str(tmp_path / "v.csv")], **kwargs)
    with pytest.raises(SystemExit):
        main(base[:-2] + ["--out", str(local / "out3"), "--verdicts", str(local / "v2.csv")], **kwargs)


def test_exposure_finer_outlines_keep_an_event_the_coarse_outlines_drop(tmp_path):
    import csv as csv_
    # The coarse outline (110m) is the square -20..-19, -40..-39; the finer one (10m) also holds a
    # small island to its east, -18.6..-18.4. An event on the island is outside every coarse outline.
    from conftest import ATLANTIC
    fine = json.loads(json.dumps(ATLANTIC))
    island = [[[-18.6, -39.6], [-18.4, -39.6], [-18.4, -39.4], [-18.6, -39.4], [-18.6, -39.6]]]
    fine["features"][0]["geometry"] = {"type": "MultiPolygon",
                                       "coordinates": [fine["features"][0]["geometry"]["coordinates"], island]}
    served = []

    def fetch(url):
        served.append(url.rsplit("/", 1)[-1])
        return json.dumps(fine if "_10m_" in url else ATLANTIC).encode()

    t = {("sentinel-1-grd", 2022): every_month(2022, (-20, -40, -19, -39))}
    local = tmp_path / "local"
    local.mkdir()
    events = local / "events.csv"
    with events.open("w", newline="") as handle:
        w = csv_.writer(handle)
        w.writerow(["date_start", "latitude", "longitude", "best", "where_prec"])
        w.writerow(["2022-02-10", "-39.5", "-19.5", "1", "1"])   # mainland
        w.writerow(["2022-02-10", "-39.5", "-18.5", "4", "1"])   # island: only the fine outline holds it
    results = {}
    for scale in ("110m", "10m"):
        out = local / f"exposure_{scale}"
        assert main(["exposure", "--events", str(events), "--from-year", "2022", "--to-year", "2022",
                     "--local", str(local), "--out", str(out), "--outlines", scale],
                    transport=FakeCatalogue(t), fetch_boundaries=fetch, today=date(2023, 1, 5)) == 0
        results[scale] = (list(csv_.DictReader((out / "exposure.csv").open())), json.loads((out / "meta.json").read_text()))
    coarse, fine_run = results["110m"], results["10m"]
    assert coarse[1]["outside_every_outline"] == 1 and coarse[0][0]["events"] == "1"
    assert fine_run[1]["outside_every_outline"] == 0 and fine_run[1]["outlines"] == "10m"
    assert fine_run[0][0]["events"] == "2" and fine_run[0][0]["events_dark"] == "1"
    assert sorted(served) == ["ne_10m_admin_0_countries.geojson", "ne_110m_admin_0_countries.geojson"]
    with pytest.raises(ValueError):
        exposure.merge_parts([local / "exposure_110m", local / "exposure_10m"])


def test_area_share_weights_cells_by_their_land():
    from shapely.geometry import box as box_
    from hcommon.grid import cell_area_km2
    # A made-up country from 45 to 75 degrees north, one degree wide; only its southern
    # half is seen. Half its cells are dark, but they are the smaller, northern ones.
    country = box_(-30, 45, -29, 75)
    cells = [box_(-30, j, -29, j + 1) for j in range(45, 75)]
    counts = [5 if j < 60 else 0 for j in range(45, 75)]
    s = coverage.summarise(counts, minimum=3, weights=coverage.cell_weights(cells, country))
    assert s["share_below_minimum"] == 0.5
    north = sum(cell_area_km2(j, 1.0) for j in range(60, 75))
    assert s["area_share_below_minimum"] == round(north / (north + sum(cell_area_km2(j, 1.0) for j in range(45, 60))), 3)
    assert s["area_share_below_minimum"] < 0.4
    # a border cell counts only for the part inside the outline
    w = coverage.cell_weights([box_(-30, 0, -29, 1)], box_(-30, 0, -29.5, 1))
    assert w[0] == pytest.approx(cell_area_km2(0, 1.0) / 2)


def test_ledger_can_use_finer_outlines_for_small_islands(tmp_path):
    # 110m outlines hold only Alpha; 10m outlines also hold a small island, Gamma.
    fine = json.loads(json.dumps(__import__("conftest").ATLANTIC))
    fine["features"].append({"type": "Feature", "properties": {"ISO_A3": "CCC", "ADM0_A3": "CCC"},
                             "geometry": {"type": "Polygon", "coordinates": [[[-15, -40], [-14.9, -40], [-14.9, -39.9],
                                                                            [-15, -39.9], [-15, -40]]]}})
    asked = []

    def fetch(url):
        asked.append(url)
        return json.dumps(fine if "_10m_" in url else __import__("conftest").ATLANTIC).encode()

    wl = tmp_path / "wl.csv"
    wl.write_text("iso3,name,stake,stake_label,stake_source\nAAA,Alpha,0,test,test\nCCC,Gamma,0,test,test\n")
    t = {("sentinel-1-grd", 2021): every_month(2021, AAA) + every_month(2021, (-15.5, -40.5, -14.5, -39.5))}
    local = tmp_path / "local"
    for scale, expect in (("110m", {"AAA"}), ("10m", {"AAA", "CCC"})):
        out = local / scale
        code = main(["ledger", "--watchlist", str(wl), "--from-year", "2021", "--to-year", "2021",
                     "--outlines", scale, "--local", str(local), "--out", str(out)],
                    transport=FakeCatalogue(t), fetch_boundaries=fetch, today=date(2022, 1, 5))
        assert code == 0
        rows = list(__import__("csv").DictReader((out / "ledger.csv").open()))
        assert {r["iso3"] for r in rows} == expect
        assert json.loads((out / "provenance.json").read_text())["meta"]["outlines"] == scale
    assert any("_10m_" in url for url in asked)


def test_default_transport_retries_a_cut_off_read(monkeypatch):
    import http.client
    from gapwatch import catalogue
    calls = []

    class Response:
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self):
            calls.append(1)
            if len(calls) == 1:
                raise http.client.IncompleteRead(b"x", 10)
            return b"{}"

    monkeypatch.setattr(catalogue.urllib.request, "urlopen", lambda *a, **k: Response())
    monkeypatch.setattr(catalogue.time, "sleep", lambda s: None)
    assert catalogue.default_transport("https://example.org", b"{}") == b"{}"
    assert len(calls) == 2


def test_global_share_weights_countries_by_area(tmp_path):
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("global_share", Path(__file__).resolve().parents[1] / "scripts" / "global_share.py")
    gs = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gs)
    outlines = tmp_path / "outlines.geojson"
    outlines.write_text(json.dumps(__import__("conftest").ATLANTIC))
    led = tmp_path / "ledger.csv"
    led.write_text("iso3,year,quarter,share_below_minimum,area_share_below_minimum\n"
                   "AAA,2022,1,0.5,0.4\nBBB,2022,1,0.0,\n")
    rows = gs.rows([led], outlines, "share_below_minimum")
    assert rows[0]["countries"] == 2 and rows[0]["countries_at_least_25pct_dark"] == 1
    assert 0.24 < rows[0]["share_dark"] < 0.26  # two squares of about the same area
    # a country without the area column is left out of the area figure, not counted as zero
    rows = gs.rows([led], outlines, "area_share_below_minimum")
    assert rows[0]["countries"] == 1 and rows[0]["share_dark"] == 0.4


def test_ledger_passes_count_only_scenes_over_the_country_not_its_search_box():
    from shapely.geometry import Polygon
    from gapwatch import ledger
    from gapwatch.watchlist import Area
    # A triangle fills half its search box. The second scene lies in the empty corner:
    # the archive returns it for the box, but it never saw the country.
    triangle = Polygon([(0, 0), (4, 0), (0, 4)])
    t = {("sentinel-1-grd", 2021): [("2021-01-05", (0, 0, 1, 1)), ("2021-01-06", (3.5, 3.5, 4, 4))]}
    rows, _ = ledger.rows_for_area(Area("TRI", "Triangle", 0, "", ""), triangle, [2021], cell=1.0,
                                   transport=FakeCatalogue(t), today=date(2021, 4, 2))
    assert rows[0]["passes"] == 1


def _short_and_long_plans():
    from gapwatch import plans
    square = "0,0 2,0 2,2 0,2 0,0"
    long = plans.read_plan(_plan_kml("2030-01-01T17:00:00", "2030-01-21T20:00:00", [
        ("S1X", "L1", "IW", "10", "2030-01-03T10:00:00", square),
        ("S1X", "L2", "IW", "11", "2030-01-06T10:00:00", square),
        ("S1X", "L3", "IW", "12", "2030-01-15T10:00:00", square)]))
    short = plans.read_plan(_plan_kml("2030-01-05T17:00:00", "2030-01-08T20:00:00", [
        ("S1X", "S1", "IW", "20", "2030-01-06T11:00:00", square)]))
    return plans, long, short


def test_a_short_newer_plan_does_not_erase_the_rest_of_the_older_one():
    # ESA publishes some files that reach only a few days ahead (S1D, 9 Dec 2026).
    plans, long, short = _short_and_long_plans()
    assert sorted(d["datatake"] for d in plans.combine([long, short])) == ["L1", "L3", "S1"]


def test_plan_holes_names_days_no_file_covers():
    plans, long, short = _short_and_long_plans()
    assert plans.holes([long, short], date(2030, 1, 2), date(2030, 1, 21)) == {}
    before = plans.holes([long, short], date(2029, 12, 30), date(2030, 1, 10))
    assert before == {"S1X": [["2029-12-30T00:00:00", "2030-01-01T17:00:00"]]}
    after = plans.holes([short], date(2030, 1, 6), date(2030, 1, 10))
    assert after == {"S1X": [["2030-01-08T20:00:00", "2030-01-10T18:00:00"]]}
    past = plans.holes([long], date(2030, 2, 1), date(2030, 2, 2))
    assert past == {"S1X": [["2030-02-01T00:00:00", "2030-02-02T18:00:00"]]}


def test_a_cut_off_read_drops_one_area_not_the_run(tmp_path):
    import http.client
    calls, working = [], FakeCatalogue(ledger_table())

    def cut_off_once(url, body):  # what default_transport raises once its retries run out
        calls.append(url)
        if len(calls) == 1:
            raise http.client.IncompleteRead(b"")
        return working(url, body)
    out = run_ledger(tmp_path, "pc", transport=cut_off_once)
    assert json.loads((out / "provenance.json").read_text())["meta"]["search_failed"] == ["AAA"]


def test_one_satellite_says_which_countries_it_left_out(tmp_path, capsys):
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location(
        "one_satellite", Path(__file__).resolve().parents[1] / "scripts" / "one_satellite.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    quarters = [(2016, 1), (2016, 2)] + [(y, q) for y in (2019, 2020, 2021, 2023) for q in (1, 2, 3, 4)]
    lines = ["iso3,name,year,quarter,share_below_minimum,share_with_none"]
    lines += [f"AAA,A,{y},{q},{0.5 if y == 2023 else 0.1},0.0" for y, q in quarters]
    lines += [f"BBB,B,{y},{q},{0.5 if y == 2023 else 0.1},0.0" for y, q in quarters[1:]]
    (tmp_path / "ledger.csv").write_text("\n".join(lines) + "\n")
    outlines = json.loads(json.dumps(__import__("conftest").ATLANTIC))
    (tmp_path / "outlines.json").write_text(json.dumps(outlines))
    m.spearman = lambda x, y: 0.0  # one country has no ranking
    m.main(["--early", str(tmp_path / "ledger.csv"), "--later", str(tmp_path / "ledger.csv"),
            "--outlines", str(tmp_path / "outlines.json"), "--out", str(tmp_path / "o.csv")])
    assert "LEFT OUT, not every quarter present: BBB" in capsys.readouterr().out


def test_which_satellite_splits_dark_land_by_who_was_covering_it():
    import importlib.util
    from pathlib import Path
    from shapely.geometry import box
    spec = importlib.util.spec_from_file_location(
        "which_satellite", Path(__file__).resolve().parents[1] / "scripts" / "which_satellite.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    cells = [box(i, 0, i + 1, 1) for i in range(4)]

    def takes(platform, west, east):
        return [{"pass": (d, platform), "platform": platform,
                 "geometry": {"type": "Polygon", "coordinates": [[[west, 0], [east, 0], [east, 1], [west, 1], [west, 0]]]}}
                for d in range(3)]
    # 2021: 1A sees squares 0 and 1, 1B sees 2 and 3. Later 1A sees only square 0.
    got = m.compare(takes("sentinel-1a", 0, 2) + takes("sentinel-1b", 2, 4), takes("sentinel-1a", 0, 1),
                    cells, [1.0, 1.0, 1.0, 1.0])
    assert got == {"both_2021": 0.0, "a_alone_2021": 0.5, "dark_2023": 0.75, "dark_2023_only_b": 0.667, "lost_from_a": 0.5}


def test_a_country_with_two_codes_is_in_the_outlines_once(tmp_path):
    """MADE-UP outlines. The plan forecast once listed South Sudan as SSD and as SDS."""
    import json

    from gapwatch import boundaries

    shape = {"type": "Polygon", "coordinates": [[[0, 0], [1, 0], [1, 1], [0, 0]]]}
    body = json.dumps({"features": [{"properties": {"ISO_A3": "AAA", "ADM0_A3": "AAB"}, "geometry": shape}]}).encode()
    assert list(boundaries.load_countries(tmp_path / "c.json", fetch=lambda url: body)) == ["AAA"]


def test_default_transport_raises_the_network_error_itself_after_retries(monkeypatch):
    """The CLI catches URLError to note a failed part; a wrapped error would escape it."""
    import urllib.error
    from gapwatch import catalogue

    def always_502(*a, **k):
        raise urllib.error.HTTPError("https://example.org", 502, "Bad Gateway", {}, None)

    monkeypatch.setattr(catalogue.urllib.request, "urlopen", always_502)
    monkeypatch.setattr(catalogue.time, "sleep", lambda s: None)
    with pytest.raises(urllib.error.HTTPError):
        catalogue.default_transport("https://example.org", b"{}", retries=2)


def test_boundaries_refuse_an_unknown_scale_before_downloading(tmp_path):
    import pytest
    from gapwatch import boundaries

    calls = []
    with pytest.raises(ValueError):
        boundaries.load_countries(tmp_path / "c.json", fetch=calls.append, resolution="5m")
    assert calls == []
