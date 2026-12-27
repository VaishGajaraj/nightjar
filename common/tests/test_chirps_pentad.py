from datetime import date

from hcommon.chirps_pentad import pentad_of, previous_pentad, url


def test_pentads_split_months_into_six():
    assert pentad_of(date(2024, 6, 1)) == (2024, 6, 1)
    assert pentad_of(date(2024, 6, 5)) == (2024, 6, 1)
    assert pentad_of(date(2024, 6, 6)) == (2024, 6, 2)
    assert pentad_of(date(2024, 6, 26)) == (2024, 6, 6)
    assert pentad_of(date(2024, 1, 31)) == (2024, 1, 6)


def test_previous_pentad_crosses_months_and_years():
    assert previous_pentad((2024, 6, 3)) == (2024, 6, 2)
    assert previous_pentad((2024, 3, 1)) == (2024, 2, 6)
    assert previous_pentad((2024, 1, 1)) == (2023, 12, 6)


def test_url_matches_the_server_layout():
    assert url((2021, 7, 4)).endswith("/pentads/africa/tifs/chirps-v3.0.2021.07.4.tif")


def test_download_uses_the_cache_and_names_files_like_the_server(tmp_path, monkeypatch):
    from hcommon import chirps_pentad, http

    asked = []

    def fake_fetch(u, **kwargs):
        asked.append(u)
        return b"tif bytes"

    monkeypatch.setattr(http, "fetch", fake_fetch)
    monkeypatch.setattr(chirps_pentad.time, "sleep", lambda s: None)
    first = chirps_pentad.download((2021, 7, 4), tmp_path)
    second = chirps_pentad.download((2021, 7, 4), tmp_path)
    assert first == second and first.endswith("chirps-v3.0.2021.07.4.tif")
    assert len(asked) == 1 and asked[0].endswith("chirps-v3.0.2021.07.4.tif")
