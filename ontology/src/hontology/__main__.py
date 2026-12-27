"""python -m hontology <command> ... (run from the repository root)

  rebuild                         build main from committed files + merged log, write ontology/graph/
  check                           fail if graph/ is stale or hand-edited, or a staged branch no longer applies
  export-pg                       write ontology/schema.pg from the schema
  actions                         list the actions and their parameters
  stage BRANCH ACTION JSON [--role agent|owner]
  diff BRANCH
  merge BRANCH [--role reviewer|owner]
  recheck BRANCH                  stage verify_stats for every finding whose last rerun is out of date (its text, data,
                                  figure rules or caveats changed) and print what each one found
  query claim FINDING | ready | source SOURCE | area AREA | search TEXT...

Rebuilding US aid where it was cut (aid_rebuild/):
  query rebuild AREA              channels, history, gap fillers, analogue cases, lessons for one place
                                  (ISO3 such as PHL, REGION/southeast-asia, or GLOBAL)
  query lessons                   every lesson with its computed tier and what contests it
  query channels [STATUS]         every aid channel, optionally only one status (terminated, restarted ...)
  brief AREA                      one-page markdown restart brief for one place (see aidbrief.py)
  briefs DIR                      write the committed briefs (aid_rebuild/briefs/) to DIR

The public toolkit (only findings that pass the gate; country and quarter level):
  findings                        checked findings with their sources and checks
  coverage COUNTRY [PERIOD]       was free radar watching there? e.g. `coverage SDN 2024Q1`
  countries                       the crisis countries the coverage ledger covers
  stretches [COUNTRY]             runs of quarters with too few free radar pictures, longest first
  too-few PERIOD                  every country with too few free radar pictures that quarter
  changes [SINCE]                 each quarter a country started getting too few pictures, or enough again
                                  ("too few": under 3 pictures in the quarter over 25% or more of its land)
  zones                           the sea zones the sea ledger covers (Western Pacific, South China Sea)
  sea ZONE [PERIOD]               one sea zone's quarters, e.g. `sea Z-SCS 2024Q1` or `sea "Taiwan Strait"`
  Add --sea to stretches, too-few or changes for sea zones instead of countries.
  export OUT [--outlines FILE]    write findings.json, coverage.csv/json, coverage/<ISO3>.json
                                  (and coverage.geojson from Natural Earth outlines if given)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from . import aid, aidbrief
from .actions import ACTIONS
from .queries import area_events, claim_context, readiness, search, source_impact
from .public import Toolkit, parse_period
from .schema import to_pg
from .store import Refused, Store


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    role = None
    if "--role" in args:
        i = args.index("--role")
        role = args[i + 1]
        del args[i:i + 2]
    root = Path.cwd()
    store = Store(root)
    if not args:
        print(__doc__)
        return 2
    cmd, rest = args[0], args[1:]
    try:
        return run(cmd, rest, store, root, role)
    except (Refused, ValueError, KeyError) as err:
        print(f"refused: {err}")
        return 1


def run(cmd, rest, store, root, role) -> int:
    show = lambda v: print(json.dumps(v, indent=1, ensure_ascii=False))
    if cmd == "rebuild":
        g = store.rebuild()
        store.write_main(g)
        print(f"{len(g.objects)} objects, {len(g.links)} links, written to ontology/graph/ (git-ignored)")
    elif cmd == "check":
        problems = store.check()
        if not (root / "ontology/schema.pg").exists() or (root / "ontology/schema.pg").read_text(encoding="utf-8") != to_pg():
            problems.append("ontology/schema.pg is stale; run `python -m hontology export-pg`")
        for p in problems:
            print(p)
        return min(len(problems), 100)
    elif cmd == "export-pg":
        (root / "ontology/schema.pg").write_text(to_pg(), encoding="utf-8")
    elif cmd == "actions":
        for a in ACTIONS.values():
            print(f"{a.name}({', '.join(p.name + ('' if p.required else '?') for p in a.params)})\n    {a.doc}")
    elif cmd == "stage":
        show(store.stage(rest[0], rest[1], json.loads(rest[2]), role or "agent"))
    elif cmd == "recheck":
        for fid, result, note in store.recheck(rest[0], role or "agent"):
            print(f"{fid}: {result}\n    {note}")
    elif cmd == "diff":
        show(store.diff(rest[0]))
    elif cmd == "merge":
        print(f"merged {store.merge(rest[0], role or 'reviewer')} action(s)")
    elif cmd in ("findings", "coverage", "countries", "export", "stretches", "too-few", "changes", "sea", "zones"):
        kit = Toolkit(root)
        sea = "--sea" in rest
        rest = [a for a in rest if a != "--sea"]
        if cmd == "findings":
            show(kit.findings())
        elif cmd == "countries":
            show(kit.countries())
        elif cmd == "stretches":
            show(kit.stretches(" ".join(rest) or None, sea=sea))
        elif cmd == "too-few":
            show(kit.too_few(" ".join(rest), sea=sea))
        elif cmd == "zones":
            show(kit.zones())
        elif cmd == "sea":
            words = list(rest)
            period = None
            if words:
                try:
                    period = parse_period(words[-1])
                    words = words[:-1]
                except ValueError:
                    pass
            show(kit.sea(" ".join(words) or None, period))
        elif cmd == "changes":
            show(kit.changes(" ".join(rest) or None, sea=sea))
        elif cmd == "coverage":
            show(kit.coverage(rest[0], " ".join(rest[1:]) or None))
        else:
            outlines = None
            if "--outlines" in rest:
                i = rest.index("--outlines")
                outlines = Path(rest[i + 1])
                del rest[i:i + 2]
            for rel in kit.write(Path(rest[0]), outlines):
                print(rel)
    elif cmd == "brief":
        print(aidbrief.brief(store.main(), rest[0], root))
    elif cmd == "briefs":
        for rel in aidbrief.write_briefs(store.main(), root, Path(rest[0])):
            print(rel)
    elif cmd == "query":
        g = store.main()
        kind, arg = rest[0], " ".join(rest[1:])
        show({"claim": lambda: claim_context(g, arg), "ready": lambda: readiness(g),
              "source": lambda: source_impact(g, arg), "area": lambda: area_events(g, arg),
              "search": lambda: search(g, arg), "rebuild": lambda: aid.rebuild_dossier(g, arg, root),
              "lessons": lambda: aid.lessons(g), "channels": lambda: aid.channel_index(g, arg or None)}[kind]())
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
