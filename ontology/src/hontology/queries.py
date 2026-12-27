"""Canonical context queries: typed traversals an agent runs instead of free-text search.

Each returns plain dictionaries with object ids, so an agent can cite exactly what it
read. ``search`` is the one free-text entry point; it finds objects by their words and
then hands back their typed neighbours, so text search only chooses where to start.
"""

from __future__ import annotations

import math
import re
from collections import Counter

from .actions import current_checks, publishable, tier
from .graph import Graph


def finding_sources(g: Graph, fid: str) -> list[str]:
    """The sources a finding rests on. A dataset that is itself a table of sources (one per row)
    counts only for the rows the finding names, when it names any."""
    stated = set(g.out("STATED_IN", fid))
    found = set(stated)
    for d in g.out("DRAWS_ON", fid):
        rows = set(g.out("FROM_SOURCE", d))
        found |= (rows & stated) or rows
    return sorted(found)


def claim_context(g: Graph, fid: str) -> dict:
    """Everything needed before restating a finding: its data, sources, checks, corrections."""
    f = g.get("Finding", fid)
    if f is None:
        raise KeyError(f"no finding {fid!r}")
    datasets = g.out("DRAWS_ON", fid)
    sources = finding_sources(g, fid)
    current = {v["id"] for v in current_checks(g, fid)[1]}
    checks = []
    for vid in g.into("VALIDATES", fid):
        v = g.get("Validation", vid)
        checks.append({"id": vid, "date": v["date"], "scope": v["scope"], "result": v["result"],
                       "stale": v["scope"] == "finding" and vid not in current, "doc": v.get("doc")})
    return {
        "finding": {k: f[k] for k in ("id", "title", "label", "text") if k in f} | {"scope": f.get("scope")},
        "caveats": f.get("caveats", []),
        "datasets": datasets,
        "sources": [{"id": s, **{k: g.get("Source", s).get(k) for k in ("name", "publisher", "url", "label")}} for s in sources],
        "validations": sorted(checks, key=lambda c: c["date"]),
        "corrections": sorted(({"id": c, **g.get("Correction", c)} for c in g.into("CORRECTS", fid)), key=lambda c: c["date"]),
        "preregistrations": g.out("TESTS", fid),
        "in_posts": g.into("STATES", fid),
        "may_go_in_a_post": not publishable(g, fid),
        "tier": tier(g, fid),
        "why_not": publishable(g, fid),
    }


def readiness(g: Graph) -> list[dict]:
    """Every finding, with whether a post may state it and, if not, why."""
    return [{"finding": fid, "label": f["label"], "tier": tier(g, fid), "why_not": publishable(g, fid)} for fid, f in sorted(g.all("Finding").items())]


def source_impact(g: Graph, sid: str) -> dict:
    """If this source turned out wrong, what would have to be rechecked?"""
    if g.get("Source", sid) is None:
        raise KeyError(f"no source {sid!r}")
    datasets = g.into("FROM_SOURCE", sid)
    near = {f for d in datasets for f in g.into("DRAWS_ON", d)} | set(g.into("STATED_IN", sid))
    findings = sorted(f for f in near if sid in finding_sources(g, f))
    return {"source": sid, "datasets": datasets, "findings": findings,
            "posts": sorted({p for f in findings for p in g.into("STATES", f)}),
            "events": len(g.into("REPORTED_BY", sid))}


def area_events(g: Graph, area: str) -> dict:
    """Events in an area (or a country and its regions), with their monitor and controls. Counts and ids only."""
    areas = {a for a in g.all("Area") if a == area or a.startswith(area + "/")}
    events = sorted(e for e in g.all("Event") if set(g.out("IN_AREA", e)) & areas)
    kinds = Counter(g.get("Event", e)["kind"] for e in events)
    reported = sorted(e for e in events if g.get("Event", e)["kind"] != "control")
    without_control = [e for e in reported if not g.into("CONTROL_FOR", e)]
    files = sorted({g.out("LISTED_IN", e)[0] for e in events})
    return {"area": area, "events": dict(kinds), "monitors": sorted({g.out("REPORTED_BY", e)[0] for e in events}),
            "reported_without_a_control": without_control, "files": files,
            "findings_using_these_files": sorted({f for d in files for f in g.into("DRAWS_ON", d)})}


WORD = re.compile(r"[a-z0-9]+")


def search(g: Graph, text: str, limit: int = 5) -> list[dict]:
    """BM25 over finding, source and post text; each hit comes back with its typed neighbours."""
    docs = []
    for (t, k), props in g.objects.items():
        if t in ("Finding", "Source", "PostDraft", "Correction"):
            words = " ".join(str(v) if not isinstance(v, list) else " ".join(v) for v in props.values())
            docs.append(((t, k), WORD.findall(words.lower())))
    n = len(docs)
    avg = sum(len(w) for _, w in docs) / max(n, 1)
    df = Counter(term for _, w in docs for term in set(w))
    q = WORD.findall(text.lower())
    scored = []
    for ref, words in docs:
        tf = Counter(words)
        s = sum(math.log(1 + (n - df[t] + 0.5) / (df[t] + 0.5)) * tf[t] * 2.2 / (tf[t] + 1.2 * (0.25 + 0.75 * len(words) / avg))
                for t in q if t in tf)
        if s > 0:
            scored.append((s, ref))
    out = []
    for s, (t, k) in sorted(scored, reverse=True)[:limit]:
        hit = {"type": t, "id": k, "score": round(s, 2)}
        if t == "Finding":
            hit["next"] = {"query": "claim", "arg": k}
        elif t == "Source":
            hit["next"] = {"query": "source", "arg": k}
        elif t == "Correction":
            hit["next"] = {"query": "claim", "arg": g.out("CORRECTS", k)[0]}
        out.append(hit)
    return out
