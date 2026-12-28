"""The low and high counts for deaths with no exact place (made-up rows and shapes)."""

import importlib.util
import json
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
pytest.importorskip("shapely")

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "unplaced_bounds.py"
spec = importlib.util.spec_from_file_location("unplaced_bounds", SCRIPT)
ub = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ub)


def box(country, west):
    """A region one degree wide, on the equator."""

    ring = [[west, 0], [west + 1, 0], [west + 1, 1], [west, 1], [west, 0]]
    return {"type": "Feature", "properties": {"adm0_a3": country}, "geometry": {"type": "Polygon", "coordinates": [ring]}}


def event(place, lon, region="", sides="1", year=2023, country="Aland", deaths=10, qs=((2023, 1),)):
    return {"country": country, "region": region, "sides": sides, "place": place, "lon": lon, "lat": 0.5, "year": year,
            "quarters": list(qs), "deaths": deaths}


@pytest.fixture
def world(tmp_path):
    """Aland has regions West (0 to 1), Middle (1 to 2) and East (2 to 3). Only East is dark."""

    path = tmp_path / "regions.geojson"
    path.write_text(json.dumps({"features": [box("AAA", 0), box("AAA", 1), box("AAA", 2), box("BBB", 10)]}))
    outlines = ub.Outlines(path)
    events = [event(1, 0.5, "West"), event(1, 1.5, "Middle", sides="2"), event(2, 2.5, "East", sides="3")]
    for e in events:
        e["in"] = int(outlines.of([e["lon"]], [e["lat"]])[0])
    dark = np.zeros(576 * 1440, bool)
    dark[outlines.squares[2]] = True
    return ub.Areas(events, outlines), {(2023, 1): dark, (2023, 2): np.ones_like(dark)}


def test_an_event_touches_every_quarter_from_its_first_day_to_its_last():
    assert ub.quarters("2022-08-24 00:00:00.000", "2022-10-24") == [(2022, 3), (2022, 4)]
    assert ub.quarters("2022-12-31", "2023-01-01") == [(2022, 4), (2023, 1)]
    assert ub.quarters("2024-02-29", "2024-02-29") == [(2024, 1)]


def test_a_region_that_was_seen_is_certain_and_a_country_is_not(world):
    areas, dark = world
    assert ub.judge([event(4, 0.5, "West")], areas, dark, "wide") == [(0, 0, 0)]
    assert ub.judge([event(4, 2.5, "East")], areas, dark, "wide") == [(1, 1, 1)]
    low, middle, high = ub.judge([event(6, 1.5)], areas, dark, "wide")[0]
    assert (low, high) == (0, 1) and middle == pytest.approx(1 / 3)


def test_a_vague_place_is_the_whole_country_unless_we_assume_more(world):
    areas, dark = world
    vague = [event(5, 0.5, "West"), event(5, 0.5, sides="1"), event(6, 1.5, sides="3"), event(6, 1.5, sides="never seen")]
    assert [v[2] for v in ub.judge(vague, areas, dark, "wide")] == [1, 1, 1, 1]
    # A named region; the region where side 1 fought; the region where side 3 fought; nothing known.
    assert [(v[0], v[2]) for v in ub.judge(vague, areas, dark, "narrow")] == [(0, 0), (0, 0), (1, 1), (0, 1)]


def test_a_long_event_could_fall_in_any_quarter_it_touches(world):
    areas, dark = world
    long = event(4, 0.5, "West", qs=((2023, 1), (2023, 2)))
    assert ub.judge([long], areas, dark, "wide") == [(0, 0.5, 1)]


def test_a_death_at_sea_or_in_an_unknown_country_stays_open(world):
    areas, dark = world
    assert ub.judge([event(7, 0.5), event(6, 0.5, country="Nowhere")], areas, dark, "wide") == [(0, 0.5, 1)] * 2


def test_shares_add_the_deaths_with_a_place_to_those_without():
    known = {(area, str(y)): (100, 10) for area in ("World", "Sudan", "World without Sudan") for y in ub.YEARS}
    rows = ub.table([event(6, 1.5, deaths=300)], {"wide": [(0, 0.5, 1)]}, known)
    row = next(r for r in rows if (r["area"], r["period"]) == ("World", "2023"))
    assert (row["deaths_placed"], row["deaths_unplaced"], row["share_low"], row["share_high"]) == (100, 300, 0.025, 0.775)


def test_own_land_leaves_out_a_neighbours_region(world):
    areas, dark = world
    mine = [event(1, 0.5), event(1, 1.5), event(1, 2.5)]  # one stray Aland event in East
    theirs = [event(1, 2.5, country="Bland")] * 2 + [event(1, 10.5, country="Bland")] * 3
    events = mine + theirs
    for e in events:
        e["in"] = int(areas.outlines.of([e["lon"]], [e["lat"]])[0])
    areas = ub.Areas(events, areas.outlines)
    vague = [event(6, 0.5)]
    assert ub.judge(vague, areas, dark, "wide")[0][2] == 1
    assert ub.judge(vague, areas, dark, "wide, own land") == [(0, 0, 0)]


def test_the_narrow_answer_can_be_held_inside_the_country(world):
    areas, dark = world
    events = [event(1, 0.5), event(1, 10.5, country="Bland")]  # the same two sides also fought abroad
    for e in events:
        e["in"] = int(areas.outlines.of([e["lon"]], [e["lat"]])[0])
    areas = ub.Areas(events, areas.outlines)
    dark[(2023, 1)][:] = False
    dark[(2023, 1)][areas.outlines.squares[3]] = True
    assert ub.judge([event(6, 0.5)], areas, dark, "narrow")[0][2] == 1
    assert ub.judge([event(6, 0.5)], areas, dark, "narrow, own country") == [(0, 0, 0)]
