"""A one-page "restart brief" for one country, built from the aid data in this repo.

    python -m hontology brief PHL

The brief only reports what the data says. It gives no advice. It lists programs that two
fixed rules pick out:

  Rule 1: health or emergency-relief programs, run by charities (NGOs), the UN and similar
  bodies, or religious groups, that still get US money in 2026. Source: lessons
  narrow-first-channel and ngo-channels-are-the-bridge.
  Rule 2: Millennium Challenge Corporation (MCC) and Peace Corps programs that still get
  money in 2026. These two agencies paid out more in 2025 than in 2024
  (research/ledger.md; case nepal-mcc-2025). The State Department also held, but partly
  by taking over USAID programs under new labels, so it counts only under Rule 1.
  Under Rule 2 the brief also prints any hand-built record (id like `tls:mcc-compact`) that says
  the agency's program in the place has ended, since closing payments still look like a live program.

Every number comes from `aid_rebuild/`, with its claim id or table. Nothing is estimated here.
"""

from __future__ import annotations

import re
from pathlib import Path

from . import aid
from .graph import Graph

AGENCY = {"STATE": "State Department", "USAID": "USAID", "MCC": "Millennium Challenge Corporation",
          "PC": "Peace Corps", "TREAS": "Treasury", "DOD": "Defense Department", "AGR": "Agriculture Department",
          "DOI": "Interior Department", "DOT": "Transportation Department", "DOL": "Labor Department",
          "HHS": "Health and Human Services", "TDA": "Trade and Development Agency",
          "DFC": "Development Finance Corporation", "DOE": "Energy Department", "DOJ": "Justice Department",
          "EPA": "Environmental Protection Agency", "FTC": "Federal Trade Commission", "DHS": "Homeland Security"}
RULE1_SECTORS = {"Health", "Humanitarian Assistance"}
RULE1_PARTNERS = {"NGO", "Multilateral", "Church and Faith Based"}
RULE2_AGENCIES = {"MCC", "PC"}
# Hand-built channels name the agency at the start of their id suffix (fji:mcc-compact, vut:peace-corps).
CHANNEL_AGENCY = {"mcc": "MCC", "peace-corps": "PC"}
ENDED = {"terminated": "was ended", "paused": "has been paused", "not_restarted": "has not restarted",
         "completed": "was finished as planned"}
RULE1_LESSONS = ("lesson:narrow-first-channel", "lesson:ngo-channels-are-the-bridge")
RULE2_CASE = "case:nepal-mcc-2025"
RULE1_CITE = ", ".join("`" + l.removeprefix("lesson:") + "`" for l in RULE1_LESSONS)
SECTOR_NAMES = {"peace_security": "Peace and security", "democracy_governance": "Democracy and governance",
                "health": "Health", "education_social": "Education and social services",
                "economic_development": "Economic development", "environment": "Environment",
                "humanitarian": "Humanitarian", "program_support": "Program support",
                "multi_sector": "Multi-sector", "multi": "Several sectors"}


def money(x: float) -> str:
    digits = 1 if abs(x) < 10e6 else 0
    return f"{'-' if x < 0 else ''}${abs(x) / 1e6:,.{digits}f}M"


def acts(n: int) -> str:
    return f"{n} {'program' if n == 1 else 'programs'}"


def pct(new: float, base: float) -> str:
    return f"{100 * (new - base) / base:+.0f}%" if base > 0 else "n/a"


# Plain words for the codes in the data.
STATUS_WORDS = {"operating": "kept going", "reduced": "cut back", "terminated": "stopped", "paused": "paused",
                "waived": "allowed to continue", "restarted": "restarted", "replaced": "replaced",
                "not_restarted": "not restarted", "completed": "finished as planned"}
CHANGE_WORDS = {"removed": "removed", "paused": "paused", "terminated": "stopped", "waived": "allowed to continue",
                "restarted": "restarted", "reopened": "reopened", "agreement": "agreement",
                "gap_pledged": "another donor promised money", "gap_delivered": "another donor paid",
                "reallocated": "money moved", "not_deployed": "not sent", "law": "new law",
                "completed": "finished as planned", "reduced": "cut back",
                "certified": "government certified aid could resume"}
PARTNER_WORDS = {"NGO": "charities (NGOs)", "Multilateral": "the UN and similar international bodies",
                 "Church and Faith Based": "religious groups",
                 "Enterprises": "companies", "Universities and Research Institutes": "universities"}
AREA_WORDS = {"Humanitarian Assistance": "Emergency relief", "Democracy, Human Rights, and Governance": "Democracy and rights",
              "Education and Social Services": "Education and social services", "Program Support": "Running costs"}
DONOR_WORDS = {"CHN": "China", "AUS": "Australia", "USA": "United States", "JPN": "Japan"}
FLOW_WORDS = {"announced": "announced", "committed": "signed up to", "pledged": "promised", "disbursed": "paid out"}
TIER_WORDS = {"standard": "strong", "lower": "weaker", "unchecked": "unchecked"}
LABEL_WORDS = {"likely": "one source, not yet confirmed", "unverified": "not checked"}


def area_word(category: str) -> str:
    return AREA_WORDS.get(category, category)


def partner_word(r: dict) -> str:
    """Who carries a program out. "Government" in the data can be either side's."""
    if r["partner_category"] != "Government":
        return PARTNER_WORDS.get(r["partner_category"], r["partner_category"])
    sides = {"US" if "- United States" in s else "local" for s in r["partner_subcategory"].split("; ") if s}
    return {frozenset({"US"}): "the US government itself", frozenset({"local"}): "the local government",
            frozenset({"US", "local"}): "the US and local governments"}.get(frozenset(sides), "a government")


def brief(g: Graph, area: str, root: Path) -> str:
    d = aid.rebuild_dossier(g, area, root)
    name = d["area"]["name"]
    out = [f"# Restart brief: {name}", "",
           f"The US used to pay for aid programs in {name}. Many were cut in 2025. This page shows what",
           "public records say about restarting them. A program builds it from the data in this repo",
           "(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.",
           "",
           "Years are US government budget years (2026 means October 2025 to September 2026). The 2026",
           "numbers go to June at the latest, and less for some agencies. Dollar amounts from the US",
           "spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.", ""]

    out += ["## How much US aid there was", ""]
    tot = d["us_obligations"]
    measured = d["measured_channels"]
    if tot:
        out.append(f"New money the US agreed to spend each year: {money(tot['obl_base'])} on average in 2023-24, "
                   f"{money(tot['obl_2025'])} in 2025 ({pct(tot['obl_2025'], tot['obl_base'])}). "
                   "This counts every agency except MCC (below). Source: ForeignAssistance.gov, "
                   "`fa_ledger/obligations.csv`.")
        once = d["one_off_military_fy2023_24"]
        if once:
            base = tot["obl_base"] - once / 2
            out += ["", f"One record weighs heavily on that average: {money(once)} of military financing (money for weapons and "
                    f"equipment), booked at once in 2024. Without it the average is {money(base)} and the change is "
                    f"{pct(tot['obl_2025'], base)}. Source: `fa_ledger/large_items.csv`."]
        out.append("")
        rows = sorted((c for c in measured if c["measured"]["basis"] == "obligations"), key=lambda c: -c["measured"]["obl_base"])
        out += ["| Area of work | Per year, 2023-24 | 2025 | What happened |", "|---|---:|---:|---|"]
        for c in rows:
            m = c["measured"]
            out.append(f"| {SECTOR_NAMES[c['sector']]} | {money(m['obl_base'])} | {money(m['obl_2025'])} | "
                       f"{STATUS_WORDS.get(c['status'], c['status'])} |")
        small = [tot[k] - sum(c["measured"][k] for c in rows) for k in ("obl_base", "obl_2025")]
        if any(abs(x) >= 50_000 for x in small):
            out.append(f"| Everything else (under $1M a year in 2023-24) | {money(small[0])} | {money(small[1])} | not rated |")
        out += ["", "Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%."]
        if any(c["measured"]["obl_2025"] < 0 for c in rows):
            out.append("A negative amount means the US took back more old money than it agreed to spend new.")
        for c in measured:
            if c["measured"]["basis"] == "disbursements":
                m = c["measured"]
                out += ["", "MCC (the Millennium Challenge Corporation) signs large deals that run for years, so it is "
                        f"counted by money actually spent: {money(m['disb_2024'])} in 2024, {money(m['disb_2025'])} in 2025 "
                        f"({STATUS_WORDS.get(c['status'], c['status'])})."]
    else:
        out.append("The US spending database has no measured aid here.")
    out.append("")

    live = d["still_funded_fy2026"]
    out += ["## What the US still pays for in 2026", ""]
    if live:
        out += ["Each row is one type of program. A program that does several kinds of work is counted in each of its",
                "rows, so the rows can't be added up.", "",
                "| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |", "|---|---|---|---:|---:|"]
        for r in live[:10]:
            out.append(f"| {AGENCY.get(r['managing_agency'], r['managing_agency'])} | {area_word(r['us_category'])} | "
                       f"{partner_word(r)} | "
                       f"{r['activities_fy2026']} | {r['activities_fy2024']} |")
        if any(r["managing_agency"] == "PC" for r in live):
            out += ["", "The Peace Corps books every country as about six cost lines (training, medical care, safety and so on), so",
                    "its count shows that it is there, not how big it is."]
        more = f"{len(live) - 10} more rows are in " if len(live) > 10 else "Full table: "
        out += ["", f"{more}`fa_ledger/live_channels.csv` (from ForeignAssistance.gov)."]
    else:
        out.append("No program with 2026 money is reported yet.")
    out.append("")

    out += ["## Where a restart could begin", "", "Two rules pick programs from the list above.", ""]
    r1 = [r for r in live if r["us_category"] in RULE1_SECTORS and r["partner_category"] in RULE1_PARTNERS]
    r2 = [r for r in live if r["managing_agency"] in RULE2_AGENCIES]
    out.append("Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. "
               f"Past restarts began this way (lessons {RULE1_CITE}).")
    if r1:
        for r in r1:
            out.append(f"- {AGENCY.get(r['managing_agency'], r['managing_agency'])}: {area_word(r['us_category'])}, through "
                       f"{partner_word(r)} ({acts(r['activities_fy2026'])})")
    else:
        out.append("- None found here.")
    out.append("")
    out.append("Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in "
               "2025 than in 2024. The State Department's number of programs held up too, but partly because it took over "
               "USAID programs under new labels, so State counts only under Rule 1 "
               f"(`research/ledger.md`, case `{RULE2_CASE.removeprefix('case:')}`).")
    if r2:
        # The spending data can show money still flowing to a program the agency has ended (closing costs),
        # so a hand-built record that says it ended is printed under that agency's line.
        ended = {}
        for c in d["channels"]:
            suffix = c["id"].split(":", 1)[-1]
            kind = next((a for pre, a in CHANNEL_AGENCY.items() if suffix.startswith(pre)), None)
            if kind and c["status"] in ENDED:
                note = f" {c['note']}" if c.get("note") else ""
                ended.setdefault(kind, []).append(
                    f"  - Not a starting point: the record `{c['id']}` says this program {ENDED[c['status']]} "
                    f"(since {c['since']}).{note}")
        for r in r2:
            if r["managing_agency"] != "PC":
                out.append(f"- {AGENCY[r['managing_agency']]}: {area_word(r['us_category'])} ({acts(r['activities_fy2026'])})")
        out += ended.get("MCC", []) if any(r["managing_agency"] == "MCC" for r in r2) else []
        volunteers = [area_word(r["us_category"]) for r in r2 if r["managing_agency"] == "PC"]
        if volunteers:
            out.append(f"- {AGENCY['PC']}: one country program, booked under {'; '.join(w.lower() for w in volunteers)}")
            out += ended.get("PC", [])
    else:
        out.append("- None found here.")
    out.append("")

    built = [c for c in d["channels"] if c["changes"]]
    if built:
        out += ["## Timeline", ""]
        events = sorted(((x["when"], x, c) for c in built for x in c["changes"]), key=lambda e: (e[0] + ("-99" if len(e[0]) == 4 else ""), e[1]["id"]))
        for when, x, c in events:
            ev = sorted(set(g.out("CHANGE_EVIDENCE", x["id"])))
            note = f" {x['note']}" if x.get("note") else ""
            when = f"{when} (month not known)" if len(when) == 4 else when
            out.append(f"- {when}: {c['name']}: {CHANGE_WORDS.get(x['kind'], x['kind'])} ({x['actor']}).{note} [{', '.join(ev)}]")
        out.append("")

    flows = d["other_donor_flows"]
    if flows:
        out += ["## Other countries' aid", ""]
        for scope, head in (("this place", "Here:"), ("region", "Across the region:")):
            part = [f for f in flows if f["scope"] == scope]
            if part:
                out.append(head)
                out += [f"- {DONOR_WORDS.get(f['donor'], f['donor'])}, {FLOW_WORDS.get(f['flow'], f['flow'])}: {f['text']} "
                        f"[{f['id']}, {TIER_WORDS[f['tier']]}]" for f in part]
                out.append("")

    out += ["## Lessons from past cases", "",
            "Strong means at least two sources and one claim checked twice. Weaker means less than that.", ""]
    if not d["lessons"]:
        out.append("No lesson is linked to this place yet; all lessons are listed by `python -m hontology query lessons`.")
    for l in sorted(d["lessons"], key=lambda l: (l["tier"] != "standard", l["id"])):
        contested = f"; disputed by {', '.join(l['contested_by'])}" if l["contested_by"] else ""
        out.append(f"- **{l['id'].removeprefix('lesson:')}** ({TIER_WORDS[l['tier']]}, {l['sources']} sources{contested}): {l['text']}")
    out.append("")

    here = d["cases_here"]
    regions = set(d["regions"])
    def near(cid: str) -> bool:
        area_id = g.out("CASE_IN", cid)[0]
        return area_id in regions or any(area_id in aid.REGIONS[r][1] for r in regions)
    mine = {x["id"] for x in d["channels"]}
    def rank(cid: str) -> int:
        return 0 if mine & set(g.out("CASE_OF", cid)) else 1 if near(cid) else 2
    analogues = sorted(d["analogue_cases"], key=lambda c: (rank(c["id"]), c["id"]))[:5]
    if here or analogues:
        out += ["## Similar past cases", ""]
        for c in here:
            out.append(f"- Here: {c['title']}. First step back: {c['first_channel']}.")
        for c in analogues:
            where = ("Here", "In the region", "Elsewhere")[rank(c["id"])]
            out.append(f"- {where}: {c['title']}. First step back: {c['first_channel']}.")
        out.append("")

    oq = d["open_questions"]
    out += ["## Not settled", ""]
    if oq:
        out.append(f"{len(oq)} claims about this place or its region rest on one source or are disputed. The first few:")
        for q in oq[:5]:
            against = g.out("DISAGREES", q["id"]) + g.into("DISAGREES", q["id"])
            why = f"disputed by {', '.join(sorted(set(against)))}" if against else LABEL_WORDS.get(q["label"], q["label"])
            out.append(f"- {q['text']} [{q['id']}, {why}]")
    else:
        out.append("Nothing recorded here is unconfirmed or disputed.")
    out.append("")

    text = "\n".join(out)
    used = {t for t in re.findall(r"\b[a-z]-[a-z0-9-]+\b", text) if g.get("Claim", t)}
    if used:
        out += ["## Sources", ""]
        for cid in sorted(used):
            src = g.get("Source", g.out("CLAIM_FROM", cid)[0])
            out.append(f"- {cid}: {src['name']} ({src.get('publisher') or 'publisher not recorded'}). {src.get('url', '')}")
        out.append("")
    return "\n".join(out)


# The six largest cuts in research/ledger.md (fa_ledger/summarize.py), plus Vietnam and Cambodia,
# which carry the war-legacy channels (demining, dioxin) and the deepest restart case history,
# plus Samoa and Tonga, where the Peace Corps is the live US channel (research/ledger.md),
# plus Fiji (Peace Corps back in 2022) and Solomon Islands, where a promised Peace Corps return stalled while ties with China grew.
COMMITTED = ("PHL", "BGD", "NPL", "MMR", "LKA", "IDN", "VNM", "KHM", "WSM", "TON", "SLB", "FJI", "PNG", "KIR", "THA", "LAO", "TLS", "VUT", "MNG", "MDV", "MYS")


def write_briefs(g: Graph, root: Path, out: Path) -> list[str]:
    out.mkdir(parents=True, exist_ok=True)
    written = []
    for area in COMMITTED:
        path = out / f"{area}.md"
        path.write_text(brief(g, area, root) + "\n", encoding="utf-8")
        written.append(str(path))
    return written
