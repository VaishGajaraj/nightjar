"""Tests run on the repository's own committed files; nothing here is made up except
the deliberately bad values that the checks must refuse."""

from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

import pytest

from hontology import actions as A
from hontology.graph import Graph, Links
from hontology.ingest import data_digest
from hontology.policy import decide
from hontology.queries import area_events, claim_context, readiness, search, source_impact
from hontology.schema import SchemaError, to_pg
from hontology.store import Refused

ROOT = Path(__file__).resolve().parents[2]
POST = "posts/drafts/02-the-war-europes-free-radar-didnt-see.md"


def act(g, name, **params):
    """Run an action in memory and return the graph with its edits."""
    return A.apply(g, A.run(name, {"date": date.today().isoformat(), **params}, g, ROOT))


def checked(g, fid):
    """The graph with a fresh passing rerun and reread of one finding, whatever the log holds today."""
    g = act(g, "verify_stats", finding=fid)
    g = act(g, "record_validation", finding=fid, method="citation_reread", result="pass", note="test")
    assert A.tier(g, fid) == "full" and A.publishable(g, fid) == []
    return g


def unchecked(g, fid):
    """The graph as if nobody had checked one finding yet, whatever the log holds today."""
    g = g.copy()
    gone = set(g.into("VALIDATES", fid))
    g.objects = {(t, k): p for (t, k), p in g.objects.items() if not (t == "Validation" and k in gone)}
    g.links = Links(link for link in g.links if not gone & set(link[1:]))
    assert A.tier(g, fid) is None and A.publishable(g, fid)
    return g


def test_ingest_builds_a_valid_graph_from_committed_files(g):
    assert g.validate() == []
    assert len(g.all("Finding")) == len(list((ROOT / "site/views").glob("*.json")))
    assert len(g.all("Event")) == 165  # 55 reported, 110 control windows in sudan_radar/data
    for (t, k), props in g.objects.items():
        assert not {"lat", "lon", "latitude", "longitude", "geometry", "coordinates"} & set(props)


def test_committed_log_replays_and_schema_file_is_current(store):
    assert store.check() == []
    assert (ROOT / "ontology/schema.pg").read_text(encoding="utf-8") == to_pg()


def test_schema_refuses_untyped_and_unsafe_writes():
    g = Graph()
    with pytest.raises(SchemaError):
        g.put("Area", {"id": "SDN", "level": "country", "name": "Sudan", "extra": "blob"})
    with pytest.raises(SchemaError):
        g.put("Area", {"id": "SDN", "level": "planet", "name": "Sudan"})
    with pytest.raises(ValueError):
        pair = ", ".join(["1.2345", "2.3456"])  # built at run time so no pair sits in the file
        g.put("Area", {"id": "SDN", "level": "country", "name": f"near {pair}"})
    with pytest.raises(SchemaError):
        g.put("Area", {"id": "SDN", "level": "country", "name": "Sudan", "lat": "13"})
    with pytest.raises(SchemaError):
        g.link("IN_AREA", "no-such-event", "SDN")


def test_policy():
    assert decide("agent", "verify_stats", "branch")[0]
    assert not decide("agent", "verify_stats", "main")[0]
    assert not decide("agent", "approve_post", "branch")[0]
    assert decide("owner", "approve_post", "branch")[0]
    assert not decide("agent", "merge", "main")[0]
    assert decide("reviewer", "merge", "main")[0]
    assert not decide("stranger", "verify_stats", "branch")[0]


def test_post_guardrail_needs_a_current_passing_check(store):
    g = unchecked(checked(store.main(), "radar-crisis"), "sudan-fire")
    with pytest.raises(A.PreconditionError):
        A.run("attach_claim_to_post", {"post": POST, "finding": "sudan-fire"}, g, ROOT)
    # radar-crisis passes in full until its wording changes after the check
    changed = g.copy()
    f = changed.objects[("Finding", "radar-crisis")]
    f["digest"] = "0000000000000000"
    assert "its text changed after the last passing check" in A.publishable(changed, "radar-crisis")


def test_checked_means_rerun_plus_cited_source(store):
    g = unchecked(checked(store.main(), "people-dark"), "sudan-fire")
    # people-dark failed its reread on 18 Dec (old city populations). Rewritten on 19 Dec from the
    # GHSL grid, its new text was rerun and reread: the failure was on the old text, so it no
    # longer counts, and the new checks decide
    assert any(v["result"] == "fail" and v["method"] == "citation_reread"
               for v in (g.get("Validation", vid) for vid in g.into("VALIDATES", "people-dark")))
    # the test checks are dated today, because a check older than the page's newest correction is void
    today = date.today().isoformat()
    # one kind alone counts, at the lower tier, only where the other is recorded as not possible
    edits = A.run("record_validation", {"finding": "sudan-fire", "date": today, "method": "citation_reread",
                                        "result": "pass", "note": "test"}, g, ROOT)
    one = A.apply(g, edits)
    assert A.tier(one, "sudan-fire") is None
    assert "no passing rerun of its figures, and none recorded as not possible" in A.publishable(one, "sudan-fire")
    edits = A.run("record_validation", {"finding": "sudan-fire", "date": today, "method": "rerun_from_source",
                                        "result": "not_possible", "note": "test"}, one, ROOT)
    assert A.tier(A.apply(one, edits), "sudan-fire") == "single"


def test_branch_stage_diff_merge(store):
    with pytest.raises(Refused):
        store.stage("t", "approve_post", {"post": POST}, "agent")
    store.stage("t", "link_preregistration",
                {"finding": "radar-crisis", "preregistration": "sudan_radar/docs/preregistration.md"}, "agent")
    assert store.diff("t")["links_added"] == ["TESTS: radar-crisis -> sudan_radar/docs/preregistration.md"]
    with pytest.raises(Refused):
        store.merge("t", "agent")
    assert store.merge("t", "reviewer") == 1
    assert "sudan_radar/docs/preregistration.md" in store.rebuild().out("TESTS", "radar-crisis")


def test_merge_refuses_when_main_changed_under_the_branch(store, monkeypatch):
    store.stage("t", "record_correction", {"finding": "radar-crisis", "date": "2026-12-18", "kind": "corrected",
                                           "text": "test wording", "doc": "gapwatch/VALIDATION.md"}, "agent")
    real = store.rebuild

    def moved():
        g = real()
        g.objects[("Finding", "radar-crisis")]["text"] += " (reworded)"
        return g

    monkeypatch.setattr(store, "rebuild", moved)
    with pytest.raises(Refused, match="changed on main"):
        store.merge("t", "reviewer")
    assert (store.branches / "t.jsonl").exists()  # nothing written


def test_queries_on_real_data(store):
    g = store.main()
    ctx = claim_context(g, "sudan-fire")
    # the folder's log is listed as an area check; which check is oldest changes whenever a log gets a new entry
    assert ctx["corrections"] and "area" in {v["scope"] for v in ctx["validations"]}
    assert "yale-hrl-2026-03-razing" in [s["id"] for s in ctx["sources"]]
    assert {r["finding"] for r in readiness(checked(g, "radar-crisis")) if not r["why_not"]} >= {"radar-crisis"}
    assert "radar-crisis" in source_impact(g, "mpc-sentinel-1-grd")["findings"]
    sdn = area_events(g, "SDN")
    assert sdn["events"] == {"burned": 55, "control": 110} and sdn["reported_without_a_control"] == []
    # the finding or one of its corrections comes first, and the finding itself is near the top
    hits = [r["id"] for r in search(g, "burned villages fire")]
    assert hits[0].split(":")[0] == "sudan-fire" and "sudan-fire" in hits[:3]
    json.dumps(ctx)


def test_a_later_failure_takes_checked_away(store):
    g = checked(store.main(), "conflict-dark")
    edits = A.run("record_validation", {"finding": "conflict-dark", "date": date.today().isoformat(), "method": "rerun_from_source",
                                        "result": "fail", "note": "test"}, g, ROOT)
    failed = A.apply(g, edits)
    assert A.tier(failed, "conflict-dark") is None
    assert "its latest rerun of its figures failed" in A.publishable(failed, "conflict-dark")
    # a pass on the same day after the failure restores it
    edits = A.run("record_validation", {"finding": "conflict-dark", "date": date.today().isoformat(), "method": "rerun_from_source",
                                        "result": "pass", "note": "test"}, failed, ROOT)
    assert A.tier(A.apply(failed, edits), "conflict-dark") == "full"


def test_figures_match_whole_numbers_only():
    assert A.figure_in("91%", "Sudan's worst quarter left 91% of its land dark.")
    assert not A.figure_in("1%", "Sudan's worst quarter left 91% of its land dark.")
    assert not A.figure_in("4", "41 villages")
    assert not A.figure_in("4", "4.5 million")
    assert A.figure_in("143", "NISAR made 143 passes.")
    assert A.figure_in("5.7%", "about 5.7%, ")
    # a signed figure must be recomputed with its sign
    assert not A.figure_in("0.020", "a change of -0.020")
    assert not A.figure_in("0.000", "a mean change of +0.000")
    assert A.figure_in("+0.000", "a mean change of +0.000")


def test_a_figure_listed_as_stat_and_check_counts_once():
    tile = {"label": "Matched", "dataset": "d", "where": {"m": "Yes"}, "col": "s", "agg": "count", "format": "int"}
    same = dict(tile, label="State-years that matched")
    other = dict(tile, where={"m": "No"})
    figs = A.figure_specs([tile, other], [same])
    # the duplicate stat is dropped and the check kept; a different filter is a different figure
    assert [(f["where"]["m"], kind) for f, kind in figs] == [("No", "stat"), ("Yes", "check")]
    # "agg": "first" is the default, and in_text says where to look, not what to compute
    plain = {"label": "FY2025", "dataset": "d", "col": "s"}
    assert len(A.figure_specs([dict(plain, agg="first")], [dict(plain, in_text="to {} in")])) == 1


def test_merge_rechecks_each_staged_role(store):
    store.stage("t", "link_preregistration",
                {"finding": "radar-crisis", "preregistration": "sudan_radar/docs/preregistration.md"}, "agent")
    path = store.branches / "t.jsonl"
    call = json.loads(path.read_text(encoding="utf-8"))
    call["role"] = "reviewer"  # a reviewer may merge but may not stage anything
    path.write_text(json.dumps(call) + "\n", encoding="utf-8")
    with pytest.raises(Refused, match="may not run"):
        store.merge("t", "owner")
    assert path.exists()


def test_a_source_table_counts_only_the_rows_a_finding_names(store):
    g = store.main()
    ids = [s["id"] for s in claim_context(g, "sudan-fire")["sources"]]
    assert "yale-hrl-2026-03-razing" in ids and "yale-hrl-2024-10-kutum" in ids
    assert "cir-2026-04-south-kordofan" not in ids
    assert "sudan-fire" not in source_impact(g, "cir-2026-04-south-kordofan")["findings"]


def test_a_stated_figure_the_data_no_longer_gives_fails_the_rerun(store):
    g = store.main()
    edits = A.run("verify_stats", {"finding": "geolocate", "date": "2026-12-19"}, g, ROOT)
    assert [e["props"]["result"] for e in edits if e["op"] == "put"] == ["pass"]
    # same data, but a text that no longer states the figures its checks recompute
    changed = g.copy()
    changed.objects[("Finding", "geolocate")]["text"] = "A clue search rarely places footage on its own."
    changed.objects[("Finding", "geolocate")]["caveats"] = []
    edits = A.run("verify_stats", {"finding": "geolocate", "date": "2026-12-19"}, changed, ROOT)
    put = [e["props"] for e in edits if e["op"] == "put"][0]
    n = len(json.loads((ROOT / "site/views/geolocate.json").read_text(encoding="utf-8"))["checks"])
    assert put["result"] == "fail" and f"{n} of the {n} it states do not" in put["note"]


# ------------------------------------------------- ways a finding could pass without being checked
def test_a_changed_dataset_makes_the_rerun_stale(store, tmp_path):
    view = json.loads((ROOT / "site/views/conflict-dark.json").read_text(encoding="utf-8"))
    for ds in view["datasets"]:
        dst = tmp_path / "repo" / ds["path"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes((ROOT / ds["path"]).read_bytes())
    repo = tmp_path / "repo"
    before = data_digest(repo, view)
    assert before == data_digest(ROOT, view)
    # one digit of one file, a caveat, or the rule that picks the figure
    first = repo / view["datasets"][0]["path"]
    first.write_text(first.read_text(encoding="utf-8").replace("0.057", "0.058"), encoding="utf-8")
    moved = data_digest(repo, view)
    assert len({before, moved, data_digest(ROOT, {**view, "caveats": view["caveats"][:-1]}),
                data_digest(ROOT, {**view, "checks": view["checks"][:-1]})}) == 4
    g = checked(store.main(), "conflict-dark")
    g.objects[("Finding", "conflict-dark")]["data_digest"] = moved
    assert A.tier(g, "conflict-dark") is None
    assert "its data, figure rules or caveats changed after the last passing rerun" in A.publishable(g, "conflict-dark")
    # a reread of the source is about the words, so it still stands; a new rerun is enough
    assert A.tier(act(g, "verify_stats", finding="conflict-dark"), "conflict-dark") == "full"


def test_a_rerun_that_does_not_say_which_data_it_read_no_longer_counts(store):
    g = checked(store.main(), "radar-crisis")
    for vid in g.into("VALIDATES", "radar-crisis"):
        g.objects[("Validation", vid)].pop("data_digest", None)
    assert A.tier(g, "radar-crisis") is None


def test_only_verify_stats_may_say_a_figure_was_recomputed(store):
    with pytest.raises(SchemaError):
        act(store.main(), "record_validation", finding="radar-crisis", method="recomputed_from_dataset", result="pass", note="trust me")


def test_a_check_dated_in_the_future_is_refused(store):
    g, tomorrow = store.main(), (date.today() + timedelta(days=1)).isoformat()
    for name, extra in (("record_validation", {"method": "citation_reread", "result": "pass", "note": "x"}),
                        ("verify_stats", {}), ("record_correction", {"kind": "corrected", "text": "x", "doc": "README.md"})):
        with pytest.raises(A.PreconditionError, match="future"):
            act(g, name, finding="radar-crisis", **{**extra, "date": tomorrow})


def test_a_correction_cancels_checks_made_earlier_the_same_day(store):
    g = checked(store.main(), "radar-crisis")
    g = act(g, "record_correction", finding="radar-crisis", kind="corrected", text="test", doc="gapwatch/VALIDATION.md")
    assert A.tier(g, "radar-crisis") is None
    assert all(v["stale"] for v in claim_context(g, "radar-crisis")["validations"] if v["scope"] == "finding")
    assert A.tier(checked(g, "radar-crisis"), "radar-crisis") == "full"


def test_a_retired_finding_stays_out_until_it_is_reworded(store):
    g = act(store.main(), "record_correction", finding="radar-crisis", kind="retired", text="test", doc="gapwatch/VALIDATION.md")
    g = act(g, "verify_stats", finding="radar-crisis")
    g = act(g, "record_validation", finding="radar-crisis", method="citation_reread", result="pass", note="test")
    assert A.publishable(g, "radar-crisis") == ["retired, and not reworded since"]
    g.objects[("Finding", "radar-crisis")]["digest"] = "0000000000000000"
    checked(g, "radar-crisis")


def test_a_figure_can_be_tied_to_its_words():
    text = "Sudan's fires fell 40% in 2025. Rain covered 40% of the land."
    assert A.find_figure("40%", text, "Rain covered {} of") == (text.rindex("40%"), text.rindex("40%") + 3)
    assert A.find_figure("40%", text, "Rain fell {} in") is None
    # the whole-figure rule holds inside a phrase too
    assert A.find_figure("0%", text, "covered 4{} of") is None
    with pytest.raises(A.PreconditionError):
        A.find_figure("40%", text, "no place for it")
    # without a phrase, two equal figures are matched to two different places
    first = A.find_figure("40%", text)
    assert A.find_figure("40%", text, used=[first]) != first


def test_a_figure_found_only_in_a_caveat_does_not_pass(store):
    g = store.main()
    f = g.objects[("Finding", "conflict-dark")]
    f["caveats"] = [f["text"], *f["caveats"]]  # every figure is still on the page, but not in the finding
    f["text"] = "Mostly not."
    after = act(g, "verify_stats", finding="conflict-dark")
    newest = max((after.get("Validation", v) for v in after.into("VALIDATES", "conflict-dark")
                  if after.get("Validation", v)["scope"] == "finding"), key=A._order)
    assert newest["result"] == "not_stated"


def test_the_note_lists_numbers_no_check_covers():
    text = "Since 2022, 5 of 36 countries lost Sentinel-1 cover in Q3, or 12.5% (2,048 squares, 2024.5 a year, 1984)."
    assert A.NUMBER.findall(text) == ["5", "36", "12.5%", "2,048", "2024.5"]


def test_recheck_stages_only_findings_whose_rerun_is_out_of_date(store):
    g = store.main()
    for fid in list(g.all("Finding")):
        if fid != "radar-crisis":
            g = act(g, "verify_stats", finding=fid)
    g.objects[("Finding", "radar-crisis")]["data_digest"] = "0000000000000000"
    store._main = g
    assert [fid for fid, _, _ in store.recheck("t", "agent")] == ["radar-crisis"]
    assert len(store.calls(store.branch_path("t"))) == 1


# ------------------------------------------------- the graph itself
def test_a_copy_of_the_graph_shares_nothing(g):
    twin = g.copy()
    twin.link("TESTS", "radar-crisis", "sudan_radar/docs/preregistration.md")
    twin.get("Finding", "radar-crisis")["caveats"].append("x")
    twin.get("Finding", "radar-crisis")["text"] = "x"
    assert ("TESTS", "radar-crisis", "sudan_radar/docs/preregistration.md") not in g.links
    assert "sudan_radar/docs/preregistration.md" not in g.out("TESTS", "radar-crisis")
    f = g.get("Finding", "radar-crisis")
    assert f["text"] != "x" and "x" not in f["caveats"]


def test_the_link_index_matches_a_plain_scan(g):
    names = {n for n, _, _ in g.links}
    for name in names:
        ends = [(s, t) for n, s, t in g.links if n == name]
        s0, t0 = min(ends)
        assert g.out(name, s0) == sorted(t for s, t in ends if s == s0)
        assert g.into(name, t0) == sorted(s for s, t in ends if t == t0)
    with pytest.raises(TypeError):
        g.links.discard(next(iter(g.links)))
