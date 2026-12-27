"""Made-up squares and footprints: a second camera can only shrink the blind share."""

import importlib.util
from pathlib import Path

from shapely.geometry import box, mapping

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "blind_second_camera.py"
spec = importlib.util.spec_from_file_location("blind_second_camera", SCRIPT)
camera = importlib.util.module_from_spec(spec)
spec.loader.exec_module(camera)


def looks(days, craft, shape):
    return [{"day": f"2023-04-{d:02d}", "pass": (f"2023-04-{d:02d}", craft), "geometry": mapping(shape)} for d in days]


def test_adding_and_swapping_a_camera():
    cells = [box(0, 0, 1, 1), box(1, 0, 2, 1)]
    both, left = box(-1, -1, 3, 2), box(-1, -1, 1, 2)
    row = camera.quarter_row(cells, [], looks([1, 2], "s2a", both), looks([3], "landsat-8", left), None, 3)
    assert (row["blind"], row["blind_landsat_added"], row["blind_landsat_instead"]) == (1.0, 0.5, 1.0)
    assert row["blind_google_list"] == ""


def test_googles_list_is_read_by_cloud_and_year(tmp_path):
    index = tmp_path / "g.csv"
    head = "PRODUCT_ID,SENSING_TIME,CLOUD_COVER,NORTH_LAT,SOUTH_LAT,WEST_LON,EAST_LON\n"
    index.write_text(head + "S2A_x,2023-05-01T10:00:00Z,12.5,1,0,0,1\nS2B_x,2023-05-02T10:00:00Z,80,1,0,0,1\n")
    found = camera.google_items(index)
    assert [i["pass"] for i in found[2023]] == [("2023-05-01", "s2a")]


def test_swapping_the_cloud_figure_alone_can_change_the_answer():
    path = SCRIPT.with_name("blind_cloud_figure.py")
    spec2 = importlib.util.spec_from_file_location("blind_cloud_figure", path)
    figure = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(figure)
    square, wide = box(0, 0, 1, 1), mapping(box(-1, -1, 2, 2))
    ours = {(f"2023-04-0{d}", "2a", "00AAA"): [(40.0, wide)] for d in (1, 2, 3)}
    theirs = {**{k: [(20.0, wide)] for k in ours}, ("2023-04-04", "2a", "00AAA"): [(50.0, wide)]}
    row = figure.compare(ours, theirs, [0], [square])
    assert (row["pictures_in_both"], row["only_google"], row["clear_microsoft"], row["clear_google"]) == (3, 1, 0, 3)
    assert (row["blind_as_published"], row["blind_with_googles_cloud_figure"]) == (1.0, 0.0)
