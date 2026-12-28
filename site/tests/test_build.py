"""Checks for site/build.py.

The unit tests point the builder at a temporary folder holding small made-up tables, so
that each refusal can be tested on its own. Nothing here is published; the real pages
are checked by ``test_every_view_builds``, which reads only committed results.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

SITE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SITE))

import build  # noqa: E402

CONFIG = json.loads((SITE / "site.json").read_text(encoding="utf-8"))
CONFIG.update(repo_url="https://github.com/example/repo", commit="abc", built="2026-01-01")


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A folder with no .git, so the tracked-file check is skipped and stamps say uncommitted."""
    monkeypatch.setattr(build, "ROOT", tmp_path)
    (tmp_path / "doc.md").write_text("Share 40% across 3 areas.\n", encoding="utf-8")
    (tmp_path / "a.csv").write_text("iso3,quarter,share\nAAA,2024Q1,0.4\nBBB,2024Q1,0.02\n", encoding="utf-8")
    (tmp_path / "b.csv").write_text("iso3,quarter,share\nAAA,2024Q2,0.5\n", encoding="utf-8")
    return tmp_path


def view(**over) -> dict:
    base = {"id": "v", "tool": "t", "group": "G", "title": "A test view",
            "question": "How much?", "finding": {"text": "Share was 40%.", "label": "confirmed", "from": "doc.md"},
            "datasets": [{"id": "d", "path": "a.csv", "columns": ["iso3", "share"]}],
            "tables": [{"dataset": "d", "title": "Rows", "columns": [{"col": "iso3"}, {"col": "share", "format": "pct"}]}]}
    base.update(over)
    return base


def make(v: dict):
    return build.build_view(v, build.Names(), build.WorldMap(Path("/nonexistent"), enabled=False), CONFIG)


def test_every_view_builds():
    built = build.build(None)
    assert built, "no views found"
    for b in built:
        assert b.status == "live", f"{b.view['id']} is {b.status}"


def test_minimal_view_builds(repo):
    b = make(view())
    assert "A test view" in b.html and "Share was 40%." in b.html


def test_refuses_position_column(repo):
    (repo / "pos.csv").write_text("name,lat,lon\nx,1,2\n", encoding="utf-8")
    v = view(datasets=[{"id": "d", "path": "pos.csv", "columns": ["name", "lat"]}])
    with pytest.raises(build.ViewError, match="position"):
        make(v)


def test_refuses_coordinates_in_a_cell(repo):
    pair = f"{0.5:.4f}, {-30.0:.4f}"  # open Atlantic; written out at run time so no pair sits in the file
    (repo / "c.csv").write_text(f'name,note\nx,"seen at {pair}"\n', encoding="utf-8")
    v = view(datasets=[{"id": "d", "path": "c.csv", "columns": ["name", "note"]}])
    with pytest.raises(ValueError, match="coordinate"):
        make(v)


def test_refuses_made_up_cell(repo):
    (repo / "m.csv").write_text("name,note\nx,synthetic run\n", encoding="utf-8")
    v = view(datasets=[{"id": "d", "path": "m.csv", "columns": ["name", "note"]}])
    with pytest.raises(build.ViewError, match="made-up"):
        make(v)


def test_refuses_missing_label(repo):
    with pytest.raises(build.ViewError, match="label"):
        make(view(finding={"text": "Share was 40%.", "from": "doc.md"}))


def test_refuses_number_not_in_cited_docs(repo):
    with pytest.raises(build.ViewError, match="55"):
        make(view(finding={"text": "Share was 55%.", "label": "likely", "from": "doc.md"}))


def test_checks_short_finding_too(repo):
    finding = {"text": "Share was 40%.", "short": "Up to 70%.", "label": "likely", "from": "doc.md"}
    with pytest.raises(build.ViewError, match="70"):
        make(view(finding=finding))


def test_missing_file_gives_an_empty_state(repo):
    v = view(datasets=[{"id": "d", "path": "not-yet.csv", "columns": ["iso3"]}], tables=[],
             waiting_for="The run has not finished.")
    b = make(v)
    assert "No real data yet" in b.html and "The run has not finished." in b.html


def test_several_files_read_as_one_table(repo):
    spec = {"id": "d", "path": ["a.csv", "b.csv"], "columns": ["iso3", "quarter", "share"]}
    data = build.load_dataset(spec, build.Names(), {})
    assert len(data.rows) == 3 and len(data.stamps) == 2


def test_derive_one_minus_and_period(repo):
    spec = {"id": "d", "path": "a.csv", "columns": ["period", "unseen"],
            "derive": [{"op": "period", "out": "period", "from": "quarter"},
                       {"op": "one_minus", "out": "unseen", "column": "share"}]}
    data = build.load_dataset(spec, build.Names(), {})
    assert data.rows[0] == {"period": "2024 Q1", "unseen": 0.6}


def test_share_bins_match_the_script():
    script = (SITE / "static" / "site.js").read_text(encoding="utf-8")
    edges = ", ".join(f"{e:.2f}" for e in build.SHARE_EDGES)
    assert f"[{edges}]" in script


def test_view_ids_match_file_names():
    for path in (SITE / "views").glob("*.json"):
        assert json.loads(path.read_text(encoding="utf-8"))["id"] == path.stem


NOTICE = {"kind": "corrected", "date": "2026-01-02", "text": "Share was 40% before a check.", "from": "doc.md"}


def test_notice_shows_above_the_finding(repo):
    html = make(view(notices=[NOTICE])).html
    assert 'class="notice corrected"' in html and "2 Jan 2026" in html
    assert html.index('class="notice') < html.index('class="finding"')


def test_notice_marks_the_index_card(repo):
    b = make(view(notices=[NOTICE], group=CONFIG["groups"][0]))
    assert 'class="state corrected"' in build.index_page([b], CONFIG)


def test_front_page_links_each_topic_and_pages_say_their_topic(repo):
    group = CONFIG["groups"][0]
    b = make(view(group=group, tool="code_folder_name"))
    index = build.index_page([b], CONFIG)
    anchor = build.group_anchor(group)
    assert f'href="#{anchor}"' in index and f'id="{anchor}"' in index and "1 page<" in index
    # the topic, not the code folder's name, heads the page and its breadcrumb
    assert "code_folder_name" not in b.html and "code_folder_name" not in index
    assert f'index.html#{anchor}"' in b.html


def test_corrections_page_lists_every_notice_newest_first(repo):
    older = {**NOTICE, "date": "2026-01-01"}
    a = make(view(id="a", title="Page A", notices=[older]))
    b = make(view(id="b", title="Page B", notices=[NOTICE]))
    html = build.corrections_page([a, b], CONFIG)
    assert html.index("Page B") < html.index("Page A")  # 2 Jan before 1 Jan
    assert 'href="views/a.html"' in html and "1 Jan 2026" in html
    assert "No page has been corrected yet" in build.corrections_page([make(view())], CONFIG)


def test_group_anchor():
    assert build.group_anchor("US aid") == "g-us-aid"
    assert build.group_anchor("Tests against confirmed harm") == "g-tests-against-confirmed-harm"


def test_refuses_notice_with_bad_kind(repo):
    with pytest.raises(build.ViewError, match="kind"):
        make(view(notices=[{**NOTICE, "kind": "updated"}]))


def test_refuses_notice_without_a_record(repo):
    with pytest.raises(build.ViewError, match="from"):
        make(view(notices=[{k: val for k, val in NOTICE.items() if k != "from"}]))


def test_refuses_notice_number_not_in_its_record(repo):
    with pytest.raises(build.ViewError, match="not in the"):
        make(view(notices=[{**NOTICE, "text": "Share was 55% before a check."}]))


def test_full_file_linked_once_when_two_tables_read_it(repo):
    v = view(datasets=[{"id": "d", "path": "a.csv", "columns": ["iso3", "share"]},
                       {"id": "e", "path": "a.csv", "columns": ["iso3"]}])
    html = make(v).html
    assert html.count(">full file</a>") == 1 and "full file linked above" in html


def test_scroll_boxes_are_reachable_by_keyboard(repo):
    html = make(view()).html
    assert 'class="scroll">' not in html
    assert 'class="scroll" tabindex="0" role="region" aria-label="Rows, table"' in html


@pytest.fixture(scope="module")
def public_edition(tmp_path_factory):
    """The public edition, built once for the tests that read it, with the toolkit that gated it.
    Replaying the ontology's log takes most of the time, so the build uses the same toolkit."""
    kit = build.public_toolkit()
    out = tmp_path_factory.mktemp("public") / "out"
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(build, "public_toolkit", lambda: kit)
        built = build.build(out, use_map=False, public=True)
        left_behind = build.LEAVE_OUT
    return kit, built, out, left_behind


def test_public_edition_holds_only_gated_findings_and_leaves_rows_out(public_edition):
    kit, built, out, _ = public_edition
    gated = set(kit.public_ids())
    assert {b.view["id"] for b in built} == gated
    assert (out / "data.html").exists() and (out / "api" / "findings.json").exists()
    left_codes = {e["iso3"] for e in kit.left_out}
    for f in (out / "data").rglob("*.csv"):
        text = f.read_text(encoding="utf-8")
        assert not any(f"{c}," in text for c in left_codes), f
    findings = json.loads((out / "api" / "findings.json").read_text())["findings"]
    assert {f["id"] for f in findings} == gated


def test_whole_numbers_keep_their_zeros(repo):
    # doc.md says 3 areas; "30" must not pass as "3"
    with pytest.raises(build.ViewError, match="30"):
        make(view(finding={"text": "Share was 40% across 30 areas.", "label": "likely", "from": "doc.md"}))
    # but "40.0" may stand for the source's "40"
    make(view(finding={"text": "Share was 40.0%.", "label": "likely", "from": "doc.md"}))


def _commit(repo, when: str, *paths: str) -> None:
    import os
    import subprocess
    env = dict(os.environ, GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when, GIT_AUTHOR_NAME="t",
               GIT_AUTHOR_EMAIL="t@example.com", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.com")
    subprocess.run(["git", "add", *paths], cwd=repo, check=True, env=env)
    subprocess.run(["git", "commit", "-qm", "x"], cwd=repo, check=True, env=env)


@pytest.fixture
def git_repo(repo):
    import subprocess
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    (repo / "site" / "views").mkdir(parents=True)
    (repo / "site" / "views" / "v.json").write_text("{}", encoding="utf-8")
    _commit(repo, "2026-01-01T10:00:00Z", ".")
    return repo


def test_doc_changed_after_the_view_is_stale(git_repo):
    (git_repo / "doc.md").write_text("Share 40% across 3 areas, revised.\n", encoding="utf-8")
    _commit(git_repo, "2026-01-05T10:00:00Z", "doc.md")
    b = make(view())
    assert [d["path"] for d in b.stale] == ["doc.md"]
    assert 'class="stale"' in b.html and "5 Jan 2026" in b.html


def test_checked_after_the_change_clears_stale(git_repo):
    (git_repo / "doc.md").write_text("Share 40% across 3 areas, revised.\n", encoding="utf-8")
    _commit(git_repo, "2026-01-05T10:00:00Z", "doc.md")
    b = make(view(checked="2026-01-05"))
    assert b.stale == [] and "Page last checked against its sources 5 Jan 2026" in b.html
    assert make(view(checked="2026-01-04")).stale


def test_unchanged_doc_is_not_stale(git_repo):
    assert make(view()).stale == []


def test_refuses_bad_checked_date(repo):
    with pytest.raises(build.ViewError, match="checked"):
        make(view(checked="19 Dec"))


def test_public_build_does_not_leave_its_row_filter_behind(public_edition):
    assert public_edition[3] is None and build.GIT_ANSWERS is None


def test_stat_where_lists_rules_mean_and_grouped_ratio(repo):
    (repo / "c.csv").write_text("iso3,quarter,flown,seen\nAAA,2024Q1,100,10\nBBB,2024Q1,300,50\n"
                                "AAA,2024Q2,100,40\nBBB,2024Q2,100,0\n", encoding="utf-8")
    spec = {"id": "d", "path": "c.csv", "columns": ["iso3", "quarter", "flown", "seen"]}
    data = {"d": build.load_dataset(spec, build.Names(), {})}
    value = lambda **item: build.stat_value({"label": "x", "dataset": "d", "col": "seen", **item}, data)
    assert value(where={"quarter": ["2024Q1"]}, agg="sum") == 60
    assert value(where={"seen": {"gt": 5}}, agg="count") == 3
    assert value(agg="mean") == 25
    # area-weighted share per quarter: 60/400 = 0.15 and 40/200 = 0.2
    ratio = {"num": "seen", "den": "flown", "by": "quarter"}
    assert value(ratio=ratio, agg="min") == 0.15 and value(ratio=ratio, agg="max") == 0.2
    with pytest.raises(build.ViewError):
        value(ratio=ratio)
    with pytest.raises(build.ViewError):
        value(ratio=ratio, agg="sum")
    assert value(agg="median") == 25 and value(where={"seen": {"lt": 10}}, agg="count") == 1
    assert build.fmt(0.0003, "signed3") == "+0.000" and build.fmt(-0.25, "signed4") == "-0.2500"


def test_a_check_that_no_longer_computes_fails_the_build(repo):
    with pytest.raises(build.ViewError):
        make(view(checks=[{"label": "Share", "dataset": "d", "col": "share", "where": {"iso3": "ZZZ"}}]))


def test_aggregate_melt_and_change(repo):
    (repo / "m.csv").write_text("place,kind,before,after\nA,x,100,50\nA,y,,\nB,x,300,330\n", encoding="utf-8")
    spec = {"id": "d", "path": "m.csv", "aggregate": {"by": ["place"], "sum": ["before", "after"], "sort_desc": "before"},
            "then_derive": [{"op": "change", "out": "change", "from": "before", "to": "after"}],
            "columns": ["place", "before", "after", "change"]}
    rows = build.load_dataset(spec, build.Names(), {}).rows
    assert [r["place"] for r in rows] == ["B", "A"]
    assert rows[0]["change"] == 0.1 and rows[1]["change"] == -0.5
    long = {"id": "l", "path": "m.csv", "aggregate": {"by": ["kind"], "sum": ["before"]},
            "melt": {"keep": ["kind"], "columns": {"before": "Before"}, "name": "when", "value": "amount"},
            "columns": ["kind", "when", "amount"]}
    rows = build.load_dataset(long, build.Names(), {}).rows
    assert {(r["kind"], r["amount"]) for r in rows} == {("x", 400), ("y", None)}  # all missing stays missing


def test_unknown_derive_op_is_refused_even_with_no_rows(repo):
    (repo / "e.csv").write_text("a,b\n", encoding="utf-8")
    with pytest.raises(build.ViewError, match="unknown derive op"):
        build.load_dataset({"id": "d", "path": "e.csv", "derive": [{"op": "nope"}], "columns": []}, build.Names(), {})


def test_descending_table_sort_keeps_missing_rows_last(repo):
    (repo / "n.csv").write_text("iso3,share\nAAA,0.1\nBBB,\nCCC,0.9\n", encoding="utf-8")
    v = view(datasets=[{"id": "d", "path": "n.csv", "columns": ["iso3", "share"]}],
             tables=[{"dataset": "d", "title": "Rows", "sort": "-share", "columns": [{"col": "iso3"}, {"col": "share", "format": "pct"}]}])
    html = make(v).html
    assert html.index("CCC") < html.index("AAA") < html.index("BBB")


def test_money_format():
    assert build.fmt(3_877_000_000, "usd_m") == "$3,877M"
    assert build.fmt(-22_305, "usd_m") == "$0M" and build.fmt(240_000, "usd_m") == "under $1M"
    assert build.fmt(-0.4209, "change") == "-42%" and build.fmt(0.05, "change") == "+5%"


def test_row_labels_get_room_for_the_longest_name():
    assert build.label_width({}, ["Guam and Northern Marianas waters"], 150) >= 7 * 33
    assert build.label_width({}, ["Chad"], 150) == 150
    assert build.label_width({"label_width": 90}, ["Guam and Northern Marianas waters"], 150) == 90


def test_dataset_from_a_report_table(repo):
    (repo / "r.md").write_text("# R\n\n## The numbers\n\n| Set | Places | Flagged |\n|---|---:|---|\n"
                               "| North, burned | 41 | 23 (56%) |\n| North, shifted 5 km | 164 | 18 (11%) |\n", encoding="utf-8")
    spec = {"id": "d", "path": "r.md", "table": "The numbers",
            "derive": [{"op": "split", "column": "Set", "out": ["area", "kind"]},
                       {"op": "first_number", "out": "flagged", "column": "Flagged"},
                       {"op": "ratio", "out": "share", "num": "flagged", "den": "Places"}],
            "columns": ["area", "kind", "flagged", "share"]}
    rows = build.load_dataset(spec, build.Names(), {}).rows
    assert rows[0] == {"area": "North", "kind": "burned", "flagged": 23, "share": 0.561}
    with pytest.raises(build.ViewError, match="heading"):
        build.load_dataset({**spec, "table": "Missing"}, build.Names(), {})
    with pytest.raises(build.ViewError, match="table"):
        build.load_dataset({k: val for k, val in spec.items() if k != "table"}, build.Names(), {})


def test_json_table_keyed_by_name_and_fall_format(repo):
    (repo / "t.json").write_text('{"tests": {"a": {"n": 3}, "b": {"n": 5}}}', encoding="utf-8")
    spec = {"id": "d", "path": "t.json", "records": "tests", "columns": ["key", "n"]}
    data = build.load_dataset(spec, build.Names(), {})
    assert data.rows == [{"key": "a", "n": 3}, {"key": "b", "n": 5}]
    assert build.fmt(-0.396, "fall") == "40%" and build.fmt(0.12, "fall") == "-12%"


def test_bars_with_falls_draw_left_of_a_zero_line():
    """A change chart: falls extend left from zero, rises right, on one scale (made-up values)."""
    stamp = build.FileStamp("x.csv", "uncommitted", "", "")
    rows = [{"place": "A", "land": "Fields", "change": -0.2}, {"place": "A", "land": "Other", "change": 0.1}]
    data = build.Dataset("d", "x.csv", rows, ["place", "land", "change"], stamp)
    chart = {"type": "bars", "dataset": "d", "category": "place", "group": "land", "value": "change",
             "format": "points", "title": "T"}
    svg, _, table = build.chart_bars(chart, data)
    import re
    bars = re.findall(r'<rect class="bar s\d" x="([\d.]+)" y="[\d.]+" width="([\d.]+)"', svg)
    axis = float(re.search(r'<line class="axis" x1="([\d.]+)"', svg).group(1))
    (fall_x, fall_w), (rise_x, rise_w) = [(float(x), float(w)) for x, w in bars]
    assert abs(fall_x + fall_w - axis) < 0.2 and abs(rise_x - axis) < 0.2
    assert abs(fall_w - 2 * rise_w) < 0.5  # same scale both ways
    assert "-20 points" in svg and "+10 points" in svg
    assert [r[-1] for r in table] == ["-20 points", "+10 points"]


def test_points_format():
    assert build.fmt(0.27, "points") == "+27 points"
    assert build.fmt(-0.006, "points") == "-0.6 points"
    assert build.fmt(0.0, "points") == "0 points"


def test_pages_url_follows_the_repository_name():
    # after a rename the site address and the sample command follow the new name
    assert build.pages_url("VaishGajaraj/nightjar") == "https://vaishgajaraj.github.io/nightjar"
    assert build.pages_url("VaishGajaraj/humanitarian") == "https://vaishgajaraj.github.io/humanitarian"


# ---------------------------------------------------------------- added in the 23 December 2026 re-review

def _data(rows, columns):
    return build.Dataset("d", "x.csv", rows, columns, build.FileStamp("x.csv", "uncommitted", "", ""))


def test_nan_is_no_data_and_not_the_darkest_colour():
    assert build.to_number("nan") is None and build.to_number("inf") is None
    assert build.share_bin(build.to_number("nan")) is None


def test_a_quarter_with_no_rows_keeps_its_place_and_breaks_the_line():
    rows = [{"q": q, "v": v} for q, v in (("2022 Q3", 0.4), ("2022 Q4", 0.1), ("2023 Q2", 0.2), ("2023 Q3", 0.3))]
    html, _, table = build.chart_lines({"x": "q", "y": "v", "title": "T"}, _data(rows, ["q", "v"]), None)
    assert ["2023 Q1", "no data"] in table
    path = html.split('class="line s1" d="')[1].split('"')[0]
    assert path.count("M") == 2  # two strokes, none drawn across the empty quarter
    rows = [{"p": "A", **r} for r in rows]
    _, headers, _ = build.chart_heatmap({"row": "p", "col": "q", "value": "v", "title": "T"}, _data(rows, ["p", "q", "v"]))
    assert "2023 Q1" in headers


def test_a_point_between_two_gaps_still_shows():
    rows = [{"q": "2022 Q1", "v": 0.4}, {"q": "2022 Q2", "v": None}, {"q": "2022 Q3", "v": 0.1}]
    html, _, _ = build.chart_lines({"x": "q", "y": "v", "title": "T"}, _data(rows, ["q", "v"]), None)
    assert html.count("l0,0") == 2


def test_a_chart_refuses_two_rows_for_one_mark():
    rows = [{"c": "A", "v": 0.1}, {"c": "A", "v": 0.9}]
    with pytest.raises(build.ViewError, match="two rows"):
        build.chart_bars({"category": "c", "value": "v", "title": "T"}, _data(rows, ["c", "v"]))


def test_big_charts_scroll_on_a_phone_and_late_markers_stay_in_the_frame(repo):
    rows = [{"c": "A", "v": 0.1}]
    html, _, _ = build.chart_bars({"category": "c", "value": "v", "title": "T"}, _data(rows, ["c", "v"]))
    assert 'class="scroll"' in html and "min-width:" in html
    rows = [{"f": "P", "s": s, "y": y, "v": 1} for y in range(2000, 2011) for s in ("Long name", "Other name")]
    marks = _data([{"f": "P", "y": 2009}], ["f", "y"])
    chart = {"x": "y", "y": "v", "facet": "f", "series": "s", "title": "T", "format": "int",
             "marker_x": "y", "marker_match": "f", "marker_label": "took hold"}
    html, _, _ = build.chart_lines(chart, _data(rows, ["f", "s", "y", "v"]), marks)
    assert 'text-anchor="end">took hold' in html
    assert 'class="direct' not in html and "Long name" in html.split('class="legend"')[1]


def test_doc_changed_later_on_the_checked_day_is_stale(git_repo):
    """A check made in the morning says nothing about an edit made that evening."""
    v = view(checked="2026-01-05")
    (git_repo / "site" / "views" / "v.json").write_text(json.dumps(v), encoding="utf-8")
    _commit(git_repo, "2026-01-05T09:00:00Z", "site/views/v.json")
    assert make(v).stale == []
    (git_repo / "doc.md").write_text("Share 40% across 3 areas, revised.\n", encoding="utf-8")
    _commit(git_repo, "2026-01-05T18:00:00Z", "doc.md")
    assert [d["path"] for d in make(v).stale] == ["doc.md"]


def test_editing_a_view_without_rechecking_keeps_it_stale(git_repo):
    """A rename or a new caption is not a re-read of the sources; only a new checked day is."""
    v = view(checked="2026-01-05")
    path = git_repo / "site" / "views" / "v.json"
    path.write_text(json.dumps(v), encoding="utf-8")
    _commit(git_repo, "2026-01-05T09:00:00Z", "site/views/v.json")
    (git_repo / "doc.md").write_text("Share 40% across 3 areas, revised.\n", encoding="utf-8")
    _commit(git_repo, "2026-01-07T10:00:00Z", "doc.md")
    v["title"] = "A new title"
    path.write_text(json.dumps(v), encoding="utf-8")
    _commit(git_repo, "2026-01-08T10:00:00Z", "site/views/v.json")
    assert [d["path"] for d in make(v).stale] == ["doc.md"]
    v["checked"] = "2026-01-08"
    path.write_text(json.dumps(v), encoding="utf-8")
    _commit(git_repo, "2026-01-08T11:00:00Z", "site/views/v.json")
    assert make(v).stale == []


def test_a_checked_time_records_a_second_read_on_the_same_day(git_repo):
    """A day can't be moved forward twice in one day; a UTC time can."""
    v = view(checked="2026-01-05")
    path = git_repo / "site" / "views" / "v.json"
    path.write_text(json.dumps(v), encoding="utf-8")
    _commit(git_repo, "2026-01-05T09:00:00Z", "site/views/v.json")
    (git_repo / "doc.md").write_text("Share 40% across 3 areas, revised.\n", encoding="utf-8")
    _commit(git_repo, "2026-01-05T18:00:00Z", "doc.md")
    assert make(v).stale
    v["checked"] = "2026-01-05T19:30Z"
    b = make(v)
    assert b.stale == [] and "Page last checked against its sources 5 Jan 2026" in b.html
    v["checked"] = "2026-01-05T17:00Z"
    assert [d["path"] for d in make(v).stale] == ["doc.md"]
    with pytest.raises(build.ViewError, match="checked"):
        make(view(checked="2026-01-05 19:30"))
    with pytest.raises(build.ViewError, match="future"):
        make(view(checked="2999-01-01T00:00Z"))


def test_finding_numbers_must_be_in_the_document_it_is_from(repo):
    """A headline figure can't lean on a number that only a method note gives."""
    (repo / "method.md").write_text("We used 77 places.\n", encoding="utf-8")
    method = [{"path": "method.md", "text": "Method"}]
    with pytest.raises(build.ViewError, match="the document the finding is from"):
        make(view(finding={"text": "Share was 40% in 77 places.", "label": "confirmed", "from": "doc.md"},
                  method=method))
    # a caveat may still cite the method note
    make(view(caveats=["The method used 77 places."], method=method))


def test_a_doc_change_merged_after_the_check_is_stale_though_written_before(git_repo):
    """A branch commit keeps its own older date; it reached the page's branch at the merge."""
    import os
    import subprocess
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com",
               GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.com")
    run = lambda *a, when: subprocess.run(["git", *a], cwd=git_repo, check=True, capture_output=True,
                                          env=dict(env, GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when))
    main = subprocess.run(["git", "branch", "--show-current"], cwd=git_repo, capture_output=True, text=True).stdout.strip()
    run("checkout", "-q", "-b", "side", when="2026-01-05T08:00:00Z")
    (git_repo / "doc.md").write_text("Share 40% across 3 areas, revised.\n", encoding="utf-8")
    run("add", "doc.md", when="2026-01-05T08:00:00Z")
    run("commit", "-qm", "doc", when="2026-01-05T08:00:00Z")
    run("checkout", "-q", main, when="2026-01-05T08:00:00Z")
    v = view(checked="2026-01-05T09:00Z")
    (git_repo / "site" / "views" / "v.json").write_text(json.dumps(v), encoding="utf-8")
    run("add", ".", when="2026-01-05T09:00:00Z")
    run("commit", "-qm", "view", when="2026-01-05T09:00:00Z")
    run("merge", "-q", "--no-ff", "--no-edit", "side", when="2026-01-05T10:00:00Z")
    assert [d["path"] for d in make(v).stale] == ["doc.md"]


def test_a_shared_link_shows_the_finding(repo):
    """Chat apps show og:title and og:description; the preview gives the answer, not the question."""
    v = view(finding={"text": "Share was 40% in the long text.", "short": "Share was 40%.", "label": "confirmed",
                      "from": "doc.md"})
    html = make(v).html
    url = build.pages_url(CONFIG["repo"]) + "/views/v.html"
    assert f'<link rel="canonical" href="{url}">' in html
    assert '<meta property="og:title" content="A test view">' in html
    assert '<meta property="og:description" content="Share was 40%.">' in html
    assert '<meta name="description" content="How much?">' in html
    home = build.page("All findings", "", dict(CONFIG, built="2026-01-01", commit="abc1234"), path="index.html")
    assert f'<meta property="og:url" content="{build.pages_url(CONFIG["repo"])}/">' in home


def test_every_page_shows_its_evidence_chain_and_its_gaps(repo, monkeypatch):
    """Each file a page reads is traced to the code that wrote it and its source record,
    and a gap in that chain is shown on the page, not hidden."""
    (repo / "make.py").write_text("print('x')\n", encoding="utf-8")
    (repo / "prov.json").write_text("{}\n", encoding="utf-8")
    monkeypatch.setattr(build, "EVIDENCE", {"a.csv": {"made_by": ["make.py"], "record": "prov.json",
                                                     "rebuild": {"doc": "doc.md", "line": 1},
                                                     "gaps": ["The download date is not recorded."]}})
    html = make(view()).html
    chain = html.split("Evidence chain", 1)[1]
    assert "<code>make.py</code>" in chain and "<code>prov.json</code>" in chain and "doc.md#L1" in chain
    assert "The download date is not recorded." in chain and "Gaps found in this record: 1." in chain


def test_a_file_with_no_evidence_entry_says_so_and_fails_strict(repo, monkeypatch):
    monkeypatch.setattr(build, "EVIDENCE", {})
    b = make(view())
    assert b.untraced == ["a.csv"]
    assert "Not yet traced" in b.html.split("Evidence chain", 1)[1]


def test_evidence_entries_must_point_to_real_files(repo, monkeypatch):
    monkeypatch.setattr(build, "EVIDENCE", {"a.csv": {"made_by": ["gone.py"], "record": None, "rebuild": None, "gaps": []}})
    with pytest.raises(build.ViewError, match="gone.py"):
        make(view())


def test_a_stat_tile_says_where_its_number_is(repo):
    v = view(stats=[{"label": "Share", "dataset": "d", "col": "share", "agg": "max", "format": "pct"}])
    tile = make(v).html.split('class="stat-source"', 1)[1].split("</p>", 1)[0]
    assert "<code>a.csv</code>" in tile and "the largest value in column <code>share</code>" in tile


def test_the_real_evidence_registry_points_to_committed_files():
    for rel, entry in build.evidence_registry().items():
        refs = [rel] + entry["made_by"] + [r for r in (entry["record"], (entry["rebuild"] or {}).get("doc")) if r]
        for ref in refs:
            assert (build.ROOT / ref).exists(), f"{rel}: {ref}"
        if not entry["made_by"] and not entry.get("by_hand"):
            assert entry["gaps"], f"{rel}: no code recorded, so a gap must say so"


def test_scope_and_legend_numbers_are_checked_too(repo):
    finding = {"text": "Share was 40%.", "label": "likely", "from": "doc.md", "scope": "for 77 places"}
    with pytest.raises(build.ViewError, match="77"):
        make(view(finding=finding))


def test_every_group_a_page_names_is_on_the_front_page(monkeypatch):
    monkeypatch.setattr(build, "load_views", lambda only=None: [view(group="No such topic")])
    with pytest.raises(build.ViewError, match="No such topic"):
        build.build(None)


def test_refuses_to_delete_a_folder_it_did_not_build(tmp_path):
    keep = tmp_path / "notes"
    keep.mkdir()
    (keep / "mine.txt").write_text("keep", encoding="utf-8")
    with pytest.raises(build.ViewError, match="not an earlier build"):
        build.build(keep, use_map=False, only=["nisar"])
    assert (keep / "mine.txt").exists()
    build.build(tmp_path / "site", use_map=False, only=["nisar"])
    build.build(tmp_path / "site", use_map=False, only=["nisar"])  # an earlier build is replaced


def test_corrections_feed_is_valid_atom_with_one_stable_entry_per_notice(tmp_path):
    import xml.etree.ElementTree as ET
    out = tmp_path / "site"
    build.build(out, use_map=False)
    feed = ET.fromstring((out / "corrections.xml").read_text(encoding="utf-8"))
    ns = {"a": "http://www.w3.org/2005/Atom"}
    entries = feed.findall("a:entry", ns)
    page = (out / "corrections.html").read_text(encoding="utf-8")
    assert len(entries) == page.count('<li class="notice ')
    ids = [e.find("a:id", ns).text for e in entries]
    assert len(set(ids)) == len(ids)
    days = [e.find("a:updated", ns).text for e in entries]
    assert days == sorted(days, reverse=True)
    assert all(e.find("a:link", ns).get("href").startswith("https://") for e in entries)
    assert 'type="application/atom+xml"' in (out / "index.html").read_text(encoding="utf-8")


def _node(script: str) -> str:
    import shutil
    import subprocess
    if shutil.which("node") is None:
        pytest.skip("needs node")
    return subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout.strip()


def test_map_script_formats_shares_exactly_like_the_builder():
    """The slider rewrites each tooltip, so both must round the same way (52.5% -> 52%)."""
    source = (SITE / "static" / "site.js").read_text(encoding="utf-8")
    start = source.index("  function whole(")
    body = source[start:source.index("  Array.prototype", start)]
    # every 0.1% and, below 10%, every 0.001%: exact ties such as 2.25% round to even in both
    values = [n / 1000 for n in range(0, 1001)] + [n / 100000 for n in range(0, 10001)]
    for kind in ("pct", "pct1", "share"):
        out = _node(f"{body}; console.log(JSON.stringify({json.dumps(values)}.map(v => fmt(v, '{kind}'))))")
        assert json.loads(out) == [build.fmt(v, kind) for v in values]


def test_a_small_share_keeps_its_first_decimal_in_tables_and_never_reads_as_zero():
    assert build.as_shown(0.029, "pct") == "2.9%"   # a table beside text that says 2.9% said 3%
    assert build.as_shown(0.03, "pct") == "3%" and build.as_shown(0.0004, "pct") == "under 0.1%"
    assert build.as_shown(0, "pct") == "0%" and build.as_shown(0.42, "pct") == "42%"
    assert build.fmt(0.029, "pct") == "3%"  # claims are still checked with their own rounding


def test_lookup_writes_a_share_exactly_like_the_pages():
    source = (SITE / "static" / "lookup.js").read_text(encoding="utf-8")
    start = source.index("  function pct(")
    body = source[start:source.index("  // The page asks", start)]
    values = [n / 1000 for n in range(0, 1001)] + [n / 100000 for n in range(0, 10001)]
    out = _node(f"{body}; console.log(JSON.stringify({json.dumps(values)}.map(pct)))")
    assert json.loads(out) == [build.fmt(v, "share") for v in values]


def test_lookup_never_says_zero_for_a_small_share_or_a_missing_one():
    source = (SITE / "static" / "lookup.js").read_text(encoding="utf-8")
    start = source.index("  function pct(")
    body = source[start:source.index("  function load(", start)]
    row = {"name": "X", "period": "2024 Q1", "sentinel1_dark": False, "nisar_share_under_3_passes": None}
    rows = [{**row, "sentinel1_share_under_3_passes": s} for s in (0.003, 0, None)]
    small, zero, none = json.loads(_node(f"{body}; console.log(JSON.stringify({json.dumps(rows)}.map(sentence)))"))
    assert "0.3% of its land" in small and " 0% of its land" in zero and none.startswith("No number")


@pytest.mark.parametrize("where, item", [
    ("datasets", {"id": "d", "path": "a.csv", "columns": ["iso3", "share"], "filters": []}),
    ("charts", {"type": "bars", "dataset": "d", "title": "T", "category": "iso3", "value": "share", "captoin": "x"}),
])
def test_a_key_the_builder_does_not_know_is_refused(repo, where, item):
    with pytest.raises(build.ViewError, match="does not know"):
        make(view(**{where: [item]}))


def test_rows_keeps_the_named_rows_and_refuses_an_unknown_one(repo):
    spec = {"id": "d", "path": "a.csv", "columns": ["iso3"], "rows": ["BBB"]}
    assert build.load_dataset(spec, build.Names(), {}).rows == [{"iso3": "BBB"}]
    with pytest.raises(build.ViewError, match="ZZZ"):
        build.load_dataset({**spec, "rows": ["ZZZ"]}, build.Names(), {})


def test_the_fire_page_lists_only_the_reports_its_villages_come_from():
    """It once listed four: only the ontology read the view's "rows", the builder skipped it."""
    spec = next(d for v in build.load_views(["sudan-fire"]) for d in v["datasets"] if d["id"] == "sources")
    assert len(build.load_dataset(spec, build.Names(), {}).rows) == 2


def test_public_figures_cover_every_row_the_text_covers(repo, monkeypatch):
    """The public edition once worked out its tiles after dropping left-out places, so a
    median in a tile (0.7%) disagreed with the same median in the text (2%)."""
    monkeypatch.setattr(build, "LEAVE_OUT", lambda row: row.get("iso3") == "BBB")
    count = {"label": "Areas", "dataset": "d", "col": "iso3", "agg": "count", "format": "int"}
    b = make(view(stats=[count]))
    assert '<p class="stat-value">2</p>' in b.html and "BBB" not in b.html
    assert build.LEAVE_OUT is not None
    with pytest.raises(build.ViewError, match="leaves out"):
        make(view(stats=[{**count, "where": {"iso3": "BBB"}}]))


def test_site_terms_link_once_to_their_definition_and_never_inside_a_link():
    terms = [{"id": "dark", "match": ["dark"], "means": "Few passes."},
             {"id": "s1b", "match": ["Sentinel-1B"], "means": "A satellite."}]
    out = build.link_terms('Dark, then dark again after Sentinel-1B. <a href="x">dark</a> darkness', terms, "h.html")
    assert out.count('href="h.html#t-dark"') == 1 and out.startswith('<a class="term" href="h.html#t-dark"')
    assert 'href="h.html#t-s1b"' in out and '<a href="x">dark</a>' in out and out.endswith(" darkness")


def test_every_site_term_with_a_source_points_to_a_committed_file():
    for t in json.loads((build.SITE / "site.json").read_text(encoding="utf-8"))["terms"]:
        assert t["means"].strip()
        if t.get("from"):
            assert (build.ROOT / t["from"]).exists(), t["from"]


def test_a_long_page_lists_its_charts_and_record_sections(repo):
    html = make(view()).html
    nav = html.split('class="on-page"', 1)[1].split("</nav>", 1)[0]
    assert 'href="#v-table-1-fig">Rows<' in nav
    assert 'href="#evidence-h"' in nav and 'href="#cite-h"' in nav


def test_a_chart_notice_is_shown_and_its_numbers_come_from_the_finding_document(repo):
    chart = {"type": "bars", "dataset": "d", "title": "Shares", "notice": "Share was 40%.",
             "category": "iso3", "value": "share"}
    html = make(view(charts=[chart])).html
    assert "What to notice:</strong> Share was 40%." in html
    chart["notice"] = "Share was 99%."
    with pytest.raises(build.ViewError, match="notice above"):
        make(view(charts=[chart]))


def test_a_shared_link_shows_a_picture_only_when_the_pictures_are_made(repo):
    with_pictures = dict(CONFIG, og=True)
    html = build.build_view(view(), build.Names(), build.WorldMap(Path("/nonexistent"), enabled=False), with_pictures).html
    assert '/og/v.png">' in html and 'summary_large_image' in html
    assert "og:image" not in make(view()).html  # no picture made, so no tag pointing at one


def test_the_preview_picture_holds_the_title_and_answer(tmp_path):
    pytest.importorskip("PIL")
    from PIL import Image
    maker = build.og_maker()
    out = tmp_path / "og" / "v.png"
    maker(out, site="Nightjar", title="A title " * 12, text="An answer " * 40, label="likely", as_of="1 Jan 2026")
    with Image.open(out) as img:
        assert img.size == (1200, 630)


def test_map_regions_are_boxes_inside_the_map():
    world = build.WorldMap(build.SITE / ".cache", enabled=(build.SITE / ".cache" / "ne_110m_admin_0_countries.geojson").exists())
    if not world.paths:
        pytest.skip("no Natural Earth outlines here")
    regions = world.regions(866)
    assert "East and Southeast Asia" in regions
    for name, (x, y, w, h) in regions.items():
        assert 0 < w < 866 * 0.7 and h > 0, name  # a region is smaller than the world


def test_the_front_page_says_what_a_reader_can_do_and_how_new_the_data_is():
    built = build.build(None)
    html = build.index_page(built, dict(build.json.loads((build.SITE / "site.json").read_text()),
                                         repo="o/r", repo_url="https://github.com/o/r", commit="c" * 40, built="2026-12-26"))
    assert "What you can do here" in html and "Newest data on this site:" in html


def test_a_page_links_each_of_its_claims_to_its_evidence_record():
    claims = build.evidence_claims("radar-crisis")
    assert claims, "radar-crisis has records in evidence/"
    html = build.render_claims("radar-crisis", "https://github.com/o/r", "c" * 40)
    assert html.count("/evidence/README.md#") == len(claims)
    assert "one method only" in html or "checked a second way" in html


def test_a_finding_waiting_for_a_recheck_says_so_beside_its_label(repo):
    waiting = dict(CONFIG, recheck={"v": "its wording changed after it was last checked"})
    html = build.build_view(view(), build.Names(), build.WorldMap(Path("/nonexistent"), enabled=False), waiting).html
    assert "Recheck pending:</strong> its wording changed after it was last checked." in html
    assert "Recheck pending" not in make(view()).html


def test_every_unready_finding_gets_a_plain_reason():
    for fid, why in build.recheck_pending({}).items():
        assert why and "_" not in why, fid


def test_words_on_page_defines_a_term_used_anywhere_on_the_page_and_nothing_else():
    terms = [{"id": "dark", "term": "Dark", "match": ["dark"], "means": "Too few pictures."},
             {"id": "quarter", "term": "Quarter", "match": [], "seen": ["Q1"], "means": "Three months."},
             {"id": "optical", "term": "Optical", "match": ["optical"], "means": "Photos."}]
    out = build.words_on_page('<h2 class="figure-title">Share dark</h2><td>2022 Q1</td>', terms, "../how-to-read.html")
    assert "Words used on this page (2)" in out and "Too few pictures." in out and "Three months." in out
    assert "Photos." not in out and 'href="../how-to-read.html#t-dark"' in out
    assert build.words_on_page("<p>darkness and Q10</p>", terms, "x") == ""  # whole words only
    assert build.words_on_page('<a href="dark.html">x</a>', terms, "x") == ""  # never a word inside a tag


def test_report_link_opens_an_issue_with_the_page_and_version_filled_in():
    import urllib.parse
    config = {"repo_url": "https://github.com/o/r", "commit": "abcdef1234567"}
    url = build.report_link(config, "Half the sea & more", "https://o.github.io/r/views/x.html")
    assert url.startswith("https://github.com/o/r/issues/new?")
    q = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)
    assert q["title"] == ["Mistake on: Half the sea & more"]
    assert "Page: https://o.github.io/r/views/x.html" in q["body"][0] and "abcdef1" in q["body"][0]
    html_ = build.report_html(config, "T", "https://o", "Listed on Corrections.")
    assert "&amp;" in html_ or "?" in html_  # the link is escaped inside the attribute
    assert html_.endswith("with what you checked. Listed on Corrections.</p>")
