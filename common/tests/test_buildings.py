import gzip
import io

from hcommon.buildings import area_near, rows_from

# Made-up rows for the test only: two buildings near point a, one low-confidence, one far.
CSV = (
    "latitude,longitude,area_in_meters,confidence,geometry,full_plus_code\n"
    "10.0,20.0,50.0,0.9,POLY,X\n"
    "10.001,20.0,30.0,0.8,POLY,X\n"
    "10.0,20.001,99.0,0.5,POLY,X\n"
    "10.01,20.0,70.0,0.9,POLY,X\n"
)


def test_area_near_counts_only_close_confident_buildings():
    stream = io.BytesIO(gzip.compress(CSV.encode()))
    out = area_near({"a": (20.0, 10.0), "b": (21.0, 11.0)}, rows_from(stream), radius_m=200, min_confidence=0.7)
    assert out["a"] == {"area_m2": 80.0, "buildings": 2}
    assert out["b"] == {"area_m2": 0.0, "buildings": 0}


def test_radius_edge():
    stream = io.BytesIO(gzip.compress(CSV.encode()))
    # 0.001 degrees of latitude is about 111 m: inside 150 m, outside 100 m
    assert area_near({"a": (20.0, 10.0)}, rows_from(stream), radius_m=100)["a"]["buildings"] == 1


def test_points_in_different_map_squares_each_get_their_own_buildings():
    points = {"west": (-30.0, -40.0), "east": (-29.0, -40.0), "edge": (-29.99, -40.0)}
    rows = [{"latitude": "-40.0", "longitude": lon, "area_in_meters": "10", "confidence": "0.9"}
            for lon in ("-30.0005", "-29.9905", "-29.0005", "-28.5")]
    got = area_near(points, rows, radius_m=200)
    assert {k: v["buildings"] for k, v in got.items()} == {"west": 1, "east": 1, "edge": 1}
