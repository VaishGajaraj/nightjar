"""Build the main graph's base layer from files already committed in the repository.

Nothing here invents a record. Every object comes from a committed file: the site's
view files (findings, their datasets, corrections), the Sudan radar study's source and
event tables, the validation logs, pre-registrations and draft posts. Where a file
names a source in free text, ``SOURCE_ALIASES`` maps the text to one source id; a name
with no entry stops the build, so a person decides each mapping once.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path

from .aid import ingest_aid
from .graph import Graph, digest

# Free-text source names used in site/views/*.json, each mapped to source ids.
# "@rows" means the dataset itself is a table of sources (one per row).
SOURCE_ALIASES: dict[str, list[str]] = {
    "PERSIANN-CDR and CMORPH-CDR (NOAA)": ["noaa-persiann-cdr", "noaa-cmorph-cdr"],
    "GHCN-Daily (NOAA NCEI)": ["noaa-ghcn-daily"],
    "VIIRS active fire files (NOAA, on AWS)": ["noaa-viirs-efire"],
    "VIIRS active fire files (NOAA), a US State Department village list and Google Open Buildings":
        ["noaa-viirs-efire", "state-darfur-villages-2010", "google-open-buildings-v3"],
    "UCDP Georeferenced Event Dataset 26.1": ["ucdp-ged-26.1"],
    "Sentinel-1 on Microsoft Planetary Computer": ["mpc-sentinel-1-grd"],
    "Microsoft Planetary Computer, Sentinel-1 GRD catalogue": ["mpc-sentinel-1-grd"],
    "Microsoft Planetary Computer (Sentinel-1)": ["mpc-sentinel-1-grd"],
    "Sentinel-1 and Sentinel-2 catalogues, Microsoft Planetary Computer": ["mpc-sentinel-1-grd", "mpc-sentinel-2-l2a"],
    "adsb.lol open flight-tracking archive": ["adsb-lol"],
    "Overture Maps release 2026-12-16.0": ["overture-2026-12-16.0"],
    "footage geolocated by Bellingcat and the Centre for Information Resilience": ["bellingcat-geolocations", "cir-geolocations"],
    "NASA Alaska Satellite Facility catalogue (NISAR)": ["asf-nisar"],
    "Natural Earth populated places": ["natural-earth-populated-places"],
    "GHSL population grid": ["ghsl-pop-r2023a"],
    "Published investigations, read and logged in this repository": ["@rows"],
    "ForeignAssistance.gov, US Department of State (constant 2025 dollars)": ["foreignassistance-gov-usg-sector"],
    "Sentinel-1 radar (Microsoft Planetary Computer) and FAO harvest reports": ["mpc-sentinel-1-rtc", "fao-cfsam-sudan"],
    "Sentinel-1 radar (Microsoft Planetary Computer) and ESA WorldCover 2020": ["mpc-sentinel-1-rtc", "esa-worldcover-2020"],
}

# The data catalogues and archives above. Kind and name only: no address is written
# here that was not read in a committed file.
CATALOGUES: dict[str, tuple[str, str]] = {
    "noaa-persiann-cdr": ("PERSIANN-CDR daily precipitation", "NOAA"),
    "noaa-cmorph-cdr": ("CMORPH-CDR daily precipitation", "NOAA"),
    "noaa-ghcn-daily": ("GHCN-Daily station records", "NOAA NCEI"),
    "noaa-viirs-efire": ("VIIRS Enterprise Active Fire v1r2 on AWS", "NOAA"),
    "state-darfur-villages-2010": ("Darfur Damaged and Destroyed Villages, December 2010", "US Department of State"),
    "google-open-buildings-v3": ("Open Buildings v3", "Google"),
    "ucdp-ged-26.1": ("UCDP Georeferenced Event Dataset 26.1", "Uppsala Conflict Data Program"),
    "mpc-sentinel-1-grd": ("Sentinel-1 GRD catalogue on Microsoft Planetary Computer", "Microsoft; data from ESA Copernicus"),
    "mpc-sentinel-2-l2a": ("Sentinel-2 catalogue on Microsoft Planetary Computer", "Microsoft; data from ESA Copernicus"),
    "adsb-lol": ("adsb.lol open flight-tracking archive", "adsb.lol"),
    "overture-2026-12-16.0": ("Overture Maps release 2026-12-16.0", "Overture Maps Foundation"),
    "bellingcat-geolocations": ("Footage geolocated by Bellingcat", "Bellingcat"),
    "cir-geolocations": ("Footage geolocated by the Centre for Information Resilience", "Centre for Information Resilience"),
    "asf-nisar": ("NISAR catalogue at the Alaska Satellite Facility", "NASA ASF"),
    "mpc-sentinel-1-rtc": ("Sentinel-1 terrain-corrected radar on Microsoft Planetary Computer", "Microsoft; data from ESA Copernicus"),
    "fao-cfsam-sudan": ("FAO Crop and Food Supply Assessment Mission reports on Sudan", "FAO"),
    "esa-worldcover-2020": ("ESA WorldCover 2020 land cover map", "European Space Agency"),
    "ghsl-pop-r2023a": ("GHSL population grid GHS-POP R2023A", "European Commission Joint Research Centre"),
    "natural-earth-populated-places": ("Natural Earth populated places", "Natural Earth"),
    # The same id as aid.FA_SOURCE: aid's ingest later replaces it with the full provenance.
    "foreignassistance-gov-usg-sector": ("ForeignAssistance.gov USG sector summary", "US Department of State, ForeignAssistance.gov"),
}

SUDAN_SOURCES = "sudan_radar/data/sources.csv"
EVENT_FILES = ("sudan_radar/data/events_yale_hrl_2024.csv", "sudan_radar/data/events_yale_hrl_kutum_oct2024.csv",
               "sudan_radar/data/controls_placebo_2020.csv", "sudan_radar/data/controls_placebo_2021.csv",
               "sudan_radar/data/controls_placebo_kutum_2021.csv", "sudan_radar/data/controls_placebo_kutum_2022.csv")
SAME_SITE = re.compile(r"same sites? as (\S+?)[\s,)]")
MONTHS = "January February March April May June July August September October November December".split()
LONG_DATE = re.compile(r"\b(\d{1,2}) (" + "|".join(MONTHS) + r") (20\d\d)\b")
ISO_DATE = re.compile(r"\b(20\d\d-\d\d-\d\d)\b")


def tracked(root: Path, *patterns: str) -> list[str]:
    out = subprocess.run(["git", "ls-files", *patterns], cwd=root, capture_output=True, text=True, check=True).stdout
    return sorted(line for line in out.splitlines() if line)


def read_csv(root: Path, rel: str) -> list[dict]:
    text = (root / rel).read_text(encoding="utf-8")
    return list(csv.DictReader(io.StringIO("\n".join(l for l in text.splitlines() if not l.startswith("#")))))


def first_heading(root: Path, rel: str) -> str:
    for line in (root / rel).read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return rel


def latest_date(text: str) -> str | None:
    days = set(ISO_DATE.findall(text))
    days |= {f"{y}-{MONTHS.index(m) + 1:02d}-{int(d):02d}" for d, m, y in LONG_DATE.findall(text)}
    return max(days) if days else None


def finding_digest(props: dict) -> str:
    return digest({k: props.get(k) for k in ("text", "label", "scope")})


def dataset_paths(ds: dict) -> list[str]:
    return ds["path"] if isinstance(ds["path"], list) else [ds["path"]]


def data_digest(root: Path, view: dict) -> str:
    """Fingerprint of what a rerun depends on: the files a page reads, the rules that turn them
    into figures, and the title and caveats published beside the finding."""
    files = {}
    for ds in view["datasets"]:
        for rel in dataset_paths(ds):
            path = root / rel
            files[rel] = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    return digest({**{k: view.get(k) for k in ("title", "caveats", "datasets", "stats", "checks")}, "files": files})


def add_dataset(g: Graph, root: Path, rel: str, columns: list[str]) -> None:
    rows = None
    if rel.endswith(".csv") and (root / rel).exists():
        rows = len(read_csv(root, rel))
    old = g.get("Dataset", rel)
    cols = sorted(set(columns) | set(old["columns"] if old else []))
    g.put("Dataset", {"path": rel, "columns": cols, "rows": rows})


def ingest(root: Path) -> Graph:
    g = Graph()

    # Sources: the Sudan study's investigations, then the catalogues named by the views.
    url_to_source = {}
    for row in read_csv(root, SUDAN_SOURCES):
        g.put("Source", {"id": row["source_id"], "kind": "investigation", "name": row["title"],
                         "publisher": row["source_org"], "published": row["published"],
                         "url": row["source_url"], "label": row["label"]})
        url_to_source[row["source_url"]] = row["source_id"]
    for sid, (name, publisher) in CATALOGUES.items():
        g.put("Source", {"id": sid, "kind": "data_catalogue", "name": name, "publisher": publisher, "label": "confirmed"})
    add_dataset(g, root, SUDAN_SOURCES, ["source_org", "title", "published", "label"])
    for sid in url_to_source.values():
        g.link("FROM_SOURCE", SUDAN_SOURCES, sid)

    # Areas and events. Events carry ids and windows only.
    for rel in EVENT_FILES:
        rows = read_csv(root, rel)
        add_dataset(g, root, rel, ["event_id", "kind", "window_start", "window_end", "label"])
        for row in rows:
            area = f"SDN/{row['state']}"
            g.put("Area", {"id": "SDN", "level": "country", "name": "Sudan"})
            g.put("Area", {"id": area, "level": "admin1", "name": row["state"]})
            g.put("Event", {"id": row["event_id"], "kind": row["kind"], "window_start": row["window_start"],
                            "window_end": row["window_end"], "label": row["label"], "data_file": rel})
            g.link("IN_AREA", row["event_id"], area)
            g.link("LISTED_IN", row["event_id"], rel)
            g.link("REPORTED_BY", row["event_id"], url_to_source[row["source_url"]])
    for rel in EVENT_FILES:
        for row in read_csv(root, rel):
            same = SAME_SITE.search(row["source_org"] + " ")
            if row["kind"] == "control" and same:
                g.link("CONTROL_FOR", row["event_id"], same.group(1))

    # Pre-registrations and draft posts.
    for rel in tracked(root, "*PREREGISTRATION*.md", "*preregistration*.md"):
        g.put("Preregistration", {"path": rel, "title": first_heading(root, rel)})
    for rel in tracked(root, "posts/drafts/*.md"):
        g.put("PostDraft", {"path": rel, "title": first_heading(root, rel), "status": "draft"})

    # Findings, datasets and corrections from the site's views.
    for rel in tracked(root, "site/views/*.json"):
        view = json.loads((root / rel).read_text(encoding="utf-8"))
        f = view["finding"]
        props = {"id": view["id"], "tool": view["tool"], "title": view["title"], "text": f["text"],
                 "label": f["label"], "scope": f.get("scope"), "caveats": view.get("caveats", []), "doc": f["from"]}
        props["digest"] = finding_digest(props)
        props["data_digest"] = data_digest(root, view)
        g.put("Finding", props)
        for ds in view["datasets"]:
            for path in dataset_paths(ds):
                add_dataset(g, root, path, ds.get("columns", []))
                g.link("DRAWS_ON", view["id"], path)
                for name in [n.strip() for n in ds.get("source", "").split(";") if n.strip()]:
                    if name not in SOURCE_ALIASES:
                        raise KeyError(f"{rel}: source {name!r} has no entry in SOURCE_ALIASES; map it once by hand")
                    for sid in SOURCE_ALIASES[name]:
                        if sid == "@rows":
                            # Only the rows the finding rests on, when the view names them;
                            # otherwise every row of the table.
                            rows = ds.get("rows")
                            for target in g.out("FROM_SOURCE", path):
                                if rows is None or target in rows:
                                    g.link("STATED_IN", view["id"], target)
                            missing = set(rows or []) - set(g.out("FROM_SOURCE", path))
                            if missing:
                                raise KeyError(f"{rel}: rows {sorted(missing)} are not in {path}")
                        else:
                            g.link("FROM_SOURCE", path, sid)
        for i, n in enumerate(sorted(view.get("notices", []), key=lambda n: n["date"]), 1):
            cid = f"{view['id']}:{n['date']}:{i}"
            g.put("Correction", {"id": cid, "date": n["date"], "kind": n["kind"], "text": n["text"], "doc": n["from"]})
            g.link("CORRECTS", cid, view["id"])
        doc_text = (root / f["from"]).read_text(encoding="utf-8") if (root / f["from"]).exists() else ""
        for pre in g.all("Preregistration"):
            if Path(pre).name in doc_text:
                g.link("TESTS", view["id"], pre)

    # Validation logs: a log covers a finding when the log's opening lines name the
    # folder the finding's write-up sits in. That is an area-level check, not a check
    # of the finding by name, and is recorded as such.
    for rel in tracked(root, "*VALIDATION.md"):
        text = (root / rel).read_text(encoding="utf-8")
        head = "\n".join(text.splitlines()[:8])
        when = latest_date(text)
        if when is None:
            continue
        for fid, fp in g.all("Finding").items():
            top = fp["doc"].split("/")[0]
            if f"`{top}/" in head or f"`{fp['doc']}`" in head or rel.split("/")[0] == top:
                vid = f"{fid}:log:{rel}"
                g.put("Validation", {"id": vid, "date": when, "method": "validation_log", "result": "area_checked",
                                     "scope": "area", "doc": rel,
                                     "note": f"{rel} covers {top}/; it does not name this finding."})
                g.link("VALIDATES", vid, fid)

    # Outside research on rebuilding US aid (aid_rebuild/data): claims, channels, cases, lessons.
    ingest_aid(g, root)
    return g
