"""Checks that the counting code runs as described. The traces and tables here are
made-up values written for the test; no result in this repository comes from them."""
import gzip
import json

from coverage_ledger import join_dark, load_squares, quarter_of
from day_cells import parse


def test_quarter_of():
    assert quarter_of("2024-05-15") == "2024Q2"
    assert quarter_of("2026.11.15") == "2026Q4"
    assert quarter_of("2025-01-01") == "2025Q1"


def test_load_squares(tmp_path):
    p = tmp_path / "squares.csv"
    p.write_text("lat0,lon0,iso3,frac,area_km2\n0,0,AAA,0.75,9000\n0,0,BBB,0.25,3000\n1,0,AAA,1.0,12000\n")
    squares, land = load_squares(p)
    assert squares[(0, 0)] == [("AAA", 9000.0, 0.75), ("BBB", 3000.0, 0.25)]
    assert land == {"AAA": 21000.0, "BBB": 3000.0}


def test_join_dark_needs_both():
    a = [{"iso3": "AAA", "quarter": "2024Q1", "x": 0.5}, {"iso3": "BBB", "quarter": "2024Q1", "x": 0.5},
         {"iso3": "CCC", "quarter": "2024Q1", "x": 0.9}]
    b = [{"iso3": "AAA", "quarter": "2024Q1", "y": 0.3}, {"iso3": "BBB", "quarter": "2024Q1", "y": 0.1}]
    out = join_dark(a, b, lambda r: r["x"], lambda r: r["y"], threshold=0.25)
    assert [(r["iso3"], r["dark_both"]) for r in out] == [("AAA", 1), ("BBB", 0)]


def _trace(points):
    return gzip.compress(json.dumps({"timestamp": 0, "trace": points}).encode())


def test_parse_counts_ground_types_skips_adsc_and_ground_nic():
    nic_low = {"nic": 0}
    pts = [
        [0, 10.5, 20.5, 35000, 450, 90, 0, 0, nic_low, "adsb_icao"],
        [60, 10.5, 20.5, "ground", 0, 0, 0, 0, nic_low, "adsb_icao"],
        [120, 10.5, 20.5, 35000, 450, 90, 0, 0, None, "mlat"],
        [180, 30.5, 40.5, 35000, 450, 90, 0, 0, nic_low, "adsc"],
    ]
    out, types = parse(_trace(pts))
    assert types == {"adsb_icao": 2, "mlat": 1, "adsc": 1}
    assert (30, 40) not in out
    heard, unheard, aircraft, nic_n, nic_l = out[(10, 20)]
    assert heard == 1 and aircraft == 1
    assert nic_n == 1 and nic_l == 1  # the ground position's NIC is left out


def test_parse_infers_unheard_path():
    # Two airborne positions 30 minutes apart, about 3.7 degrees of longitude apart on
    # the equator: roughly 445 knots, so the path between them counts as flown.
    pts = [
        [0, 0.5, 10.1, 35000, 450, 90, 0, 0, None, "adsb_icao"],
        [1800, 0.5, 13.8, 35000, 450, 90, 0, 0, None, "adsb_icao"],
    ]
    out, _ = parse(_trace(pts))
    unheard_squares = {k for k, v in out.items() if v[1] > 0}
    assert {(0, 11), (0, 12)} <= unheard_squares


def test_self_blinding_entry_and_labels(tmp_path):
    import self_blinding as sb
    (tmp_path / "2024-01-15.csv").write_text(
        "lat0,lon0,heard,unheard,aircraft,nic_n,nic_low\n"
        "10,20,80,20,5,400,80\n"     # jammed (20% low), heard share 0.8
        "10,21,100,0,5,100,0\n"      # too few NIC positions: left out
        "10,22,30,10,5,300,15\n")    # 5% low: neither jammed nor clean, flown 40: left out
    (tmp_path / "2024-02-15.csv").write_text(
        "lat0,lon0,heard,unheard,aircraft,nic_n,nic_low\n"
        "10,20,100,0,5,500,5\n")     # clean (1% low), heard share 1.0
    days = sb.square_days(tmp_path)
    assert list(days) == [(10, 20)]
    assert sb.label(days[(10, 20)]) == [(True, 0.8), (False, 1.0)]


def test_self_blinding_ring_labels_from_neighbours(tmp_path):
    import self_blinding_ring as sr

    # Made-up counts for the test only: centre square (0, 0) has traffic but no judged
    # positions of its own; its ring carries them. Square (5, 5) has no ring at all.
    head = "lat0,lon0,heard,unheard,aircraft,nic_n,nic_low\n"
    rows = ["0,0,40,20,5,0,0", "1,0,10,0,2,150,30", "0,1,10,0,2,100,0",
            "5,5,60,0,5,500,0"]
    (tmp_path / "2025-01-15.csv").write_text(head + "\n".join(rows) + "\n")
    days = sr.ring_days(tmp_path)
    assert set(days) == {(0, 0)}  # the neighbours have too little traffic to enter
    day, heard, flown, low, own = days[(0, 0)][0]
    assert (heard, flown, own) == (40, 60, 0)
    assert abs(low - 30 / 250) < 1e-9
    assert sr.label(days[(0, 0)]) == [(True, 40 / 60)]


def test_day_gaps_credits_midpoint_and_counts_only_cruise_gaps():
    from day_gaps import parse_trace

    pts = [
        [0, 10.5, 20.5, 35000, 450, 90, 0, 0, None, "adsb_icao"],
        [20, 10.5, 20.55, 35000, 450, 90, 0, 0, None, "adsb_icao"],
        # 120 s later about 28 km on: a gap at about 450 knots
        [140, 10.5, 20.81, 35000, 450, 90, 0, 0, None, "adsb_icao"],
        # below cruise breaks the chain
        [160, 10.5, 20.86, 20000, 450, 90, 0, 0, None, "adsb_icao"],
        [180, 10.5, 20.91, 35000, 450, 90, 0, 0, None, "adsb_icao"],
        [200, 10.5, 20.96, 35000, 450, 90, 0, 0, None, "adsc"],
    ]
    out = parse_trace({"timestamp": 0, "trace": pts})
    assert out == {(10, 20): [140.0, 1]}


def test_jamming_gaps_units_need_an_hour_of_cruise(tmp_path):
    import jamming_gaps

    cells, gaps = tmp_path / "cells", tmp_path / "gaps"
    cells.mkdir()
    gaps.mkdir()
    head = "lat0,lon0,heard,unheard,aircraft,nic_n,nic_low\n"
    (cells / "d1.csv").write_text(head + "0,0,60,0,5,300,60\n")   # jammed
    (cells / "d2.csv").write_text(head + "0,0,60,0,5,300,3\n")    # clean
    (cells / "d3.csv").write_text(head + "0,0,60,0,5,300,15\n")   # in between: dropped
    (gaps / "d1.csv").write_text("lat0,lon0,cruise_s,gaps\n0,0,7200,4\n")
    (gaps / "d2.csv").write_text("lat0,lon0,cruise_s,gaps\n0,0,1800,0\n")  # under an hour
    (gaps / "d3.csv").write_text("lat0,lon0,cruise_s,gaps\n0,0,7200,9\n")
    u = jamming_gaps.units(cells, gaps)
    assert list(u) == [(0, 0)]
    assert [(j, s, n) for j, _, s, n in u[(0, 0)]] == [(True, 7200, 4)]
    assert abs(u[(0, 0)][0][1] - jamming_gaps.log2_rate(7200, 4)) < 1e-12


def test_release_urls_does_not_read_a_network_fault_as_a_missing_part(monkeypatch):
    # A split day whose second part times out once must still list both parts, and a fault
    # that lasts must stop the run instead of leaving a part out.
    import urllib.error

    import day_cells
    import pytest

    class Reply:
        headers = {"Content-Length": "100"}

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    faults = {"n": 1}

    def urlopen(req, timeout):
        url = req.full_url
        if "-prod-" in url and url.endswith(".tar.aa"):
            return Reply()
        if "-prod-" in url and url.endswith(".tar.ab"):
            if faults["n"] > 0:
                faults["n"] -= 1
                raise TimeoutError("slow")
            return Reply()
        raise urllib.error.HTTPError(url, 404, "not found", None, None)

    monkeypatch.setattr(day_cells.urllib.request, "urlopen", urlopen)
    if hasattr(day_cells, "time"):
        monkeypatch.setattr(day_cells.time, "sleep", lambda s: None)
    _, urls = day_cells.release_urls("2026.11.15")
    assert [u[-3:] for u in urls] == [".aa", ".ab"]
    faults["n"] = 99
    with pytest.raises(TimeoutError):
        day_cells.release_urls("2026.11.15")


def test_day_record_fingerprints_each_day(tmp_path):
    # Made-up counts, written for this test only.
    import hashlib

    from day_record import record
    (tmp_path / "cells").mkdir()
    text = "lat0,lon0,heard,unheard,aircraft,nic_n,nic_low\n1,2,5,3,2,10,1\n1,3,4,0,1,0,0\n"
    (tmp_path / "cells/2024-01-15.csv").write_text(text)
    (tmp_path / "cells/2024-01-15.json").write_text(json.dumps(
        {"release": "r", "files": ["a", "b"], "trace_files": 7, "position_types": {"adsb_icao": 9}}))
    row, = record(tmp_path)
    assert (row["heard_slots"], row["unheard_slots"], row["squares"], row["archive_files"]) == (9, 3, 2, 2)
    assert row["cells_sha256"] == hashlib.sha256(text.encode()).hexdigest()
    assert row["gap_counts_sha256"] == "" and row["satellite_relayed_positions"] == 0


def test_second_network_adds_cells_into_squares_and_shares_land():
    import second_network as sn

    lat, lon = sn.square_of([10.0, 9.9, -0.1, 90.0, 5.0], [20.0, 19.9, -0.1, 3.0, 180.0])
    assert list(zip(lat.tolist(), lon.tolist())) == [(10, 20), (9, 19), (-1, -1), (89, 3), (5, -180)]

    # Made-up squares and counts. AAA holds four squares of 100 km2; three sample days, so a
    # square needs 24 sightings or 7,200 seconds.
    squares = {(0, i): [("AAA", 100.0, 1.0)] for i in range(4)}
    adsb = {"2025Q1": {(0, 0): (30, 0), (0, 1): (5, 40), (0, 2): (0, 3)}}
    osky = {"2025Q1": {(0, 0): 7200.0, (0, 1): 7100.0, (0, 2): 90000.0, (0, 3): 60.0}}
    row, = sn.compare(squares, {"AAA": 400.0}, adsb, osky, {"2025Q1": {(0, 0): 1.0}}, {"2025Q1": 3}, {"2025Q1": 90},
                      {"AAA": "crisis"})
    assert (row["flown_km2"], row["adsblol_enough_km2"], row["opensky_enough_km2"], row["either_enough_km2"]) == (300, 100, 200, 200)
    assert (row["opensky_enough_1200_km2"], row["opensky_enough_4800_km2"]) == (300, 100)
    assert row["opensky_enough_all_days_km2"] == 0
    assert row["opensky_only_km2"] == 100  # OpenSky heard a plane where the first network saw none
