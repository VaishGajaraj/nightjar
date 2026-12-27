"""The only ways an agent may change the graph.

Each action declares typed parameters, which of them name existing objects, its
preconditions and the edits it makes. Running an action never writes: it returns the
edits, which ``apply`` checks against the schema on a copy of the graph. The edits,
not the code, are what a branch stores and what main's log replays, so a later change
in the code or the data cannot silently rewrite history.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Callable

from .graph import Graph
from .schema import LABELS, Prop, SchemaError, check_value


class PreconditionError(ValueError):
    pass


@dataclass(frozen=True)
class Action:
    name: str
    doc: str
    params: tuple[Prop, ...]
    refs: dict[str, str]  # parameter name -> object type it must name
    run: Callable[[Graph, dict, Path], list[dict]]


ACTIONS: dict[str, Action] = {}


def action(name: str, doc: str, params: list[Prop], refs: dict[str, str] | None = None):
    def wrap(fn):
        ACTIONS[name] = Action(name, doc, tuple(params), refs or {}, fn)
        return fn
    return wrap


def P(name, kind, required=True, values=()):
    return Prop(name, kind, required, tuple(values))


def check_params(act: Action, params: dict, g: Graph) -> None:
    for name in params:
        if all(p.name != name for p in act.params):
            raise SchemaError(f"{act.name}: no parameter {name!r}")
    for p in act.params:
        if p.name not in params:
            if p.required:
                raise SchemaError(f"{act.name}: parameter {p.name!r} is required")
            continue
        check_value(act.name, p, params[p.name])
    for name, otype in act.refs.items():
        if name in params and g.get(otype, params[name]) is None:
            raise PreconditionError(f"{act.name}: no {otype} {params[name]!r}")


def run(name: str, params: dict, g: Graph, root: Path) -> list[dict]:
    act = ACTIONS.get(name)
    if act is None:
        raise SchemaError(f"no action {name!r}")
    check_params(act, params, g)
    return act.run(g, params, root)


def apply(g: Graph, edits: list[dict]) -> Graph:
    out = g.copy()
    for e in edits:
        if e["op"] == "put":
            out.put(e["type"], e["props"])
        elif e["op"] == "link":
            out.link(e["link"], e["from"], e["to"])
        else:
            raise SchemaError(f"unknown edit {e['op']!r}")
    problems = out.validate()
    if problems:
        raise SchemaError("; ".join(problems))
    return out


def put(otype, props):
    return {"op": "put", "type": otype, "props": {k: v for k, v in props.items() if v not in (None, "", [])}}


def link(name, source, target):
    return {"op": "link", "link": name, "from": source, "to": target}


def repo_file(root: Path, rel: str) -> None:
    if not (root / rel).is_file():
        raise PreconditionError(f"{rel} is not a file in the repository")


def not_future(day: str) -> None:
    """The latest check decides, so a check dated ahead of today would outrank every later one."""
    if day > date.today().isoformat():
        raise PreconditionError(f"{day} is in the future; date a record on the day it was made")


def next_id(g: Graph, otype: str, stem: str) -> str:
    n = 1
    while g.get(otype, f"{stem}:{n}") is not None:
        n += 1
    return f"{stem}:{n}"


# ---------------------------------------------------------------- actions

@action("register_source", "Add an outside source that a finding or dataset rests on.", [
    P("id", "str"), P("kind", "enum", values=("investigation", "data_catalogue", "official", "reference")),
    P("name", "text"), P("publisher", "text", False), P("published", "date", False),
    P("url", "url", False), P("label", "enum", values=LABELS)])
def register_source(g, p, root):
    if g.get("Source", p["id"]) is not None:
        raise PreconditionError(f"source {p['id']!r} exists")
    if not re.match(r"^[a-z0-9][a-z0-9._-]*$", p["id"]):
        raise PreconditionError("source id: lower case letters, digits, dot, dash")
    if p["label"] == "confirmed" and "url" not in p:
        raise PreconditionError("a confirmed source needs the address it was read at")
    return [put("Source", p)]


@action("record_validation", "Record a check of a finding by name, with its result.", [
    P("finding", "str"), P("date", "date"),
    P("method", "enum", values=("rerun_from_source", "citation_reread")),
    P("result", "enum", values=("pass", "fail", "not_stated", "not_possible")), P("note", "text"), P("doc", "path", False)],
    refs={"finding": "Finding"})
def record_validation(g, p, root):
    # "recomputed_from_dataset" is not offered here: only verify_stats, which does the sum, may say so.
    return _validation(g, p, root)


def _validation(g, p, root):
    not_future(p["date"])
    if "doc" in p:
        repo_file(root, p["doc"])
    f = g.get("Finding", p["finding"])
    vid = next_id(g, "Validation", f"{p['finding']}:{p['date']}")
    props = {"id": vid, "date": p["date"], "method": p["method"], "result": p["result"], "scope": "finding",
             "note": p["note"], "doc": p.get("doc"), "finding_digest": f["digest"],
             "data_digest": f.get("data_digest") if p["method"] in RERUN else None}
    return [put("Validation", props), link("VALIDATES", vid, p["finding"])]


def _site_build(root: Path):
    if "site_build_for_ontology" in sys.modules:
        return sys.modules["site_build_for_ontology"]
    spec = importlib.util.spec_from_file_location("site_build_for_ontology", root / "site" / "build.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


@action("verify_stats", "Recompute a finding's headline figures (its view's stats and checks) from its committed datasets, "
        "with the site's own code, and record whether each figure appears in the finding's text.", [P("finding", "str"), P("date", "date")],
        refs={"finding": "Finding"})
def verify_stats(g, p, root):
    import json
    view_path = root / "site" / "views" / f"{p['finding']}.json"
    repo_file(root, f"site/views/{p['finding']}.json")
    view = json.loads(view_path.read_text(encoding="utf-8"))
    stats, checks = view.get("stats", []), view.get("checks", [])
    if not stats and not checks:
        raise PreconditionError(f"{p['finding']} has no figures to recompute")
    build = _site_build(root)
    names, loaded = build.Names(), {}
    for ds in view["datasets"]:
        loaded[ds["id"]] = build.load_dataset(ds, names, loaded)
    f = g.get("Finding", p["finding"])
    words = " ".join([f["text"]] + f.get("caveats", []))
    lines, stated, missed, used = [], 0, 0, []
    # A stat is a page tile the text may or may not quote; a check is a figure the finding
    # states, so every check must be found, and a missing one means text and data disagree.
    figures = figure_specs(stats, checks)
    for s, kind in figures:
        shown = build.fmt(build.stat_value(s, loaded), s.get("format", "auto"))
        spot = find_figure(shown, words, s.get("in_text"), used)
        hit = spot is not None
        if hit:
            used.append(spot)
        stated += hit
        missed += kind == "check" and not hit
        lines.append(f"{s['label']}: {shown} (" + (f"in the text: \"{around(words, spot)}\"" if hit else "not in the text") + ")")
    loose = [m.group(0) for m in NUMBER.finditer(f["text"]) if not any(a < m.end() and m.start() < b for a, b in used)]
    # A caveat may state a figure too, but a rerun that only matched caveats says nothing about the finding.
    in_finding = any(a < len(f["text"]) for a, _ in used)
    result = "fail" if missed else "pass" if in_finding else "not_stated"
    note = (f"Recomputed {len(figures)} figure(s) from the committed datasets; {stated} appear in the "
            f"text" + (f", and {missed} of the {len(checks)} it states do not" if missed else "") + ". " + "; ".join(lines)
            + (". Numbers in the finding that no check recomputes: " + ", ".join(loose) if loose else ""))
    return _validation(g, {"finding": p["finding"], "date": p["date"], "method": "recomputed_from_dataset",
                                 "result": result, "note": note, "doc": f"site/views/{p['finding']}.json"}, root)


def figure_specs(stats: list[dict], checks: list[dict]) -> list[tuple[dict, str]]:
    """A view's figures to recompute, each once. A stat that asks for the same figure as a
    check (same dataset, filter, column, sum and format; the label may differ) is dropped,
    and the check is kept, because a check must be found in the text."""
    def key(s):
        # "first" is what a figure with no agg gets
        return json.dumps({"agg": "first", **{k: v for k, v in s.items() if k not in ("label", "in_text")}}, sort_keys=True)
    seen = {key(c) for c in checks}
    return [(s, "stat") for s in stats if key(s) not in seen] + [(c, "check") for c in checks]


# A figure in a finding: not a year (1900 to 2099) and not part of a name such as Sentinel-1 or Q3.
NUMBER = re.compile(r"(?<![\w.,-])[+\-\u2212]?\$?(?!(?:19|20)\d\d\b(?![.,]\d|%))\d+(?:[.,]\d+)*%?")


def find_figure(shown: str, words: str, phrase: str | None = None, used: list | None = None) -> tuple[int, int] | None:
    """Where a figure appears in the text as a whole figure: "1%" must not match inside
    "91%", nor "4" inside "41" or "4.5", and an unsigned "0.020" not inside "-0.020" or
    "+0.020" (a signed figure must be recomputed with its sign).

    A number can be in the text for another reason. A check may therefore give ``in_text``, the
    words around its figure with {} in its place ("fell {} in FY2025"); the figure then counts only
    there. Without it, a spot no other figure has claimed is preferred, so the note shows which
    words each figure was matched to."""
    if phrase is not None:
        if phrase.count("{}") != 1:
            raise PreconditionError(f"in_text {phrase!r} needs exactly one {{}} where the figure goes")
        before, after = (re.escape(part) for part in phrase.split("{}"))
    else:
        before = after = ""
    # The guards sit on the figure itself, so a phrase cannot loosen them.
    pattern = before + r"(?<![0-9.,+\-\u2212])(" + re.escape(shown) + r")(?![0-9]|[.,][0-9])" + after
    spots = [m.span(1) for m in re.finditer(pattern, words)]
    return next((s for s in spots if s not in (used or [])), spots[0] if spots else None)


def figure_in(shown: str, words: str) -> bool:
    return find_figure(shown, words) is not None


def around(words: str, spot: tuple[int, int], width: int = 30) -> str:
    """The figure with a few words either side, cut at spaces."""
    a, b = spot
    left, right = words[max(0, a - width):a], words[b:b + width]
    if a > width and " " in left:
        left = left[left.index(" ") + 1:]
    if b + width < len(words) and " " in right:
        right = right[:right.rindex(" ")]
    return (left + words[a:b] + right).strip()


@action("record_correction", "Record a dated correction to a finding.", [
    P("finding", "str"), P("date", "date"), P("kind", "enum", values=("corrected", "retired")),
    P("text", "text"), P("doc", "path")], refs={"finding": "Finding"})
def record_correction(g, p, root):
    not_future(p["date"])
    repo_file(root, p["doc"])
    cid = next_id(g, "Correction", f"{p['finding']}:{p['date']}")
    return [put("Correction", {"id": cid, "date": p["date"], "kind": p["kind"], "text": p["text"], "doc": p["doc"],
                               "cancels": g.into("VALIDATES", p["finding"]),
                               "finding_digest": g.get("Finding", p["finding"])["digest"]}),
            link("CORRECTS", cid, p["finding"])]


@action("link_preregistration", "Say that a finding answers a pre-registered test.", [
    P("finding", "str"), P("preregistration", "path")],
    refs={"finding": "Finding", "preregistration": "Preregistration"})
def link_preregistration(g, p, root):
    return [link("TESTS", p["finding"], p["preregistration"])]


RERUN = ("recomputed_from_dataset", "rerun_from_source")
CITATION = ("citation_reread",)


def same_data(v: dict, f: dict) -> bool:
    """Whether a rerun was made on the files, figure rules and caveats the finding has now. One
    recorded before 23 December 2026 carries no data digest, so it cannot show that and is stale."""
    return "data_digest" in v and v["data_digest"] == f.get("data_digest")


def retired(g: Graph, fid: str) -> bool:
    """A correction retired this finding and its words have not changed since."""
    now = g.get("Finding", fid)["digest"]
    return any(c["kind"] == "retired" and c.get("finding_digest") == now
               for c in (g.get("Correction", k) for k in g.into("CORRECTS", fid)))


def current_checks(g: Graph, fid: str) -> tuple[list[dict], list[dict]]:
    """All checks of a finding by name, and those still current: made on its present text (a rerun
    also on its present data and caveats), and not followed by a correction. A page's own dated
    notice carries only a day, so a check made the same day counts; a correction recorded by an
    action names the checks it cancels, so the order within a day is kept."""
    f = g.get("Finding", fid)
    checks = [g.get("Validation", v) for v in g.into("VALIDATES", fid)]
    checks = [v for v in checks if v["scope"] == "finding"]
    corrections = [g.get("Correction", c) for c in g.into("CORRECTS", fid)]
    corrected = max((c["date"] for c in corrections), default="")
    cancelled = {v for c in corrections for v in c.get("cancels", [])}
    current = [v for v in checks if v.get("finding_digest") == f["digest"] and v["date"] >= corrected
               and v["id"] not in cancelled and (v["method"] not in RERUN or same_data(v, f))]
    return checks, current


def tier(g: Graph, fid: str) -> str | None:
    """full: a passing rerun of its figures and a passing reread of its cited source, both current.
    single: one of the two passes and the other is recorded as not possible, with the reason.
    None: neither."""
    _, cur = current_checks(g, fid)
    rerun, cite = latest(cur, RERUN), latest(cur, CITATION)
    if rerun == "pass" and cite == "pass":
        return "full"
    if (rerun, cite) in (("pass", "not_possible"), ("not_possible", "pass")):
        return "single"
    return None


def _order(v: dict) -> tuple[str, int]:
    """Date, then the running number next_id gave it, so the later of two same-day checks wins."""
    tail = v["id"].rsplit(":", 1)[-1]
    return v["date"], int(tail) if tail.isdigit() else 0


def latest(checks: list[dict], methods: tuple[str, ...]) -> str | None:
    """The result of the most recent current check by one of these methods. A later failure
    takes away an earlier pass; a later pass restores it."""
    mine = [v for v in checks if v["method"] in methods]
    return max(mine, key=_order)["result"] if mine else None


def publishable(g: Graph, fid: str) -> list[str]:
    """Reasons a finding may not go into a post; empty when it may. The bar is a passing rerun of its
    figures plus a passing reread of its cited source; one alone counts only where the other is
    recorded as not possible, and the finding then carries the lower tier."""
    f = g.get("Finding", fid)
    why = []
    if f["label"] == "unverified":
        why.append("labelled unverified")
    if retired(g, fid):
        why.append("retired, and not reworded since")
    checks, cur = current_checks(g, fid)
    if not checks:
        why.append("no check of this finding by name")
    elif tier(g, fid) is None:
        # The newest pass of each kind says why it no longer counts; older ones have been replaced.
        passed = [v for v in checks if v["result"] == "pass"]
        newest = [max(mine, key=_order) for mine in ([v for v in passed if v["method"] in m] for m in (RERUN, CITATION)) if mine]
        stale = [v for v in newest if v not in cur]
        if any(v.get("finding_digest") != f["digest"] for v in stale):
            why.append("its text changed after the last passing check")
        elif any(v["method"] in RERUN and not same_data(v, f) for v in stale) and latest(cur, RERUN) is None:
            why.append("its data, figure rules or caveats changed after the last passing rerun")
        elif stale:
            why.append("corrected after the last passing check")
        for methods, what in ((RERUN, "rerun of its figures"), (CITATION, "reread of its cited source")):
            last = latest(cur, methods)
            if last not in ("pass", "not_possible"):
                why.append(f"its latest {what} failed" if last == "fail" else
                           f"its latest {what} did not find its figures in the text" if last == "not_stated" else
                           f"no passing {what}, and none recorded as not possible")
    sourced = bool(g.out("STATED_IN", fid)) or any(g.out("FROM_SOURCE", d) for d in g.out("DRAWS_ON", fid))
    if not sourced:
        why.append("no source behind any of its datasets")
    return why


@action("attach_claim_to_post", "Say that a draft post states a finding. Refused unless the finding is "
        "labelled, rerun and reread against its cited source since it last changed (or one of the two where "
        "the other is recorded as not possible), uncorrected since, and sourced.", [
    P("post", "path"), P("finding", "str")], refs={"post": "PostDraft", "finding": "Finding"})
def attach_claim_to_post(g, p, root):
    if g.get("PostDraft", p["post"])["status"] != "draft":
        raise PreconditionError("the post is no longer a draft")
    why = publishable(g, p["finding"])
    if why:
        raise PreconditionError(f"{p['finding']} cannot go into a post: " + "; ".join(why))
    return [link("STATES", p["post"], p["finding"])]


@action("approve_post", "The owner approves a draft for publication. Publishing happens outside this tool.", [
    P("post", "path")], refs={"post": "PostDraft"})
def approve_post(g, p, root):
    post = dict(g.get("PostDraft", p["post"]))
    claims = g.out("STATES", p["post"])
    if not claims:
        raise PreconditionError("the post states no checked finding")
    for fid in claims:
        why = publishable(g, fid)
        if why:
            raise PreconditionError(f"{fid}: " + "; ".join(why))
    post["status"] = "approved_by_owner"
    return [put("PostDraft", post)]
