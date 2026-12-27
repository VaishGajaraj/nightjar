"""The aid-rebuild layer: where US aid was cut, what it took, and lessons for restarting it.

Built from the committed research in ``aid_rebuild/data/``. Every object traces to a
sourced claim; nothing here is computed from a model or guessed. The organising unit is
the **channel**: one way aid reached one place (place x sector x mechanism x partner),
with a status and a dated history of changes. Places, sectors and capabilities are
facets on channels, so the same graph answers "what was lost in the Philippines?",
"which humanitarian channels restarted anywhere?" and "what does restarting local
partner networks depend on?". ``aid_rebuild/DESIGN.md`` explains the choice.

Tiers mirror the repository's rule for findings (a passing rerun and a cited source):
for an outside claim the "rerun" is a second reader reopening the source.

- claim: ``standard`` when it was read in the primary page (label confirmed) and a
  recheck passed; ``lower`` with one of the two; ``unchecked`` otherwise.
- lesson: ``standard`` when its supporting claims come from two or more sources and
  at least one claim is standard; ``lower`` when at least one is lower or better.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

from .graph import Graph
from .schema import DAY

DATA = "aid_rebuild/data"
LEDGER = "aid_rebuild/fa_ledger"
MEASURED = f"{LEDGER}/measured_channels.csv"
OBLIGATIONS = f"{LEDGER}/obligations.csv"
FA_SOURCE = "foreignassistance-gov-usg-sector"

AREA_NAMES = {
    "AFG": "Afghanistan", "BEL": "Belgium", "BGD": "Bangladesh", "BOL": "Bolivia", "ECU": "Ecuador",
    "FJI": "Fiji", "HTI": "Haiti", "IDN": "Indonesia", "IRQ": "Iraq", "JAM": "Jamaica", "JPN": "Japan",
    "KHM": "Cambodia", "LAO": "Laos", "LKA": "Sri Lanka", "MMR": "Myanmar (Burma)", "NER": "Niger",
    "NPL": "Nepal", "PHL": "Philippines", "PNG": "Papua New Guinea", "RUS": "Russia", "USA": "United States",
    "VNM": "Vietnam", "THA": "Thailand", "TLS": "Timor-Leste", "SLB": "Solomon Islands", "VUT": "Vanuatu",
    "MNG": "Mongolia", "PAK": "Pakistan", "WSM": "Samoa", "TON": "Tonga", "KIR": "Kiribati",
    "MDV": "Maldives", "MYS": "Malaysia",
}
REGIONS = {
    "REGION/southeast-asia": ("Southeast Asia", ("PHL", "IDN", "VNM", "THA", "KHM", "LAO", "MMR", "TLS", "MYS")),
    "REGION/pacific-islands": ("Pacific Islands", ("PNG", "SLB", "FJI", "VUT", "WSM", "TON", "KIR", "FSM", "PLW", "MHL", "TUV", "NRU")),
    "REGION/south-asia": ("South Asia", ("BGD", "LKA", "NPL", "MDV", "BTN")),
    "REGION/east-asia": ("East Asia", ("MNG",)),
    "REGION/europe": ("Europe", ()),
}
PLACE_ALIASES = {"Southeast Asia": "REGION/southeast-asia", "Pacific Islands": "REGION/pacific-islands", "South Asia": "REGION/south-asia",
                 "EUR": "REGION/europe", "GLOBAL": "GLOBAL"}
US_ACTORS = {"United States", "USAID", "US Congress", "MCC"}


def read_json(root: Path, name: str):
    return json.loads((root / DATA / name).read_text(encoding="utf-8"))


def claims(root: Path) -> list[dict]:
    text = (root / DATA / "claims.jsonl").read_text(encoding="utf-8")
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def area_id(place: str) -> str:
    place = place.strip()
    if place in PLACE_ALIASES:
        return PLACE_ALIASES[place]
    if place in AREA_NAMES:
        return place
    raise KeyError(f"{DATA}/claims.jsonl: place {place!r} has no area; add it to AREA_NAMES or PLACE_ALIASES")


def put_area(g: Graph, aid: str, name: str | None = None) -> None:
    if aid == "GLOBAL":
        g.put("Area", {"id": aid, "level": "global", "name": "Worldwide"})
    elif aid in REGIONS:
        g.put("Area", {"id": aid, "level": "region", "name": REGIONS[aid][0]})
    elif g.get("Area", aid) is None:
        g.put("Area", {"id": aid, "level": "country", "name": AREA_NAMES.get(aid) or name})


def source_id(url: str) -> str:
    host = urlparse(url).netloc.lower().removeprefix("www.")
    return "web:" + host + ":" + hashlib.sha256(url.encode()).hexdigest()[:8]


def ingest_aid(g: Graph, root: Path) -> None:
    if not (root / DATA / "claims.jsonl").exists():
        return
    rows = claims(root)
    rank = {"confirmed": 0, "likely": 1, "unverified": 2}
    best: dict[str, dict] = {}
    for r in rows:
        sid = source_id(r["url"])
        if sid not in best or rank[r["label"]] < rank[best[sid]["label"]]:
            best[sid] = r
    for sid, r in sorted(best.items()):
        g.put("Source", {"id": sid, "kind": r["source_kind"], "name": r["source_title"], "publisher": r["publisher"],
                         "published": r["published"] if DAY.match(r.get("published") or "") else None,
                         "url": r["url"], "label": r["label"]})
    checks = {c["claim"]: c for c in read_json(root, "rechecks.json")}
    for r in rows:
        chk = checks.get(r["id"], {})
        amount = r.get("amount_usd")
        g.put("Claim", {"id": r["id"], "text": r["text"], "kind": r["kind"], "label": r["label"], "period": r["period"] or "undated",
                        "sector": r.get("sector"), "quote": r.get("quote"), "note": r.get("note"),
                        "rechecked": chk.get("date"), "recheck_result": chk.get("result"),
                        "donor": r.get("donor"), "flow": r.get("flow"), "years": r.get("years"),
                        "amount_usd": float(amount) if amount is not None else None})
        g.link("CLAIM_FROM", r["id"], source_id(r["url"]))
        for place in r["place"].split(";"):
            aid = area_id(place)
            put_area(g, aid)
            g.link("CLAIM_ABOUT", r["id"], aid)
    for r in rows:
        for other in r.get("disagrees_with", []):
            g.link("DISAGREES", r["id"], other)

    ingest_measured(g, root)
    for c in read_json(root, "capabilities.json"):
        g.put("Capability", {"id": c["id"], "name": c["name"], "rebuild_note": c["rebuild_note"]})
    for ch in read_json(root, "channels.json"):
        g.put("Channel", {k: ch.get(k) for k in ("id", "name", "sector", "mechanism", "partner_kind", "status", "since", "note")})
        put_area(g, ch["area"])
        g.link("CHANNEL_IN", ch["id"], ch["area"])
        for cap in ch["needs"]:
            g.link("NEEDS", ch["id"], cap)
        for cid in ch["evidence"]:
            g.link("CHANNEL_EVIDENCE", ch["id"], cid)
    for chid in g.all("Channel"):
        if not g.out("CHANNEL_EVIDENCE", chid) and not g.out("MEASURED_IN", chid):
            raise ValueError(f"channel {chid!r} has neither a claim nor a measured table behind it")
    for x in read_json(root, "changes.json"):
        g.put("AidChange", {"id": x["id"], "kind": x["kind"], "when": x["when"], "actor": x["actor"],
                            "amount_usd": float(x["amount_usd"]) if "amount_usd" in x else None, "note": x.get("note")})
        g.link("CHANGE_OF", x["id"], x["channel"])
        for cid in x["evidence"]:
            g.link("CHANGE_EVIDENCE", x["id"], cid)
    for c in read_json(root, "cases.json"):
        g.put("Case", {k: c.get(k) for k in ("id", "title", "removed", "returned", "outcome", "first_channel", "conditions")})
        put_area(g, c["area"])
        g.link("CASE_IN", c["id"], c["area"])
        for ch in c["channels"]:
            g.link("CASE_OF", c["id"], ch)
    for l in read_json(root, "lessons.json"):
        g.put("Lesson", {"id": l["id"], "theme": l["theme"], "text": l["text"], "basis": l["basis"]})
        for cid in l["supported_by"]:
            g.link("SUPPORTED_BY", l["id"], cid)
        for cid in l["contested_by"]:
            g.link("CONTESTED_BY", l["id"], cid)
        for cap in l["capabilities"]:
            g.link("ABOUT_CAPABILITY", l["id"], cap)
        for case in l["cases"]:
            g.link("DRAWN_FROM", l["id"], case)


def ingest_measured(g: Graph, root: Path) -> None:
    """Channels measured from ForeignAssistance.gov's own data (aid_rebuild/fa_ledger)."""
    path = root / MEASURED
    if not path.exists():
        return
    prov = json.loads((root / LEDGER / "provenance.json").read_text(encoding="utf-8"))
    g.put("Source", {"id": FA_SOURCE, "kind": "data_catalogue", "name": prov["dataset"], "publisher": prov["publisher"],
                     "url": prov["url"], "label": "confirmed"})
    with path.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    g.put("Dataset", {"path": MEASURED, "columns": list(rows[0]), "rows": len(rows)})
    g.link("FROM_SOURCE", MEASURED, FA_SOURCE)
    nums = ("obl_base", "obl_2025", "obl_2026_to_date", "disb_2024", "disb_2025", "change_pct")
    for r in rows:
        mcc = r["agency"] == "MCC"
        chid = f"{r['country_code'].lower()}:" + ("mcc" if mcc else f"fa:{r['us_category']}")
        name = (f"Millennium Challenge Corporation compact or program, {r['country_name']}" if mcc
                else f"US {r['us_category'].replace('_', ' ')} aid, {r['country_name']}")
        g.put("Channel", {"id": chid, "name": name, "sector": r["us_category"],
                          "mechanism": "MCC, as reported to ForeignAssistance.gov" if mcc
                          else "All US agencies but MCC, as reported to ForeignAssistance.gov",
                          "partner_kind": "host_government" if mcc else "mixed", "status": r["status"], "since": "FY2025",
                          "basis": r["basis"], **{k: float(r[k]) for k in nums if r[k] != ""}})
        put_area(g, r["country_code"], r["country_name"])
        g.link("CHANNEL_IN", chid, r["country_code"])
        g.link("MEASURED_IN", chid, MEASURED)


# ---------------------------------------------------------------------- tiers
def claim_tier(g: Graph, cid: str) -> str:
    c = g.get("Claim", cid)
    read = c["label"] == "confirmed"
    rerun = c.get("recheck_result") in ("pass", "corrected")
    return "standard" if read and rerun else "lower" if read or rerun else "unchecked"


def lesson_tier(g: Graph, lid: str) -> dict:
    support = g.out("SUPPORTED_BY", lid)
    sources = {s for c in support for s in g.out("CLAIM_FROM", c)}
    tiers = [claim_tier(g, c) for c in support]
    if len(sources) >= 2 and "standard" in tiers:
        tier = "standard"
    elif "standard" in tiers or "lower" in tiers:
        tier = "lower"
    else:
        tier = "unchecked"
    disputes = sorted({d for c in support for d in g.out("DISAGREES", c) + g.into("DISAGREES", c)})
    return {"tier": tier, "claims": len(support), "sources": len(sources),
            "confirmed": sum(g.get("Claim", c)["label"] == "confirmed" for c in support),
            "rechecked": sum(bool(g.get("Claim", c).get("rechecked")) for c in support),
            "contested_by": g.out("CONTESTED_BY", lid), "figures_disputed_in": disputes}


# ---------------------------------------------------------------------- queries
def _claim(g: Graph, cid: str) -> dict:
    c = g.get("Claim", cid)
    src = g.get("Source", g.out("CLAIM_FROM", cid)[0])
    return {"id": cid, "text": c["text"], "label": c["label"], "tier": claim_tier(g, cid),
            "source": src["name"], "publisher": src.get("publisher"), "url": src.get("url")}


def _channel(g: Graph, chid: str) -> dict:
    ch = g.get("Channel", chid)
    changes = sorted((dict(g.get("AidChange", x), id=x) for x in g.into("CHANGE_OF", chid)), key=lambda x: x["when"])
    return {"id": chid, "name": ch["name"], "sector": ch["sector"], "status": ch["status"], "since": ch["since"],
            "mechanism": ch["mechanism"], "partner_kind": ch["partner_kind"], "note": ch.get("note"),
            "needs": g.out("NEEDS", chid), "changes": changes, "evidence": g.out("CHANNEL_EVIDENCE", chid),
            "measured": {k: ch[k] for k in ("basis", "obl_base", "obl_2025", "obl_2026_to_date", "disb_2024", "disb_2025", "change_pct") if k in ch} or None}


def lessons(g: Graph, capabilities: set[str] | None = None) -> list[dict]:
    out = []
    for lid, l in sorted(g.all("Lesson").items()):
        caps = set(g.out("ABOUT_CAPABILITY", lid))
        if capabilities is not None and not caps & capabilities:
            continue
        out.append({"id": lid, "theme": l["theme"], "text": l["text"], "capabilities": sorted(caps),
                    "cases": g.out("DRAWN_FROM", lid), **lesson_tier(g, lid)})
    return out


def live_channels(root: Path, area: str) -> list[dict]:
    """Programmatic US aid channels still disbursing in FY2026 here (fa_ledger/live_channels.csv)."""
    path = root / LEDGER / "live_channels.csv"
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as fh:
        rows = [r for r in csv.DictReader(fh) if r["country_code"] == area and r["programmatic"] == "yes"]
    return sorted(({k: (int(v) if k.startswith("activities") else v) for k, v in r.items()
                    if k not in ("country_code", "region", "programmatic")} for r in rows),
                  key=lambda r: (-r["activities_fy2026"], r["managing_agency"], r["us_category"]))


def obligation_totals(root: Path, area: str) -> dict | None:
    """All new US obligations to one country, from every agency but MCC, however small the program.
    The measured channels leave out anything under $1M a year, so their sum is not the total."""
    path = root / OBLIGATIONS
    if not path.exists():
        return None
    with path.open(encoding="utf-8", newline="") as fh:
        rows = [r for r in csv.DictReader(fh) if r["country_code"] == area]
    return {k: sum(int(r[k]) for r in rows) for k in ("obl_base", "obl_2025", "obl_2026_to_date")} if rows else None


def one_off_military(root: Path, area: str) -> float:
    """Military financing booked in single records of $100M or more in FY2023 and FY2024
    (large_items.csv). One such record can make a whole country's aid look as if it collapsed."""
    path = root / LEDGER / "large_items.csv"
    if not path.exists():
        return 0.0
    with path.open(encoding="utf-8", newline="") as fh:
        return sum(float(r["obligations"]) for r in csv.DictReader(fh) if r["country_code"] == area
                   and r["fiscal_year"] in ("2023", "2024") and r["funding_account"].startswith("Foreign Military Financing"))


def rebuild_dossier(g: Graph, area: str, root: Path | None = None) -> dict:
    """Everything the graph holds for restarting aid in one place."""
    a = g.get("Area", area)
    if a is None:
        known = sorted(k for k in g.all("Area") if g.into("CHANNEL_IN", k))
        raise KeyError(f"no area {area!r}; areas with aid channels: {', '.join(known)}")
    regions = [r for r, (_, members) in REGIONS.items() if area in members]
    channels = [_channel(g, c) for c in g.into("CHANNEL_IN", area)]
    built = [c for c in channels if not c["measured"]]
    measured_all = [c for c in channels if c["measured"]]
    needs = {n for ch in channels for n in ch["needs"]}
    gaps = [dict(x, channel=ch["id"]) for ch in channels for x in ch["changes"] if x["actor"] not in US_ACTORS
            and x["kind"] in ("gap_pledged", "gap_delivered", "reallocated")]
    here = g.into("CASE_IN", area)
    analogues = sorted(cid for cid, c in g.all("Case").items() if cid not in here and c["outcome"] in ("returned", "partial"))
    claim_ids = sorted(set(g.into("CLAIM_ABOUT", area)) | {c for r in regions for c in g.into("CLAIM_ABOUT", r)})
    open_qs = [_claim(g, c) for c in claim_ids if g.get("Claim", c)["label"] != "confirmed"
               or g.out("DISAGREES", c) or g.into("DISAGREES", c)]
    flows = []
    for c in claim_ids:
        cl = g.get("Claim", c)
        if cl.get("donor") and cl["donor"] != "USA":
            flows.append({**_claim(g, c), "donor": cl["donor"], "flow": cl.get("flow"), "amount_usd": cl.get("amount_usd"),
                          "years": cl.get("years"), "scope": "region" if area not in g.out("CLAIM_ABOUT", c) else "this place"})
    return {
        "area": {"id": area, **a}, "regions": regions,
        "channels": sorted(built, key=lambda c: c["id"]),
        "measured_channels": sorted(measured_all, key=lambda c: c["id"]),
        "measured_status_counts": {s: sum(c["status"] == s for c in measured_all) for s in sorted({c["status"] for c in measured_all})},
        "channels_note": "channels: hand-built from sourced claims, with their history; they can overlap the measured channels, which split all US money in the place by sector (plus MCC). Count statuses only within one list.",
        "needs": sorted(needs),
        "gap_fillers": gaps,
        "us_obligations": obligation_totals(root, area) if root else None,
        "one_off_military_fy2023_24": one_off_military(root, area) if root else 0.0,
        "us_obligations_note": "All new obligations by every US agency but MCC, constant dollars, including programs too small for a measured channel; MCC compacts are separate channels measured on disbursements.",
        "other_donor_flows": sorted(flows, key=lambda f: (f["donor"], f["flow"] or "")),
        "cases_here": [dict(g.get("Case", c), id=c) for c in here],
        "analogue_cases": [{"id": c, "title": g.get("Case", c)["title"], "first_channel": g.get("Case", c)["first_channel"]} for c in analogues],
        "lessons": lessons(g, needs),
        "still_funded_fy2026": live_channels(root, area) if root else [],
        "still_funded_note": "Programmatic channels (agency x US category x partner type) with at least one activity receiving money in FY2026, in entries that run to June 2026 at the latest; counts are activities, and an activity spanning categories counts in each, so do not add rows up. A missing row is not proof that nothing runs.",
        "claims": [_claim(g, c) for c in claim_ids],
        "open_questions": open_qs,
    }


def channel_index(g: Graph, status: str | None = None, sector: str | None = None) -> list[dict]:
    rows = []
    for chid, ch in sorted(g.all("Channel").items()):
        if status and ch["status"] != status or sector and ch["sector"] != sector:
            continue
        rows.append({"id": chid, "area": g.out("CHANNEL_IN", chid)[0], "name": ch["name"], "sector": ch["sector"],
                     "status": ch["status"], "since": ch["since"], "needs": g.out("NEEDS", chid)})
    return rows
