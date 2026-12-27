"""The ontology's types, declared once.

Every object and link that enters the graph is checked against these declarations:
unknown properties are refused (no untyped blobs), required properties must be
present, enums are closed, and no text may carry a coordinate. ``to_pg`` writes the
same declarations in Omnigraph's ``.pg`` syntax so the design can be tried there
without a second, drifting copy.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from hcommon.safety import FORBIDDEN_KEYS, assert_no_coordinates_in_text

LABELS = ("confirmed", "likely", "unverified")
SOURCE_KINDS = ("investigation", "data_catalogue", "official", "reference",
                "news", "advocacy", "analysis", "doctrine", "law", "history")
# Sector facet for aid channels: ForeignAssistance.gov's US categories (the current
# Standardized Program Structure), plus "multi" for a whole-country program.
AID_SECTORS = ("peace_security", "democracy_governance", "health", "education_social", "economic_development",
               "environment", "humanitarian", "program_support", "multi_sector", "multi")
DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL = re.compile(r"^https://\S+$")
PATH = re.compile(r"^[\w./-]+$")
SLUG = re.compile(r"^[a-z0-9][a-z0-9:._/-]*$")


@dataclass(frozen=True)
class Prop:
    name: str
    kind: str  # str, text, int, float, date, url, path, enum, list
    required: bool = True
    values: tuple[str, ...] = ()  # for enum
    key: bool = False
    doc: str = ""


@dataclass(frozen=True)
class ObjectType:
    name: str
    doc: str
    props: tuple[Prop, ...]

    @property
    def key(self) -> Prop:
        return next(p for p in self.props if p.key)

    def prop(self, name: str) -> Prop | None:
        return next((p for p in self.props if p.name == name), None)


@dataclass(frozen=True)
class LinkType:
    name: str
    source: str
    target: str
    doc: str
    min_out: int = 0  # how many of this link each source object must have
    max_out: int | None = None  # None: any number
    props: tuple[Prop, ...] = field(default_factory=tuple)


def P(name, kind, required=True, values=(), key=False, doc=""):
    return Prop(name, kind, required, tuple(values), key, doc)


OBJECTS: dict[str, ObjectType] = {o.name: o for o in [
    ObjectType("Source", "Where a fact comes from: a published investigation, a data catalogue or archive, an official document.", (
        P("id", "str", key=True),
        P("kind", "enum", values=SOURCE_KINDS),
        P("name", "text"),
        P("publisher", "text", required=False),
        P("published", "date", required=False),
        P("url", "url", required=False),
        P("label", "enum", values=LABELS),
    )),
    ObjectType("Dataset", "One committed file of results or inputs in this repository.", (
        P("path", "path", key=True),
        P("columns", "list", doc="Columns a finding reads; never a coordinate column."),
        P("rows", "int", required=False),
    )),
    ObjectType("Area", "A country or first-level region, by name. Never a point or a shape.", (
        P("id", "str", key=True, doc="ISO3 code, ISO3/region name, REGION/name, or GLOBAL."),
        P("level", "enum", values=("country", "admin1", "region", "global")),
        P("name", "text"),
    )),
    ObjectType("Event", "A dated harm or control window that a monitor published. Ids only; positions stay outside the repository.", (
        P("id", "str", key=True),
        P("kind", "enum", values=("burned", "razed", "control")),
        P("window_start", "date"),
        P("window_end", "date"),
        P("label", "enum", values=LABELS),
        P("data_file", "path"),
    )),
    ObjectType("Finding", "A stated result: one sentence or paragraph with a label and a scope.", (
        P("id", "str", key=True),
        P("tool", "text"),
        P("title", "text"),
        P("text", "text"),
        P("label", "enum", values=LABELS),
        P("scope", "text", required=False),
        P("caveats", "list", required=False),
        P("doc", "path", doc="The write-up the finding is stated in."),
        P("digest", "str", doc="Hash of text, label and scope; a validation is stale when it changes."),
        P("data_digest", "str", required=False, doc="Hash of the page's title, caveats, dataset rules and figures, and of every file it reads; a rerun is stale when it changes."),
    )),
    ObjectType("Correction", "A dated change to a finding's wording or numbers.", (
        P("id", "str", key=True),
        P("date", "date"),
        P("kind", "enum", values=("corrected", "retired")),
        P("text", "text"),
        P("doc", "path"),
        P("cancels", "list", required=False, doc="The checks that existed when an action recorded this; none of them counts any more."),
        P("finding_digest", "str", required=False, doc="The finding's digest when an action recorded this; a retired finding stays out until its words change."),
    )),
    ObjectType("Validation", "A check of a finding against its data or sources, with a result.", (
        P("id", "str", key=True),
        P("date", "date"),
        P("method", "enum", values=("recomputed_from_dataset", "rerun_from_source", "citation_reread", "validation_log")),
        P("result", "enum", values=("pass", "fail", "not_stated", "area_checked", "not_possible"),
          doc="not_possible: this kind of check cannot be done for this finding; the note says why."),
        P("scope", "enum", values=("finding", "area"), doc="area: a log that covers a whole folder, not this finding by name."),
        P("note", "text"),
        P("doc", "path", required=False),
        P("finding_digest", "str", required=False, doc="The finding's digest when it was checked."),
        P("data_digest", "str", required=False, doc="The finding's data digest when it was checked."),
    )),
    ObjectType("Preregistration", "A test fixed in writing before the data was read.", (
        P("path", "path", key=True),
        P("title", "text"),
    )),
    ObjectType("PostDraft", "An unpublished post. Publishing is never an action here.", (
        P("path", "path", key=True),
        P("title", "text"),
        P("status", "enum", values=("draft", "approved_by_owner")),
    )),
    ObjectType("Claim", "One sourced statement from outside research (aid_rebuild/): a fact, or a lesson a source states.", (
        P("id", "str", key=True),
        P("text", "text"),
        P("kind", "enum", values=("fact", "lesson")),
        P("label", "enum", values=LABELS, doc="confirmed: read today in the primary page; likely: reputable secondary or consistent sources."),
        P("period", "text"),
        P("sector", "text", required=False),
        P("quote", "text", required=False),
        P("note", "text", required=False),
        P("rechecked", "date", required=False, doc="Day a second reader reopened the source and compared the claim."),
        P("recheck_result", "enum", required=False, values=("pass", "corrected", "partial", "fail"),
          doc="corrected: the recheck found a detail wrong and the claim text was rewritten to what the page says."),
        P("donor", "str", required=False, doc="For a flow claim: the donor, ISO3 (CHN, USA, AUS ...)."),
        P("flow", "enum", required=False, values=("disbursed", "committed", "pledged", "announced")),
        P("amount_usd", "float", required=False),
        P("years", "text", required=False),
    )),
    ObjectType("Capability", "Something aid needs that is hard to rebuild once lost: staff, partners, data, consent ...", (
        P("id", "str", key=True),
        P("name", "text"),
        P("rebuild_note", "text"),
    )),
    ObjectType("Channel", "One way US aid reached one place: place x sector x mechanism x partner, with its current status.", (
        P("id", "str", key=True),
        P("name", "text"),
        P("sector", "enum", values=AID_SECTORS),
        P("mechanism", "text"),
        P("partner_kind", "enum", values=("ngo", "un_multilateral", "host_government", "us_direct", "dod", "mixed")),
        P("status", "enum", values=("operating", "reduced", "paused", "terminated", "waived", "restarted", "replaced", "not_restarted", "completed")),
        P("since", "text", doc="When the current status began: YYYY, YYYY-MM or YYYY-MM-DD."),
        P("note", "text", required=False),
        P("obl_base", "float", required=False, doc="Measured channels: mean FY2023-FY2024 obligations, constant dollars."),
        P("obl_2025", "float", required=False),
        P("obl_2026_to_date", "float", required=False, doc="Partial fiscal year."),
        P("disb_2024", "float", required=False),
        P("disb_2025", "float", required=False),
        P("change_pct", "float", required=False, doc="FY2025 against the baseline, on the channel's basis."),
        P("basis", "enum", required=False, values=("obligations", "disbursements"),
          doc="What a measured channel's status compares: new obligations, or (MCC compacts) disbursements."),
    )),
    ObjectType("AidChange", "A dated change to a channel: removed, paused, waived, restarted, or another donor's pledge in the gap.", (
        P("id", "str", key=True),
        P("kind", "enum", values=("removed", "paused", "terminated", "waived", "restarted", "reopened", "agreement",
                                   "gap_pledged", "gap_delivered", "reallocated", "not_deployed", "law", "certified",
                                   "completed", "reduced")),
        P("when", "text", doc="YYYY, YYYY-MM or YYYY-MM-DD."),
        P("actor", "text"),
        P("amount_usd", "float", required=False),
        P("note", "text", required=False),
    )),
    ObjectType("Case", "A whole cut-and-return story in one place, used as an analogue.", (
        P("id", "str", key=True),
        P("title", "text"),
        P("removed", "text"),
        P("returned", "text", required=False),
        P("outcome", "enum", values=("returned", "partial", "not_returned")),
        P("first_channel", "text"),
        P("conditions", "list", required=False),
    )),
    ObjectType("Lesson", "A lesson for rebuilding aid, resting on claims; its tier is computed, never stored.", (
        P("id", "str", key=True),
        P("theme", "enum", values=("speed", "sequencing", "people", "local_partners", "monitoring", "coordination",
                                    "data", "authorities_money", "legitimacy")),
        P("text", "text"),
        P("basis", "text"),
    )),
]}

LINKS: dict[str, LinkType] = {l.name: l for l in [
    LinkType("DRAWS_ON", "Finding", "Dataset", "A finding is computed from these committed files.", min_out=1),
    LinkType("FROM_SOURCE", "Dataset", "Source", "A dataset's rows come from these sources."),
    LinkType("STATED_IN", "Finding", "Source", "A finding rests on these outside sources directly."),
    LinkType("CORRECTS", "Correction", "Finding", "", min_out=1, max_out=1),
    LinkType("VALIDATES", "Validation", "Finding", "", min_out=1, max_out=1),
    LinkType("REPORTED_BY", "Event", "Source", "The monitor that published the event.", min_out=1, max_out=1),
    LinkType("IN_AREA", "Event", "Area", "", min_out=1, max_out=1),
    LinkType("CONTROL_FOR", "Event", "Event", "A control window over the same site as a reported event.", max_out=1),
    LinkType("LISTED_IN", "Event", "Dataset", "The committed file that lists the event.", min_out=1, max_out=1),
    LinkType("TESTS", "Finding", "Preregistration", "The finding answers a pre-registered test."),
    LinkType("STATES", "PostDraft", "Finding", "A draft post states this finding."),
    LinkType("CLAIM_FROM", "Claim", "Source", "The source the claim was read in.", min_out=1, max_out=1),
    LinkType("CLAIM_ABOUT", "Claim", "Area", "Places the claim is about."),
    LinkType("DISAGREES", "Claim", "Claim", "Another claim that gives a different figure or verdict."),
    LinkType("CHANNEL_IN", "Channel", "Area", "", min_out=1, max_out=1),
    LinkType("NEEDS", "Channel", "Capability", "What restarting this channel depends on."),
    LinkType("CHANNEL_EVIDENCE", "Channel", "Claim", "Claims that show the channel and its status. A channel needs this or MEASURED_IN."),
    LinkType("MEASURED_IN", "Channel", "Dataset", "The committed table a measured channel's numbers and status come from.", max_out=1),
    LinkType("CHANGE_OF", "AidChange", "Channel", "", min_out=1, max_out=1),
    LinkType("CHANGE_EVIDENCE", "AidChange", "Claim", "", min_out=1),
    LinkType("CASE_IN", "Case", "Area", "", min_out=1, max_out=1),
    LinkType("CASE_OF", "Case", "Channel", "The channels whose history makes up the case.", min_out=1),
    LinkType("SUPPORTED_BY", "Lesson", "Claim", "", min_out=1),
    LinkType("CONTESTED_BY", "Lesson", "Claim", "Claims that cut against the lesson."),
    LinkType("ABOUT_CAPABILITY", "Lesson", "Capability", ""),
    LinkType("DRAWN_FROM", "Lesson", "Case", "Cases the lesson generalises from."),
]}


class SchemaError(ValueError):
    pass


def check_value(otype: str, prop: Prop, value) -> None:
    where = f"{otype}.{prop.name}"
    k = prop.kind
    if k == "list":
        if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
            raise SchemaError(f"{where}: must be a list of strings")
        for v in value:
            assert_no_coordinates_in_text(v, where)
        return
    if k == "int":
        if not isinstance(value, int) or isinstance(value, bool):
            raise SchemaError(f"{where}: must be an integer")
        return
    if k == "float":
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise SchemaError(f"{where}: must be a number")
        return
    if not isinstance(value, str) or not value.strip():
        raise SchemaError(f"{where}: must be non-empty text")
    assert_no_coordinates_in_text(value, where)
    if k == "date" and not DAY.match(value):
        raise SchemaError(f"{where}: {value!r} is not a YYYY-MM-DD date")
    if k == "url" and not URL.match(value):
        raise SchemaError(f"{where}: {value!r} is not an https address")
    if k == "path" and (not PATH.match(value) or value.startswith("/") or ".." in value):
        raise SchemaError(f"{where}: {value!r} is not a repository path")
    if k == "enum" and value not in prop.values:
        raise SchemaError(f"{where}: {value!r} is not one of {', '.join(prop.values)}")


def check_object(otype: str, props: dict) -> str:
    """Check a whole object; return its key."""
    spec = OBJECTS.get(otype)
    if spec is None:
        raise SchemaError(f"no object type {otype!r}")
    for name in props:
        if name.lower() in FORBIDDEN_KEYS:
            raise SchemaError(f"{otype}.{name}: positions never enter the graph")
        if spec.prop(name) is None:
            raise SchemaError(f"{otype} has no property {name!r}; add it to the schema first")
    for prop in spec.props:
        if prop.name not in props or props[prop.name] in (None, "", []):
            if prop.required and prop.kind != "list":
                raise SchemaError(f"{otype}.{prop.name} is required")
            continue
        check_value(otype, prop, props[prop.name])
    return str(props[spec.key.name])


PG_KIND = {"str": "String", "text": "String", "int": "I64", "float": "F64", "date": "Date",
           "url": "String", "path": "String", "list": "[String]", "enum": "String"}


def to_pg() -> str:
    """The schema in Omnigraph's .pg syntax (node/edge declarations, @key, @card)."""
    out = ["// Generated by `python -m hontology export-pg` from ontology/src/hontology/schema.py.",
           "// Do not edit by hand. Not yet loaded into an Omnigraph engine; see ontology/DESIGN.md.", ""]
    for o in OBJECTS.values():
        out.append(f"// {o.doc}")
        fields = []
        for p in o.props:
            kind = PG_KIND[p.kind] + ("" if p.required or p.key else "?")
            marks = " @key" if p.key else ""
            if p.kind == "enum":
                marks += " @check(in [" + ", ".join(f'"{v}"' for v in p.values) + "])"
            fields.append(f"  {p.name}: {kind}{marks}")
        out.append(f"node {o.name} {{\n" + ",\n".join(fields) + "\n}\n")
    for l in LINKS.values():
        card = f" @card({l.min_out}..{'' if l.max_out is None else l.max_out})"
        out.append((f"// {l.doc}\n" if l.doc else "") + f"edge {l.name}: {l.source} -> {l.target}{card}\n")
    return "\n".join(out)
