"""The aid-rebuild layer, tested on the committed research in aid_rebuild/data. Nothing
here is made up except the deliberately bad record the schema must refuse."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from hontology import aid
from hontology.graph import Graph
from hontology.schema import SchemaError

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "aid_rebuild/data"


def test_every_claim_has_one_source_with_an_https_address(g):
    rows = [json.loads(l) for l in (DATA / "claims.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(g.all("Claim")) == len(rows) > 100
    for cid in g.all("Claim"):
        (sid,) = g.out("CLAIM_FROM", cid)
        assert g.get("Source", sid)["url"].startswith("https://")


def test_every_channel_change_and_lesson_rests_on_claims(g):
    assert g.validate() == []
    for chid in g.all("Channel"):
        assert g.out("CHANNEL_EVIDENCE", chid) or g.out("MEASURED_IN", chid)
    for xid in g.all("AidChange"):
        assert g.out("CHANGE_EVIDENCE", xid)
    for lid in g.all("Lesson"):
        assert g.out("SUPPORTED_BY", lid)


def test_rechecks_name_real_claims_and_raise_tiers(g):
    checks = json.loads((DATA / "rechecks.json").read_text(encoding="utf-8"))
    for c in checks:
        claim = g.get("Claim", c["claim"])
        assert claim["rechecked"] == c["date"]
        read, rerun = claim["label"] == "confirmed", c["result"] in ("pass", "corrected")
        expected = "standard" if read and rerun else "lower" if read or rerun else "unchecked"
        assert aid.claim_tier(g, c["claim"]) == expected


def test_lesson_tier_needs_two_sources_for_standard(g):
    for lesson in aid.lessons(g):
        if lesson["tier"] == "standard":
            assert lesson["sources"] >= 2 and lesson["rechecked"] >= 1


def test_rebuild_dossier_for_cambodia_separates_us_restarts_from_rival_pledges(g):
    d = aid.rebuild_dossier(g, "KHM")
    assert "REGION/southeast-asia" in d["regions"]
    assert {c["id"] for c in d["channels"]} >= {"khm:demining", "khm:usaid-bilateral"}
    assert [x["actor"] for x in d["gap_fillers"]] == ["China"]
    assert all(x["kind"] == "gap_pledged" for x in d["gap_fillers"])
    assert d["lessons"]


def test_unknown_area_is_refused_with_the_known_ones(g):
    with pytest.raises(KeyError, match="PHL"):
        aid.rebuild_dossier(g, "ATLANTIS")


def test_channel_with_an_unknown_status_is_refused():
    with pytest.raises(SchemaError):
        Graph().put("Channel", {"id": "x", "name": "x", "sector": "humanitarian", "mechanism": "x",
                                "partner_kind": "ngo", "status": "vibes", "since": "2025"})


def test_no_claim_touches_topics_the_owner_ruled_out():
    text = (DATA / "claims.jsonl").read_text(encoding="utf-8").lower()
    for word in ("israel", "gaza", "west bank"):
        assert word not in text


def test_measured_channels_match_the_committed_table(g):
    import csv
    with (ROOT / "aid_rebuild/fa_ledger/measured_channels.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    measured = [c for c in g.all("Channel") if g.out("MEASURED_IN", c)]
    assert len(measured) == len(rows)
    for r in rows:
        if r["agency"] == "MCC":
            ch = g.get("Channel", f"{r['country_code'].lower()}:mcc")
            assert ch["basis"] == "disbursements" and ch["status"] == r["status"]
            continue  # its disbursement baseline is not a column; measure.status is tested below
        ch = g.get("Channel", f"{r['country_code'].lower()}:fa:{r['us_category']}")
        ratio = float(r["obl_2025"]) / float(r["obl_base"])
        want = "operating" if ratio >= 0.75 else "reduced" if ratio >= 0.10 else "terminated"
        assert ch["status"] == r["status"] == want
        assert ch["basis"] == "obligations"


def test_measure_rule_and_mcc_split():
    import importlib.util
    spec = importlib.util.spec_from_file_location("measure", ROOT / "aid_rebuild/fa_ledger/measure.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert [m.status(100, x) for x in (75, 74, 10, 9, -1)] == ["operating", "reduced", "reduced", "terminated", "terminated"]
    assert m.status(0, 5) == "operating" and m.status(0, 0) == "paused"


def test_partners_and_ledger_agree():
    """The complete activity file and the sector summary are separate downloads; their totals must match."""
    import csv
    from collections import defaultdict
    slug = {"Peace and Security": "peace_security", "Democracy, Human Rights, and Governance": "democracy_governance",
            "Health": "health", "Education and Social Services": "education_social",
            "Economic Development": "economic_development", "Environment": "environment",
            "Humanitarian Assistance": "humanitarian", "Program Support": "program_support", "Multi-sector": "multi_sector"}
    fa = ROOT / "aid_rebuild/fa_ledger"
    p = defaultdict(float)
    with (fa / "partners.csv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            p[(r["country_code"], slug[r["us_category"]], r["fiscal_year"])] += float(r["obligations"])
    with (fa / "ledger.csv").open(encoding="utf-8") as fh:
        l = {(r["country_code"], r["us_category"], r["fiscal_year"]): float(r["obligations"]) for r in csv.DictReader(fh)}
    # obligations.csv is the total everything quotes: it must hold every dollar, MCC aside
    mcc = defaultdict(float)
    with (fa / "partners.csv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["managing_agency"] == "MCC":
                mcc[(r["country_code"], slug[r["us_category"]], r["fiscal_year"])] += float(r["obligations"])
    with (fa / "obligations.csv").open(encoding="utf-8") as fh:
        o = {(r["country_code"], r["us_category"]): r for r in csv.DictReader(fh)}
    for year, col in (("2023", "obl_2023"), ("2024", "obl_2024"), ("2025", "obl_2025"), ("2026", "obl_2026_to_date")):
        want = sum(v for k, v in p.items() if k[2] == year) - sum(v for k, v in mcc.items() if k[2] == year)
        assert abs(sum(int(r[col]) for r in o.values()) - want) <= len(o)
    tracked = {c for c, _, _ in p}
    assert p and all(abs(v - l.get(k, 0.0)) <= 2 for k, v in p.items())
    assert all(abs(v - p.get(k, 0.0)) <= 2 for k, v in l.items() if k[0] in tracked and int(k[2]) >= 2022)


def test_dossier_reports_other_donors_and_measured_us_obligations(g):
    d = aid.rebuild_dossier(g, "PHL", ROOT)
    assert d["us_obligations"]["obl_base"] > d["us_obligations"]["obl_2025"] > 0
    assert any(f["donor"] == "CHN" for f in d["other_donor_flows"])


def test_corrected_claims_keep_their_original_text_in_the_recheck_log():
    checks = json.loads((DATA / "rechecks.json").read_text(encoding="utf-8"))
    for c in checks:
        if c["result"] == "corrected":
            assert c["original"] and c["original"] != ""


def test_activity_totals_count_each_activity_once():
    import csv
    from collections import defaultdict
    with (ROOT / "aid_rebuild/fa_ledger/activities.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    country_total = [r for r in rows if r["managing_agency"] == "ALL"]
    agency_total = [r for r in rows if r["managing_agency"] != "ALL" and r["us_category"] == "ALL"]
    detail = [r for r in rows if r["us_category"] != "ALL"]

    def total_sits_between_largest_and_sum(totals, parts, *key):
        k = lambda r: tuple(r[c] for c in ("country_code", "fiscal_year", "transaction", *key))  # noqa: E731
        biggest, summed = defaultdict(int), defaultdict(int)
        for r in parts:
            biggest[k(r)] = max(biggest[k(r)], int(r["activities"]))
            summed[k(r)] += int(r["activities"])
        assert totals and {k(r) for r in totals} == set(summed)
        assert all(biggest[k(r)] <= int(r["activities"]) <= summed[k(r)] for r in totals)

    total_sits_between_largest_and_sum(country_total, agency_total)
    total_sits_between_largest_and_sum(agency_total, detail, "managing_agency")
    # and the double count the agency totals exist to avoid is real
    assert sum(int(r["activities"]) for r in agency_total) < sum(int(r["activities"]) for r in detail)


def test_live_channels_are_fy2026_activities_from_the_activity_table(g):
    import csv
    fa = ROOT / "aid_rebuild/fa_ledger"
    with (fa / "activities.csv").open(encoding="utf-8") as fh:
        acts = {(r["country_code"], r["managing_agency"], r["us_category"], r["partner_category"]): int(r["activities"])
                for r in csv.DictReader(fh) if r["fiscal_year"] == "2026" and r["transaction"] == "disbursements"}
    with (fa / "live_channels.csv").open(encoding="utf-8") as fh:
        live = list(csv.DictReader(fh))
    assert live
    for r in live:
        assert acts[(r["country_code"], r["managing_agency"], r["us_category"], r["partner_category"])] == int(r["activities_fy2026"]) > 0
        assert (r["programmatic"] == "no") == (r["us_category"] == "Program Support")
    d = aid.rebuild_dossier(g, "PHL", ROOT)
    assert d["still_funded_fy2026"] and all(x["us_category"] != "Program Support" for x in d["still_funded_fy2026"])


# ---------------------------------------------------------------------- restart briefs
from hontology import aidbrief  # noqa: E402


def test_brief_rules_cite_lessons_and_case_that_exist(g):
    for lid in aidbrief.RULE1_LESSONS:
        assert g.get("Lesson", lid), lid
    assert g.get("Case", aidbrief.RULE2_CASE)


def test_committed_briefs_match_the_generator(g, tmp_path):
    aidbrief.write_briefs(g, ROOT, tmp_path)
    for area in aidbrief.COMMITTED:
        committed = (ROOT / "aid_rebuild/briefs" / f"{area}.md").read_text(encoding="utf-8")
        assert committed == (tmp_path / f"{area}.md").read_text(encoding="utf-8"), f"rerun: python -m hontology briefs aid_rebuild/briefs ({area})"


def test_brief_figures_come_from_the_ledger(g):
    text = aidbrief.brief(g, "NPL", ROOT)
    live = aid.live_channels(ROOT, "NPL")
    mcc = [r for r in live if r["managing_agency"] == "MCC"]
    assert mcc and f"Millennium Challenge Corporation: {aidbrief.area_word(mcc[0]['us_category'])} ({aidbrief.acts(mcc[0]['activities_fy2026'])})" in text
    tot = aid.rebuild_dossier(g, "NPL", ROOT)["us_obligations"]
    assert aidbrief.money(tot["obl_base"]) in text and aidbrief.money(tot["obl_2025"]) in text
    assert aidbrief.money(-6e6) == "-$6.0M" and aidbrief.money(231e6) == "$231M"


def test_brief_without_matched_lessons_says_so(g):
    bare = [a for a in g.all("Area") if g.into("CHANNEL_IN", a)
            and not aid.rebuild_dossier(g, a, ROOT)["lessons"]]
    assert bare
    assert "No lesson is linked to this place yet" in aidbrief.brief(g, bare[0], ROOT)


def _section(text, start):
    return text.split(start)[1].split("\n\n")[0].splitlines()[1:] if start in text else []


def test_brief_rules_list_exactly_the_qualifying_ledger_rows(g):
    for area in aidbrief.COMMITTED:
        text = aidbrief.brief(g, area, ROOT)
        live = aid.live_channels(ROOT, area)
        r1 = [r for r in live if r["us_category"] in aidbrief.RULE1_SECTORS and r["partner_category"] in aidbrief.RULE1_PARTNERS]
        r2 = [r for r in live if r["managing_agency"] in aidbrief.RULE2_AGENCIES]
        listed = lambda rule: [l for l in _section(text, rule) if l != "- None found here."]
        assert len(listed("Rule 1:")) == len(r1), area
        volunteers = [r for r in r2 if r["managing_agency"] == "PC"]  # one country program, however many rows
        top = [l for l in listed("Rule 2:") if l.startswith("- ")]  # "  - " lines are caveats under a row
        assert len(top) == len(r2) - len(volunteers) + bool(volunteers), area


def test_brief_sector_table_adds_up_to_the_headline(g):
    for area in aidbrief.COMMITTED:
        d = aid.rebuild_dossier(g, area, ROOT)
        rows = [c for c in d["measured_channels"] if c["measured"]["basis"] == "obligations"]
        small = d["us_obligations"]["obl_base"] - sum(c["measured"]["obl_base"] for c in rows)
        table = aidbrief.brief(g, area, ROOT).split("| Area of work | Per year")[1].split("\n\n")[0]
        assert table.count("\n| ") == len(rows) + ("Everything else" in table)
        # what the channels leave out is either too small to show or has its own row
        assert small >= -len(rows) and ("Everything else" in table or small < 50_000)
        if "Everything else" in table:
            assert aidbrief.money(small) in table


def test_every_claim_id_in_a_brief_has_a_source_line(g):
    import re
    for area in aidbrief.COMMITTED:
        body, _, sources = aidbrief.brief(g, area, ROOT).partition("## Sources")
        cited = {t for t in re.findall(r"\b[a-z]-[a-z0-9-]+\b", body) if g.get("Claim", t)}
        listed = set(re.findall(r"^- ([a-z]-[a-z0-9-]+):", sources, re.M))
        assert cited and cited == listed, area


def test_disputed_claims_count_both_directions(g):
    oq = {q["id"] for q in aid.rebuild_dossier(g, "KHM", ROOT)["open_questions"]}
    for cid in g.all("Claim"):
        if g.out("DISAGREES", cid) and "KHM" in {a.split(":")[-1] for a in g.out("CLAIM_ABOUT", cid)}:
            for other in g.out("DISAGREES", cid):
                if "KHM" in {a.split(":")[-1] for a in g.out("CLAIM_ABOUT", other)}:
                    assert other in oq


def test_brief_has_no_coordinates_or_ruled_out_topics(g):
    import re
    for area in aidbrief.COMMITTED:
        text = aidbrief.brief(g, area, ROOT)
        assert not re.search(r"-?\d{1,3}\.\d{3,},\s*-?\d{1,3}\.\d{3,}", text)
        assert "Israel" not in text and "Gaza" not in text


def test_brief_unknown_place_is_refused(g):
    with pytest.raises(KeyError):
        aidbrief.brief(g, "XXX", ROOT)


def test_brief_puts_cases_of_this_place_first(g):
    text = aidbrief.brief(g, "TON", ROOT)
    cases = text.split("## Similar past cases")[1].split("\n## ")[0].strip().splitlines()
    assert cases[0].startswith("- Here: Fiji, Samoa and Tonga")
    assert any(l.startswith("- In the region: Fiji") for l in cases)


def test_pacific_peace_corps_channels_rest_on_claims_about_their_place(g):
    for chid, area in (("wsm:peace-corps", "WSM"), ("ton:peace-corps", "TON")):
        assert g.out("CHANNEL_IN", chid) == [area]
        for cid in g.out("CHANNEL_EVIDENCE", chid):
            assert area in g.out("CLAIM_ABOUT", cid)


def test_brief_puts_year_only_events_after_dated_ones_that_year(g):
    text = aidbrief.brief(g, "PNG", ROOT)
    timeline = text.split("## Timeline")[1].split("\n## ")[0]
    assert timeline.index("2025-03:") < timeline.index("2025 (month not known)")


def test_totals_count_programs_too_small_for_a_channel(g):
    """Fiji got $8.0M in FY2025, of which the channels (baseline $1M or more) hold under half."""
    d = aid.rebuild_dossier(g, "FJI", ROOT)
    in_channels = sum(c["measured"]["obl_2025"] for c in d["measured_channels"] if c["measured"]["basis"] == "obligations")
    assert in_channels < 0.6 * d["us_obligations"]["obl_2025"]


def test_brief_says_when_one_record_drives_the_fall(g):
    d = aid.rebuild_dossier(g, "PHL", ROOT)
    once, tot = d["one_off_military_fy2023_24"], d["us_obligations"]
    assert once > 5e8
    text = aidbrief.brief(g, "PHL", ROOT)
    assert "One record weighs heavily" in text and aidbrief.pct(tot["obl_2025"], tot["obl_base"] - once / 2) in text
    assert "One record weighs heavily" not in aidbrief.brief(g, "NPL", ROOT)


def test_brief_does_not_call_a_us_agency_the_local_government(g):
    row = {"partner_category": "Government", "partner_subcategory": "Government - United States"}
    assert aidbrief.partner_word(row) == "the US government itself"
    assert aidbrief.partner_word({**row, "partner_subcategory": "Government - Non United States"}) == "the local government"
    assert aidbrief.partner_word({"partner_category": "NGO", "partner_subcategory": ""}) == "charities (NGOs)"
    for area in aidbrief.COMMITTED:
        for r in aid.live_channels(ROOT, area):
            assert r["partner_subcategory"], (area, r)
            if r["managing_agency"] in aidbrief.RULE2_AGENCIES and r["partner_category"] == "Government":
                assert aidbrief.partner_word(r) == "the US government itself"


def test_mcc_and_the_peace_corps_paid_out_more_in_2025():
    """What Rule 2 of the briefs rests on. Counting activities cannot show it for the Peace Corps,
    which books the same six cost lines in every country."""
    import csv
    paid = {}
    with (ROOT / "aid_rebuild/fa_ledger/partners.csv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            k = (r["managing_agency"], r["fiscal_year"])
            paid[k] = paid.get(k, 0) + float(r["disbursements"])
    assert all(paid[(a, "2025")] > paid[(a, "2024")] for a in aidbrief.RULE2_AGENCIES)


def test_thai_camp_history_runs_in_date_order(g):
    timeline = aidbrief.brief(g, "THA", ROOT).split("## Timeline")[1].split("\n## ")[0]
    lines = [l for l in timeline.splitlines() if "Thai-Myanmar border" in l]
    assert [l.split(":")[0] for l in lines] == ["- 2025-01-24", "- 2025-02", "- 2025-07-31"]
    assert ": stopped " in lines[-1]


def test_new_channels_rest_on_claims_about_their_place(g):
    for chid, area in (("tha:border-camps", "THA"), ("lao:uxo-clearance", "LAO")):
        assert g.out("CHANNEL_IN", chid) == [area]
        for cid in g.out("CHANNEL_EVIDENCE", chid):
            assert area in g.out("CLAIM_ABOUT", cid)


def test_rule_two_flags_an_agency_program_that_was_ended(g):
    rule2 = aidbrief.brief(g, "TLS", ROOT).split("Rule 2:")[1].split("\n## ")[0].splitlines()
    mcc = next(i for i, l in enumerate(rule2) if l.startswith("- Millennium Challenge Corporation"))
    assert rule2[mcc + 1].startswith("  - Not a starting point: the record `tls:mcc-compact`")
    assert all("Not a starting point" not in l for l in rule2 if l.startswith("- Peace Corps"))


def test_vanuatu_peace_corps_restart_is_dated(g):
    timeline = aidbrief.brief(g, "VUT", ROOT).split("## Timeline")[1].split("\n## ")[0]
    assert "- 2024-07-22: Peace Corps volunteers, Vanuatu: restarted" in timeline


def test_a_finished_program_is_not_called_cut(g):
    text = aidbrief.brief(g, "MNG", ROOT)
    assert "  - Not a starting point: the record `mng:mcc-compact` says this program was finished as planned" in text
    assert "- 2026-03-31: MCC water compact, Mongolia (water for Ulaanbaatar): finished as planned (MCC)." in text


def test_maldives_brief_cites_the_crs_record(g):
    text = aidbrief.brief(g, "MDV", ROOT)
    timeline = text.split("## Timeline")[1].split("\n## ")[0]
    assert timeline.index("2024 (month not known)") < timeline.index("2025-01-27")
    assert "- j-001: Maldives: Background and Issues Facing Congress" in text


def test_a_cut_that_is_not_a_stop_reads_as_cut_back(g):
    timeline = aidbrief.brief(g, "MYS", ROOT).split("## Timeline")[1].split("\n## ")[0]
    line = next(l for l in timeline.splitlines() if "UNHCR in Malaysia was" in l)
    assert ": cut back (US government)." in line and "removed" not in line
