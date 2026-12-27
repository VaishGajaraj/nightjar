"""The public toolkit: verified findings and radar coverage, as answers and as files.

Who it is for: aid analysts, newsroom and open-source researchers, and US and allied
policy staff who need to know two things before they lean on a satellite claim about a
crisis country. Which findings here have been checked (a passing rerun and a cited
source)? And could free satellite radar have seen that country in that quarter at all?

Everything comes from files committed to the repository, at country and quarter level.
Nothing here holds a position, and the leave-out list in ``ontology/public.json`` is
applied to every row.

    from hontology.public import Toolkit
    kit = Toolkit(Path("."))
    kit.findings()                 # findings that pass the gate, with sources and checks
    kit.coverage("SDN", "2024 Q1") # was free radar watching Sudan that quarter?
    kit.write(Path("out"))         # findings.json, coverage.csv/json, one JSON file per country
"""

from __future__ import annotations

import copy
import csv
import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

from .queries import claim_context, readiness
from .store import Store

LEDGER = "gapwatch/ledger/ledger.csv"
WORLD = "gapwatch/ledger/world/ledger.csv"
NISAR = "gapwatch/ledger/nisar/countries.csv"
METHOD = "gapwatch/ledger/LEDGER.md"
RULES = "ontology/public.json"
# The ledger's own rules (gapwatch/ledger/LEDGER.md): a place is dark in a quarter when it
# got fewer than 3 passes, and a country is in a dark spell when at least 25% of it was dark.
MIN_PASSES = 3
DARK_SHARE = 0.25
PERIOD = re.compile(r"^\s*(\d{4})\s*-?\s*Q?([1-4])\s*$", re.I)


def parse_period(text: str) -> str:
    """'2024 Q1', '2024Q1', '2024-Q1' or '2024-1' -> '2024 Q1'."""
    m = PERIOD.match(str(text))
    if not m:
        raise ValueError(f"period {text!r} is not like '2024 Q1'")
    return f"{m.group(1)} Q{m.group(2)}"


def _git(root: Path, *args: str) -> str:
    try:
        return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""


def _num(text):
    if text in (None, ""):
        return None
    value = float(text)
    return int(value) if value.is_integer() and "." not in str(text) else value


@dataclass
class Toolkit:
    root: Path

    def __post_init__(self) -> None:
        self.root = Path(self.root).resolve()
        rules = json.loads((self.root / RULES).read_text(encoding="utf-8"))
        self.left_out = rules["exclude"]
        self._codes = {e["iso3"].upper() for e in self.left_out}
        self._names = {n.lower() for e in self.left_out for n in (e["name"], *e.get("also", []))}
        self._named = re.compile(r"\b(?:" + "|".join(re.escape(n) for n in sorted(self._names)) + r")\b", re.I) if self._names else None
        # Countries off the crisis watchlist that the owner asked to add, read from the world
        # ledger (same method and archive); "name" is the short name shown and looked up.
        self.added = {e["iso3"].upper(): e for e in rules.get("also_from_world_ledger", [])}
        self._graph = None
        self._rows: list[dict] | None = None
        self._provenance: dict | None = None

    # ------------------------------------------------------------ the leave-out list
    def allowed(self, row: dict) -> bool:
        code = str(row.get("iso3") or "").upper()
        name = str(row.get("name") or "").lower()
        return code not in self._codes and name not in self._names

    # ------------------------------------------------------------ findings
    @property
    def graph(self):
        if self._graph is None:
            self._graph = Store(self.root).main()
        return self._graph

    def names_a_left_out_place(self, finding: dict) -> bool:
        """Whether anything a finding would publish names a place on the leave-out list."""
        return bool(self._named and self._named.search(json.dumps(finding, ensure_ascii=False)))

    def public_ids(self) -> list[str]:
        """Findings that pass the gate and name no place on the leave-out list."""
        return [f["id"] for f in self.findings()]

    def findings(self) -> list[dict]:
        out = []
        for r in readiness(self.graph):
            if r["tier"] != "full" or r["why_not"]:
                continue
            c = claim_context(self.graph, r["finding"])
            f = {
                **c["finding"],
                "caveats": c["caveats"],
                "sources": [{k: s.get(k) for k in ("name", "publisher", "url")} for s in c["sources"]],
                "checks": [{k: v[k] for k in ("date", "result", "doc")} for v in c["validations"] if not v["stale"]],
                "corrections": [{k: x.get(k) for k in ("date", "text") if k in x} for x in c["corrections"]],
            }
            if not self.names_a_left_out_place(f):
                out.append(f)
        return out

    # ------------------------------------------------------------ coverage
    def _read(self, rel: str) -> list[dict]:
        with open(self.root / rel, encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(line for line in fh if not line.startswith("#")))

    def coverage_rows(self) -> list[dict]:
        """One row per crisis country and quarter: free Sentinel-1 radar, and NISAR where it exists.

        The ledgers' ``passes`` columns are left out: they count every pass over the search
        rectangle, neighbours included, so they are not the country's own passes."""
        if self._rows is None:
            self._rows = self._build_rows()
        return [dict(r) for r in self._rows]

    def _build_rows(self) -> list[dict]:
        nisar = {(r["iso3"], f"{r['year']} Q{r['quarter']}"): r for r in self._read(NISAR)}
        rows = []
        source = [(r, LEDGER) for r in self._read(LEDGER)]
        if self.added:
            source += [(dict(r, name=self.added[r["iso3"]].get("name", r["name"])), WORLD)
                       for r in self._read(WORLD) if r["iso3"] in self.added]
        for r, ledger in source:
            if not self.allowed(r):
                continue
            period = f"{r['year']} Q{r['quarter']}"
            share = _num(r["share_below_minimum"])
            row = {
                "iso3": r["iso3"], "name": r["name"], "period": period,
                "sentinel1_median_passes": _num(r["median"]),
                "sentinel1_share_under_3_passes": share,
                "sentinel1_share_no_pass": _num(r["share_with_none"]),
                "sentinel1_dark": share is not None and share >= DARK_SHARE,
                "satellites": r["platforms"],
                "nisar_share_under_3_passes": None,
                "ledger": ledger,
            }
            n = nisar.get((r["iso3"], period))
            if n:
                row["nisar_share_under_3_passes"] = _num(n["nisar_share_dark"])
            rows.append(row)
        return rows

    def countries(self) -> list[dict]:
        seen = {}
        for r in self.coverage_rows():
            seen.setdefault(r["iso3"], r["name"])
        return [{"iso3": k, "name": v} for k, v in sorted(seen.items(), key=lambda kv: kv[1])]

    def coverage(self, country: str, period: str | None = None) -> dict:
        """Answer 'was free radar watching this country in this quarter?' with its source."""
        want = country.strip().upper()
        rows = [r for r in self.coverage_rows() if r["iso3"] == want or r["name"].upper() == want]
        if not rows:
            raise KeyError(f"{country!r} is not in the crisis ledger (or is on the leave-out list)")
        if period is None:
            return {"country": rows[0]["name"], "iso3": rows[0]["iso3"], "quarters": rows, **self.provenance()}
        p = parse_period(period)
        hit = next((r for r in rows if r["period"] == p), None)
        if hit is None:
            raise KeyError(f"no ledger row for {rows[0]['name']} in {p}; the ledger runs "
                           f"{rows[0]['period']} to {rows[-1]['period']}")
        return {"answer": self.sentence(hit), **hit, **self.provenance()}

    @staticmethod
    def sentence(r: dict) -> str:
        """Answers "Was free radar watching?", in the same words as the site's lookup
        (site/static/lookup.js), so the command line and the page never disagree."""

        def pct(x: float) -> str:
            # as the site writes a share: one decimal under 10%, "0%" only when no land was under
            p = 100 * x
            if p == 0 or p >= 10:
                return f"{p:.0f}%"
            one = f"{p:.1f}"
            return "under 0.1%" if one == "0.0" else (one[:-2] if one.endswith(".0") else one) + "%"

        if r["sentinel1_dark"]:
            head = f"Not well. Free Sentinel-1 radar was dark over {r['name']} in {r['period']}"
        else:
            head = f"Yes. Free Sentinel-1 radar could see {r['name']} in {r['period']}"
        text = (f"{head}: {pct(r['sentinel1_share_under_3_passes'])} of its land got fewer than {MIN_PASSES} passes "
                f"(the ledger calls a country dark at {round(100 * DARK_SHARE)}% or more).")
        if r["nisar_share_under_3_passes"] is not None:
            text += (f" The newer radar satellite NISAR left "
                     f"{pct(r['nisar_share_under_3_passes'])} of the land under {MIN_PASSES}.")
        return text

    def provenance(self) -> dict:
        if self._provenance is None:
            files = [LEDGER, NISAR, METHOD] + ([WORLD] if self.added else [])
            self._provenance = {"source_files": [{"path": f, "commit": _git(self.root, "log", "-1", "--format=%H", "--", f)}
                                                 for f in files],
                                "method": METHOD}
        return copy.deepcopy(self._provenance)

    # ------------------------------------------------------------ files
    def write(self, out: Path, outlines: Path | None = None) -> list[str]:
        """Write the exports into ``out``. Returns the paths written, relative to ``out``."""
        out = Path(out)
        (out / "coverage").mkdir(parents=True, exist_ok=True)
        rows = self.coverage_rows()
        written = []

        def dump(rel, value):
            (out / rel).write_text(json.dumps(value, indent=1, ensure_ascii=False), encoding="utf-8")
            written.append(rel)

        meta = {"commit": _git(self.root, "rev-parse", "HEAD"), **self.provenance(),
                "rules": {"dark_under_passes": MIN_PASSES, "dark_country_share": DARK_SHARE},
                "left_out": [e["name"] for e in self.left_out]}
        dump("findings.json", {"findings": self.findings(), **meta})
        dump("coverage.json", {"rows": rows, **meta})
        dump("countries.json", self.countries())
        with open(out / "coverage.csv", "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        written.append("coverage.csv")
        for c in self.countries():
            dump(f"coverage/{c['iso3']}.json", self.coverage(c["iso3"]))
        if outlines is not None and Path(outlines).exists():
            dump("coverage.geojson", self.geojson(rows, Path(outlines)))
        return written

    def geojson(self, rows: list[dict], outlines: Path) -> dict:
        """Country outlines from Natural Earth (public domain) with each quarter's share as a property."""
        by = {}
        for r in rows:
            by.setdefault(r["iso3"], {"name": r["name"], "quarters": {}})["quarters"][r["period"]] = {
                "sentinel1_share_under_3_passes": r["sentinel1_share_under_3_passes"],
                "sentinel1_dark": r["sentinel1_dark"]}
        feats = []
        for f in json.loads(outlines.read_text(encoding="utf-8"))["features"]:
            p = f["properties"]
            code = next((str(p.get(k)).upper() for k in ("ISO_A3", "ADM0_A3")
                         if len(str(p.get(k) or "")) == 3 and str(p.get(k)) != "-99"), "")
            if code in by:
                feats.append({"type": "Feature", "geometry": f["geometry"],
                              "properties": {"iso3": code, **by[code]}})
        return {"type": "FeatureCollection", "features": feats,
                "attribution": "Outlines: Natural Earth 1:110m (public domain). Shares: gapwatch crisis ledger."}
