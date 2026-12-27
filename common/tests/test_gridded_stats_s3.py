import math

import numpy as np

from hcommon import gridded, s3, stats

from fixtures.daily_files import cmorph_like, persiann_like


def _two_rows():
    values = np.zeros((2, 1440))
    values[1, 0] = 7.0   # second row, first column
    values[0, 1439] = -1  # missing
    return values


def test_read_daily_both_layouts_agree(tmp_path):
    box = gridded.Box(i0=-1, i1=1, j0=3, j1=5)
    p = tmp_path / "p.nc"
    persiann_like(p, _two_rows())  # rows: lat 1.125 (j=4), 0.875 (j=3)
    got = gridded.read_daily(p, "precipitation", box)
    assert got.shape == (2, 2)
    assert got[0, 1] == 7.0 and math.isnan(got[1, 0])

    c = tmp_path / "c.nc"
    flipped = _two_rows()[::-1].copy()  # south to north: lat 0.875 first... but stored rows start at 0.125
    cmorph_like(c, np.vstack([np.zeros((3, 1440)), flipped]))  # rows j=0..4
    got_c = gridded.read_daily(c, "cmorph", box)
    assert abs(got_c[0, 1] - 7.0) < 1e-5


def test_parse_listing():
    xml = (b'<ListBucketResult xmlns="http://s3.amazonaws.com/doc/2006-03-01/">'
           b'<IsTruncated>false</IsTruncated><Contents><Key>a/b.nc</Key><Size>12</Size><ETag>"0f3a"</ETag></Contents>'
           b"<CommonPrefixes><Prefix>a/c/</Prefix></CommonPrefixes></ListBucketResult>")
    parsed = s3.parse_listing(xml)
    assert parsed[0] == [{"key": "a/b.nc", "size": 12, "etag": "0f3a"}]
    assert "a/c/" in parsed[1]


def test_did_and_bootstrap():
    gap = {2000: 0.0, 2001: 0.0, 2003: 1.0, 2004: 1.0}
    assert stats.did(gap, [2000, 2001], [2003, 2004]) == 1.0
    est, lo, hi = stats.bootstrap_mean_did([(gap, [2000, 2001], [2003, 2004])], draws=200, seed=0)
    assert est == 1.0 and lo == hi == 1.0
    assert stats.gap_series({1: 2.0, 2: float("nan")}, {1: 0.5, 2: 1.0}) == {1: 1.5}
    assert stats.spearman([1, 2, 3, 4], [10, 20, 30, 40]) == 1.0
