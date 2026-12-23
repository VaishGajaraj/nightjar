"""Main, branches and merges.

main = the base layer built from committed files (``ingest``) + every merged action's
edits, in order, from ``log/main.jsonl``. Main is always rebuilt, never stored, so a
change anywhere else in the repository (a finding reworded, a source added) flows in
without a sync step, and nothing can edit main except a merged action. ``graph/`` is a
git-ignored copy for reading.

A branch is ``branches/<name>.jsonl``: one line per staged action, with its
parameters, who ran it, the edits it produced and the digest of every object it read.
Merging re-checks policy, refuses a branch whose inputs changed on main since it was
staged (a conflict), reruns each action on today's main and refuses it if the edits
come out different, then appends the lines to main's log.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from . import actions as A
from .graph import Graph, digest
from .ingest import ingest
from .policy import decide

NAME_OK = set("abcdefghijklmnopqrstuvwxyz0123456789-_.")


class Refused(ValueError):
    pass


class Store:
    def __init__(self, root: Path, home: Path | None = None) -> None:
        self.root = root
        self.home = home or root / "ontology"
        self.log = self.home / "log" / "main.jsonl"
        self.graph_dir = self.home / "graph"
        self.branches = self.home / "branches"

    # ------------------------------------------------------------------ main
    def calls(self, path: Path) -> list[dict]:
        if not path.exists():
            return []
        return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

    def rebuild(self) -> Graph:
        g = ingest(self.root)
        for call in self.calls(self.log):
            g = A.apply(g, call["edits"])
        return g

    def main(self) -> Graph:
        if not hasattr(self, "_main"):
            self._main = self.rebuild()
        return self._main

    def write_main(self, g: Graph) -> None:
        g.save(self.graph_dir)

    def check(self) -> list[str]:
        problems = []
        try:
            built = self.rebuild()
        except ValueError as err:
            return [f"main no longer rebuilds from ingest + log: {err}"]
        problems += built.validate()
        for path in sorted(self.branches.glob("*.jsonl")):
            try:
                self.replay(path.stem, built)
            except (Refused, ValueError) as err:
                problems.append(f"branch {path.stem}: {err}")
        return problems

    # ------------------------------------------------------------------ branches
    def branch_path(self, name: str) -> Path:
        if not name or set(name) - NAME_OK or name == "main":
            raise Refused(f"bad branch name {name!r}")
        return self.branches / f"{name}.jsonl"

    def replay(self, name: str, base: Graph) -> Graph:
        g = base
        for call in self.calls(self.branch_path(name)):
            g = A.apply(g, call["edits"])
        return g

    def stage(self, name: str, action: str, params: dict, role: str) -> dict:
        ok, why = decide(role, action, "branch")
        if not ok:
            raise Refused(f"{role} may not run {action}: {why}")
        main = self.main()
        g = self.replay(name, main)
        edits = A.run(action, params, g, self.root)
        A.apply(g, edits)  # schema and cardinality, before anything is written
        act = A.ACTIONS[action]
        reads = {f"{t}/{params[p]}": main.object_digest(t, params[p]) for p, t in act.refs.items() if p in params}
        call = {"action": action, "params": params, "role": role, "reads": reads, "edits": edits}
        path = self.branch_path(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(call, sort_keys=True, ensure_ascii=False) + "\n")
        return call

    def recheck(self, name: str, role: str) -> list[tuple[str, str, str]]:
        """Stage a fresh rerun of every finding that has figures and no current passing one."""
        main, out = self.main(), []
        for fid in sorted(main.all("Finding")):
            if A.latest(A.current_checks(main, fid)[1], A.RERUN) == "pass":
                continue
            view = json.loads((self.root / "site" / "views" / f"{fid}.json").read_text(encoding="utf-8"))
            if not view.get("stats") and not view.get("checks"):
                continue
            call = self.stage(name, "verify_stats", {"finding": fid, "date": date.today().isoformat()}, role)
            check = next(e["props"] for e in call["edits"] if e["op"] == "put")
            out.append((fid, check["result"], check["note"]))
        return out

    def diff(self, name: str) -> dict:
        main = self.main()
        after = self.replay(name, main)
        added = sorted(k for k in after.objects if k not in main.objects)
        changed = sorted(k for k in after.objects if k in main.objects and after.objects[k] != main.objects[k])
        return {"objects_added": [f"{t}/{k}" for t, k in added],
                "objects_changed": [f"{t}/{k}" for t, k in changed],
                "links_added": [f"{n}: {s} -> {t}" for n, s, t in sorted(after.links - main.links)]}

    def merge(self, name: str, role: str) -> int:
        ok, why = decide(role, "merge", "main")
        if not ok:
            raise Refused(f"{role} may not merge: {why}")
        path = self.branch_path(name)
        staged = self.calls(path)
        if not staged:
            raise Refused(f"branch {name!r} has nothing staged")
        main = self.rebuild()
        conflicts = []
        g = main
        for i, call in enumerate(staged, 1):
            # A branch file is plain text: check each staged call against the policy again, so a
            # hand-edited or old line cannot carry in an action its role may not run.
            ok, why = decide(call.get("role", ""), call["action"], "branch")
            if not ok:
                conflicts.append(f"line {i}: {call.get('role')!r} may not run {call['action']}: {why}")
                continue
            for ref, was in call["reads"].items():
                otype, key = ref.split("/", 1)
                now = main.object_digest(otype, key)
                if now != was:
                    conflicts.append(f"line {i}: {ref} changed on main since it was staged")
            if conflicts:
                continue
            redo = A.run(call["action"], call["params"], g, self.root)
            if redo != call["edits"]:
                conflicts.append(f"line {i}: {call['action']} gives different edits on today's main; restage it")
                continue
            g = A.apply(g, call["edits"])
        if conflicts:
            raise Refused("merge refused, nothing written: " + "; ".join(conflicts))
        with self.log.open("a", encoding="utf-8") as handle:
            for call in staged:
                handle.write(json.dumps({**call, "branch": name, "merged_by": role}, sort_keys=True, ensure_ascii=False) + "\n")
        self._main = g
        path.unlink()
        return len(staged)
