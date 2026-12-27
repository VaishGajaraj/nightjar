"""The public toolkit, run on the repository's own committed files."""

from __future__ import annotations

import csv
import json
from datetime import date
from pathlib import Path

import pytest

from hontology.public import Toolkit, parse_period
from hontology.actions import apply, run
from hontology.queries import readiness

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def _checked(_main):
    """Main plus one finding checked now, so these tests don't depend on what the log holds today."""
    g = _main
    for name, params in (("verify_stats", {}), ("record_validation", {"method": "citation_reread", "result": "pass", "note": "test"})):
        g = apply(g, run(name, {"finding": "radar-crisis", "date": date.today().isoformat(), **params}, g, ROOT))
    return g


@pytest.fixture(scope="module")
def kit(_checked):
    k = Toolkit(ROOT)
    k._graph = _checked
    return k


def test_only_full_tier_findings_are_public(kit):
    full = {r["finding"] for r in readiness(kit.graph) if r["tier"] == "full" and not r["why_not"]}
    assert set(kit.public_ids()) == full  # none of today's findings names a left-out place
    for f in kit.findings():
        assert f["sources"], f["id"]
        assert any(c["result"] == "pass" for c in f["checks"]), f["id"]


def test_leave_out_list_applies_to_every_row(kit):
    codes = {e["iso3"] for e in kit.left_out}
    rows = kit.coverage_rows()
    assert rows and not codes & {r["iso3"] for r in rows}
    with pytest.raises(KeyError):
        kit.coverage("PSE")


def test_coverage_answer_matches_the_ledger(kit):
    with open(ROOT / "gapwatch/ledger/ledger.csv", encoding="utf-8") as fh:
        row = next(r for r in csv.DictReader(fh) if r["iso3"] == "SDN" and r["year"] == "2024" and r["quarter"] == "1")
    got = kit.coverage("sudan", "2024Q1")
    assert got["sentinel1_share_under_3_passes"] == float(row["share_below_minimum"])
    assert got["sentinel1_dark"] is (float(row["share_below_minimum"]) >= 0.25)
    assert f"{round(100 * float(row['share_below_minimum']))}%" in got["answer"]
    assert got["source_files"][0]["path"] == "gapwatch/ledger/ledger.csv"


@pytest.mark.parametrize("text", ["2024 Q1", "2024Q1", "2024-Q1", "2024-1", "2024 q1"])
def test_periods(text):
    assert parse_period(text) == "2024 Q1"


def test_export_writes_country_files_without_positions(kit, tmp_path):
    written = kit.write(tmp_path)
    assert {"findings.json", "coverage.csv", "coverage.json", "countries.json"} <= set(written)
    codes = [c["iso3"] for c in json.loads((tmp_path / "countries.json").read_text())]
    assert all((tmp_path / "coverage" / f"{c}.json").exists() for c in codes)
    with open(tmp_path / "coverage.csv", encoding="utf-8") as fh:
        header = next(csv.reader(fh))
    assert not {"lat", "lon", "latitude", "longitude", "geometry"} & set(header)


def test_no_export_file_carries_a_left_out_place(kit, tmp_path):
    codes = {e["iso3"] for e in kit.left_out}
    shape = None  # the export copies shapes without reading them
    outlines = tmp_path / "outlines.json"
    outlines.write_text(json.dumps({"features": [{"properties": {"ISO_A3": c}, "geometry": shape} for c in sorted(codes | {"SDN"})]}))
    written = kit.write(tmp_path / "out", outlines)
    assert "coverage.geojson" in written
    for rel in written:
        text = (tmp_path / "out" / rel).read_text(encoding="utf-8")
        assert not codes & {rel.split("/")[-1].removesuffix(".json")}
        value = json.loads(text) if not rel.endswith(".csv") else text
        if isinstance(value, dict):
            value.pop("left_out", None)  # the one place that says what is missing
        plain = json.dumps(value)
        assert not kit._named.search(plain), rel
        assert not any(f'"{c}"' in plain or f"{c}," in plain for c in codes), rel


def test_a_finding_that_names_a_left_out_place_is_not_public(kit, _checked):
    fid = kit.public_ids()[0]
    for part, value in (("text", "It also covers Gaza."), ("title", "Israeli skies"), ("caveats", ["Not the West Bank."])):
        k = Toolkit(ROOT)
        k._graph = _checked.copy()
        k._graph.objects[("Finding", fid)][part] = value  # digests untouched, so the gate itself still passes it
        assert fid not in k.public_ids(), part


def test_the_checks_a_finding_is_exported_with_are_the_current_ones(kit, _checked):
    fid = kit.public_ids()[0]
    k = Toolkit(ROOT)
    edits = run("record_correction", {"finding": fid, "date": date.today().isoformat(), "kind": "corrected", "text": "t", "doc": "README.md"}, _checked, ROOT)
    k._graph = apply(_checked, edits)
    assert fid not in k.public_ids()


def test_added_countries_match_the_world_ledger(kit):
    with open(ROOT / "gapwatch/ledger/world/ledger.csv", encoding="utf-8") as fh:
        world = {(r["iso3"], f"{r['year']} Q{r['quarter']}"): r for r in csv.DictReader(l for l in fh if not l.startswith("#"))}
    added = [r for r in kit.coverage_rows() if r["iso3"] in kit.added]
    assert added and {r["ledger"] for r in added} == {"gapwatch/ledger/world/ledger.csv"}
    for r in added:
        w = world[(r["iso3"], r["period"])]
        assert r["sentinel1_share_under_3_passes"] == float(w["share_below_minimum"])
        assert not [k for k in r if k.endswith("_passes") and "median" not in k and "share" not in k]  # counts of the search box


def test_answer_says_yes_when_radar_was_watching_and_keeps_small_shares():
    """Same question and words as the site's lookup: "Yes" means free radar could see."""
    row = {"name": "Testland", "period": "2024 Q1", "sentinel1_dark": False,
           "sentinel1_share_under_3_passes": 0.003, "nisar_share_under_3_passes": None}
    text = Toolkit.sentence(row)
    assert text.startswith("Yes. Free Sentinel-1 radar could see Testland") and "0.3% of its land" in text
    dark = Toolkit.sentence(dict(row, sentinel1_dark=True, sentinel1_share_under_3_passes=0.6,
                                       nisar_share_under_3_passes=0.0))
    assert dark.startswith("Not well. Free Sentinel-1 radar was dark over Testland") and "60% of its land" in dark
    assert dark.endswith("NISAR left 0% of the land under 3.")
    js = (ROOT / "site/static/lookup.js").read_text(encoding="utf-8")
    assert '"Yes. Free Sentinel-1 radar could see "' in js and '"Not well. Free Sentinel-1 radar was dark over "' in js


def test_stretches_match_the_ledger_s_own_spell_table(kit):
    """The toolkit and gapwatch share one run rule (hcommon.runs); check the toolkit's
    stretches against the spell table gapwatch committed beside the crisis ledger, which
    the site's crisis page draws from."""
    with open(ROOT / "gapwatch/ledger/spells.csv", encoding="utf-8") as fh:
        want = {(r["iso3"], r["from"], r["to"], int(r["quarters"]), float(r["worst_share"]))
                for r in csv.DictReader(fh) if kit.allowed(r)}
    got = {(s["iso3"], s["from"], s["to"], s["quarters"], s["highest_share_of_land_under_3_pictures"])
           for s in kit.stretches()["stretches"] if s["iso3"] not in kit.added}
    assert got == want


def test_changes_mark_the_edges_of_every_stretch(kit):
    changes = kit.changes()["changes"]
    edges = {(c["iso3"], c["period"], c["change"]) for c in changes}
    for s in kit.stretches()["stretches"]:
        first = kit.coverage(s["iso3"])["quarters"][0]["period"]
        if s["from"] != first:
            assert (s["iso3"], s["from"], "started getting too few pictures") in edges
        if not s["ongoing"]:
            year, q = s["to"].split(" Q")
            after = f"{int(year) + int(q) // 4} Q{int(q) % 4 + 1}"
            assert (s["iso3"], after, "got enough pictures again") in edges
    assert len(edges) == len(changes)


def test_too_few_lists_only_countries_over_the_rule(kit):
    got = kit.too_few("2024 Q1")
    assert "25%" in got["rule"] and "fewer than 3" in got["rule"]
    assert got["places"] and all(r["share_of_land_under_3_pictures"] >= 0.25 for r in got["places"])
    assert {r["iso3"] for r in got["places"]} == {r["iso3"] for r in kit.coverage_rows()
                                                     if r["period"] == "2024 Q1" and r["sentinel1_dark"]}


def test_a_missing_quarter_is_listed_and_never_read_as_a_change():
    from hontology.public import Toolkit

    rows = [{"iso3": "AAA", "period": p} for p in ("2024 Q1", "2024 Q2", "2024 Q4")]
    assert Toolkit._missing(rows) == {"AAA": ["2024 Q3"]}


def test_new_commands_never_say_dark_or_saw_nothing(kit):
    text = json.dumps([kit.stretches(), kit.too_few("2024 Q1"), kit.changes(), kit.sea(),
                       kit.stretches(sea=True), kit.changes(sea=True)]).lower()
    for word in ("went dark", "came back", "stopped seeing", "saw nothing"):
        assert word not in text


def test_sea_stretches_match_the_sea_ledger_s_own_spell_table(kit):
    with open(ROOT / "gapwatch/ledger/sea/spells.csv", encoding="utf-8") as fh:
        want = {(r["iso3"], r["from"], r["to"], int(r["quarters"]), float(r["worst_share"]))
                for r in csv.DictReader(fh)}
    got = kit.stretches(sea=True)
    assert "sea squares" in got["rule"]
    assert {(s["iso3"], s["from"], s["to"], s["quarters"], s["highest_share_of_sea_squares_under_3_pictures"])
            for s in got["stretches"]} == want


def test_sea_zone_lookup_matches_the_ledger_and_keeps_the_comparison_zone_marked(kit):
    with open(ROOT / "gapwatch/ledger/sea/ledger.csv", encoding="utf-8") as fh:
        row = next(r for r in csv.DictReader(fh) if r["iso3"] == "Z-SCS" and r["year"] == "2024" and r["quarter"] == "1")
    got = kit.sea("South China Sea", "2024Q1")["quarters"]
    assert len(got) == 1 and got[0]["share_of_sea_squares_under_3_pictures"] == float(row["share_below_minimum"])
    north = [r for r in kit.sea_rows() if r["comparison_zone"]]
    assert north and not any(r["sentinel1_dark"] for r in north)  # the README: never counted
    assert len(kit.zones()) == len({r["iso3"] for r in kit.sea_rows()})
