"""Build the static site for the tools in this repository from their committed results.

    python site/build.py --out site/_build            # whole site
    python site/build.py --out site/_build --no-map   # skip the country map (offline)
    python site/build.py --check                      # validate the views, write nothing

Each page is one JSON file in ``site/views/`` (see ``site/README.md``). The builder

- reads only the files a view names, and keeps only the columns it names;
- refuses a column or a cell that looks like a position (``hcommon.safety``) and any
  cell that mentions made-up data;
- refuses prose in a view whose numbers are not in the documents the view cites, so a
  figure cannot be typed in by hand;
- stamps every file with its git commit, date and checksum, and lists the commits that
  changed it;
- draws every chart as SVG at build time, so pages work without JavaScript and load
  fast on a phone. ``static/site.js`` only adds tooltips, table sorting and the map's
  quarter slider.

Standard library only. The country map needs Natural Earth's public 110m outlines,
downloaded once into a git-ignored cache; with ``--no-map`` or no network the map is
left out and the page says so. No outline is written into the repository.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import io
import json
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
sys.path.insert(0, str(ROOT / "common" / "src"))
from hcommon.mdtable import table_after  # noqa: E402
from hcommon.safety import FORBIDDEN_KEYS, assert_no_coordinates_in_text  # noqa: E402

LABELS = ("confirmed", "likely", "unverified")
# A notice tells a reader of an old link that the page changed after a check.
NOTICE_KINDS = {"corrected": "Corrected", "retired": "Part retired"}
DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CHECKED = re.compile(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}Z)?$")  # a day, or a UTC time for a same-day re-read
# The same words tools/check_real_data.py looks for (a test holds the two together).
MADE_UP = re.compile(r"(?<![a-z])(simulat\w*|synthetic\w*|made[- ]up|fake\w*|fabricat\w*|dummy|mock(?:ed|s|ing|_\w+)?)\b", re.I)
NUMBER = re.compile(r"(?<![\w.])(\d[\d,]*(?:\.\d+)?)")
NE_110M = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/"
           "geojson/ne_110m_admin_0_countries.geojson")
# Bins for shares (0 to 1). The 25% edge is the ledgers' own "dark spell" rule.
SHARE_EDGES = (0.05, 0.10, 0.25, 0.50, 0.75)
SHARE_BIN_LABELS = ("under 5%", "5 to 10%", "10 to 25%", "25 to 50%", "50 to 75%", "75% or more")


# Set by a public build: a test that drops a row on ontology/public.json's leave-out list.
LEAVE_OUT = None


class ViewError(ValueError):
    """A view that cannot be built honestly."""


def esc(value) -> str:
    return html.escape(str(value), quote=True)


# ---------------------------------------------------------------- git and files

# Answers from git kept for one build: many pages ask about the same file. None outside a build.
GIT_ANSWERS: dict | None = None


def git(*args: str) -> str:
    if GIT_ANSWERS is not None and args in GIT_ANSWERS:
        return GIT_ANSWERS[args]
    try:
        answer = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        answer = ""
    if GIT_ANSWERS is not None:
        GIT_ANSWERS[args] = answer
    return answer


def git_ok(*args: str) -> bool:
    """Whether a git command succeeds, such as ``merge-base --is-ancestor A B``."""
    key = ("ok?",) + args
    if GIT_ANSWERS is not None and key in GIT_ANSWERS:
        return GIT_ANSWERS[key] == "yes"
    try:
        ok = subprocess.run(["git", *args], cwd=ROOT, capture_output=True).returncode == 0
    except FileNotFoundError:
        ok = False
    if GIT_ANSWERS is not None:
        GIT_ANSWERS[key] = "yes" if ok else "no"
    return ok


@dataclass
class FileStamp:
    path: str
    commit: str
    date: str
    sha256: str
    rows: int | None = None

    def as_dict(self) -> dict:
        return {"path": self.path, "commit": self.commit, "date": self.date,
                "sha256": self.sha256, "rows": self.rows}


def stamp(rel: str) -> FileStamp:
    data = (ROOT / rel).read_bytes()
    line = git("log", "-1", "--format=%H|%cs", "--", rel)
    commit, _, day = line.partition("|")
    return FileStamp(rel, commit or "uncommitted", day or "uncommitted",
                     hashlib.sha256(data).hexdigest())


def history(paths: list[str], limit: int = 6) -> list[dict]:
    out = git("log", f"-{limit}", "--format=%H|%cs|%s", "--", *paths)
    rows = []
    for line in out.splitlines():
        commit, day, subject = line.split("|", 2)
        rows.append({"commit": commit, "date": day, "subject": subject})
    return rows


def checked_since(rel: str) -> tuple[str, str]:
    """The commit that set the view's current ``checked`` value (or created the view, when
    it has none), and its time. A later edit that leaves ``checked`` alone, such as a rename
    or a new caption, does not count as re-reading the sources."""

    history = git("log", "--format=%H|%ct", "--", rel).splitlines()
    if not history:
        return "", ""

    def checked_at(commit: str) -> str:
        try:
            return json.loads(git("show", f"{commit}:{rel}") or "{}").get("checked", "")
        except ValueError:
            return ""

    commit, since = history[0].split("|")
    current = checked_at(commit)
    for line in history[1:]:
        older, ts = line.split("|")
        if checked_at(older) != current:
            break
        commit, since = older, ts
    return commit, since


def stale_docs(view: dict, docs: list[str]) -> list[dict]:
    """Cited documents that changed after the page was last checked against them. Such a
    page may now say something its sources no longer do.

    When the page's ``checked`` value is committed, the question is whether the commit that
    set it already held the document as it is now: if the document's last change is not in
    that commit's history, nobody checking the page saw it. This holds however the work was
    merged, and whatever dates the commits carry (a change written on another branch on
    Monday and merged on Wednesday keeps Monday's date). When ``checked`` has just been
    changed and is not yet committed, it is compared by date: a day, or a UTC time such as
    2026-12-24T21:30Z for a second read on the same day."""

    rel_view = f"site/views/{view['id']}.json"
    check_commit, _ = checked_since(rel_view)
    if not check_commit:
        return []
    checked = view.get("checked", "")
    try:
        committed = json.loads(git("show", f"HEAD:{rel_view}") or "{}").get("checked", "")
    except ValueError:
        committed = ""
    out = []
    for rel in docs:
        line = git("log", "-1", "--format=%ct|%cs|%H", "--", rel)
        if not line:
            continue
        ts, day, commit = line.split("|")
        if checked == committed:
            seen = commit == check_commit or git_ok("merge-base", "--is-ancestor", commit, check_commit)
        elif "T" in checked:  # a time of day: anything committed after it was not read
            seen = int(ts) <= int(datetime.strptime(checked, "%Y-%m-%dT%H:%MZ").replace(tzinfo=timezone.utc).timestamp())
        else:
            seen = day <= checked
        if not seen:
            out.append({"path": rel, "date": day, "commit": commit})
    return out


def human_date(day: str) -> str:
    try:
        d = date.fromisoformat(day[:10])
    except ValueError:
        return day
    return f"{d.day} {d.strftime('%b')} {d.year}"


# ---------------------------------------------------------------- datasets

def to_number(text):
    if text is None:
        return None
    if isinstance(text, (int, float)):
        return text
    text = str(text).strip()
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if not math.isfinite(number):  # "nan" is a missing value, never a share of 75% or more
        return None
    return int(number) if number.is_integer() and "." not in text else number


def json_records(value, dotted: str):
    for part in dotted.split(".") if dotted else []:
        value = value[part]
    if isinstance(value, dict) and value and all(isinstance(v, dict) for v in value.values()):
        # a table keyed by name, such as test results: one row per entry, its name as "key"
        return [{"key": k, **v} for k, v in value.items()]
    if not isinstance(value, list):
        raise ViewError(f"records path {dotted!r} is not a list")
    return value


PERIOD = re.compile(r"^(\d{4})\s*Q([1-4])$")


def period_of(row: dict, spec: dict) -> str:
    if "year" in spec:
        return f"{row[spec['year']]} Q{row[spec['quarter']]}"
    match = PERIOD.match(str(row[spec["from"]]))
    if not match:
        raise ViewError(f"cannot read a quarter from {row[spec['from']]!r}")
    return f"{match.group(1)} Q{match.group(2)}"


def every_quarter(periods: list) -> list:
    """The quarters from the first to the last of ``periods``. A quarter no row mentions still
    takes its place on the axis, so a gap in the data looks like a gap. Values that are not
    quarters (years, say) come back as they are."""

    keys = [PERIOD.match(str(p)) for p in periods]
    if not periods or not all(keys):
        return periods
    count = [int(m.group(1)) * 4 + int(m.group(2)) - 1 for m in keys]
    return [f"{n // 4} Q{n % 4 + 1}" for n in range(min(count), max(count) + 1)]


def one_value_each(chart: dict, rows: list[dict], *columns) -> None:
    """Two rows for one mark would draw the later one and hide the earlier."""

    seen = set()
    for row in rows:
        key = tuple(row[c] for c in columns if c)
        if key in seen:
            raise ViewError(f"{chart['title']}: two rows for {', '.join(map(str, key))}")
        seen.add(key)


def matches(row: dict, rule: dict) -> bool:
    value = row.get(rule["column"])
    if "equals" in rule:
        return str(value) == str(rule["equals"])
    if "not_equals" in rule:
        return str(value) != str(rule["not_equals"])
    if "in" in rule:
        return str(value) in {str(v) for v in rule["in"]}
    if "not_in" in rule:
        return str(value) not in {str(v) for v in rule["not_in"]}
    number = to_number(value)
    if not isinstance(number, (int, float)):
        return False
    if "gt" in rule:
        return number > rule["gt"]
    if "gte" in rule:
        return number >= rule["gte"]
    if "lte" in rule:
        return number <= rule["lte"]
    if "lt" in rule:
        return number < rule["lt"]
    raise ViewError(f"unknown filter {rule}")


@dataclass
class Dataset:
    id: str
    path: str
    rows: list[dict]
    columns: list[str]
    stamp: FileStamp
    source: str = ""
    note: str = ""
    stamps: list = field(default_factory=list)  # one per file when a dataset reads several

    def column(self, name: str) -> list:
        return [row.get(name) for row in self.rows]


class Names:
    """ISO3 code to country name, from the ledgers' own name columns."""

    FILES = ("gapwatch/ledger/ledger.csv", "gapwatch/ledger/world/ledger.csv")

    def __init__(self) -> None:
        self.names: dict[str, str] = {}
        for rel in self.FILES:
            path = ROOT / rel
            if path.exists():
                with path.open(encoding="utf-8", newline="") as handle:
                    for row in csv.DictReader(handle):
                        self.names.setdefault(row["iso3"], row["name"])

    def __call__(self, code: str) -> str:
        return self.names.get(code, code)


DERIVE_OPS = ("period", "ratio", "change", "one_minus", "name", "concat", "rename", "split", "first_number")
FIRST_NUMBER = re.compile(r"-?\d[\d,]*(?:\.\d+)?")


def apply_derive(rows: list[dict], ops: list[dict], names) -> list[dict]:
    for op in ops:
        if op.get("op") not in DERIVE_OPS:  # checked even when no row is left to derive
            raise ViewError(f"unknown derive op {op.get('op')!r}")
        for row in rows:
            if op["op"] == "period":
                row[op["out"]] = period_of(row, op)
            elif op["op"] == "ratio":
                num, den = to_number(row.get(op["num"])), to_number(row.get(op["den"]))
                ok = isinstance(num, (int, float)) and isinstance(den, (int, float)) and den
                row[op["out"]] = round(num / den, 4) if ok else None
            elif op["op"] == "change":
                old, new = to_number(row.get(op["from"])), to_number(row.get(op["to"]))
                ok = isinstance(old, (int, float)) and isinstance(new, (int, float)) and old
                row[op["out"]] = round(new / old - 1, 4) if ok else None
            elif op["op"] == "split":
                parts = [x.strip() for x in str(row.get(op["column"], "")).split(op.get("sep", ","), len(op["out"]) - 1)]
                if len(parts) != len(op["out"]):
                    raise ViewError(f"split: {row.get(op['column'])!r} does not have {len(op['out'])} parts")
                row.update(zip(op["out"], parts))
            elif op["op"] == "first_number":
                # "23 (56%)" -> 23: the count in a report cell that also shows its share
                m = FIRST_NUMBER.search(str(row.get(op["column"], "")))
                row[op["out"]] = to_number(m.group(0).replace(",", "")) if m else None
            elif op["op"] == "one_minus":
                value = to_number(row.get(op["column"]))
                row[op["out"]] = round(1 - value, 4) if isinstance(value, (int, float)) else None
            elif op["op"] == "name":
                row[op["out"]] = names(row[op["iso3"]])
            elif op["op"] == "concat":
                row[op["out"]] = op.get("sep", " ").join(str(row[c]) for c in op["columns"])
            elif op["op"] == "rename":
                row[op["out"]] = op["values"].get(str(row.get(op["column"])), row.get(op["column"]))
            else:
                raise ViewError(f"unknown derive op {op['op']!r}")
    return rows


def aggregate(rows: list[dict], spec: dict) -> list[dict]:
    """One row per value of ``by``, with ``sum`` columns added up. A sum over rows that are
    all missing stays missing, so "no data" is never shown as zero."""

    by, cols = spec["by"], spec["sum"]
    groups: dict[tuple, dict] = {}
    for row in rows:
        key = tuple(row.get(b) for b in by)
        out = groups.setdefault(key, {**{b: row.get(b) for b in by}, **{c: None for c in cols}})
        for c in cols:
            value = to_number(row.get(c))
            if isinstance(value, (int, float)):
                out[c] = (out[c] or 0) + value
    result = list(groups.values())
    if spec.get("sort_desc"):
        col = spec["sort_desc"]
        result.sort(key=lambda r: -(r[col] if isinstance(r[col], (int, float)) else float("-inf")))
    return result


def melt(rows: list[dict], spec: dict) -> list[dict]:
    """Wide to long: each column in ``columns`` becomes a row, labelled in ``name`` and
    valued in ``value``, keeping the ``keep`` columns. Column order sets row order."""

    out = []
    for row in rows:
        for col, label in spec["columns"].items():
            out.append({**{k: row.get(k) for k in spec["keep"]}, spec["name"]: label, spec["value"]: row.get(col)})
    return out


def load_dataset(spec: dict, names: Names, loaded: dict[str, Dataset]) -> Dataset:
    # "path" is one committed file, or a list of files with the same columns read as one table
    rels = spec["path"] if isinstance(spec["path"], list) else [spec["path"]]
    rel = " + ".join(rels)
    rows = []
    for one in rels:
        path = ROOT / one
        if not path.exists():
            raise FileNotFoundError(one)
        if git("ls-files", "--error-unmatch", one) == "" and (ROOT / ".git").exists():
            raise ViewError(f"{one} is not tracked by git; only committed results go on the site")
        text = path.read_text(encoding="utf-8")
        if path.suffix == ".md":
            # a table already written up in a committed report, found by its heading
            if "table" not in spec:
                raise ViewError(f"{one}: a Markdown source needs \"table\", the heading above it")
            try:
                rows += table_after(text, spec["table"])
            except (KeyError, ValueError) as exc:
                raise ViewError(f"{one}: {exc}") from exc
        elif path.suffix == ".json":
            rows += [dict(r) for r in json_records(json.loads(text), spec.get("records", ""))]
        else:
            lines = [line for line in text.splitlines() if not line.startswith("#")]
            rows += list(csv.DictReader(io.StringIO("\n".join(lines))))
    if "rows" in spec:
        # ids in the file's first column; the ontology links a finding to its sources by the same list
        first = next(iter(rows[0])) if rows else ""
        absent = set(spec["rows"]) - {r[first] for r in rows}
        if absent:
            raise ViewError(f"{rel}: no row called {', '.join(sorted(absent))}")
        rows = [r for r in rows if r[first] in spec["rows"]]
    if LEAVE_OUT:
        rows = [r for r in rows if not LEAVE_OUT(r)]
    for rule in spec.get("filter", []):
        if "in_dataset" in rule:
            keys = {str(r.get(rule.get("key", rule["column"]))) for r in loaded[rule["in_dataset"]].rows}
            rows = [r for r in rows if str(r.get(rule["column"])) in keys]
        else:
            rows = [r for r in rows if matches(r, rule)]
    rows = apply_derive(rows, spec.get("derive", []), names)
    if "aggregate" in spec:
        rows = aggregate(rows, spec["aggregate"])
    if "melt" in spec:
        rows = melt(rows, spec["melt"])
    rows = apply_derive(rows, spec.get("then_derive", []), names)
    columns = spec["columns"]
    for name in columns:
        if name.lower() in FORBIDDEN_KEYS:
            raise ViewError(f"{rel}: column {name!r} would put a position on the site")
    kept = []
    for row in rows:
        missing = [c for c in columns if c not in row]
        if missing:
            raise ViewError(f"{rel}: no column {missing[0]!r}")
        out = {c: to_number(row[c]) for c in columns}
        for c, value in out.items():
            if isinstance(value, str):
                assert_no_coordinates_in_text(value, f"{rel} column {c}")
                if MADE_UP.search(value):
                    raise ViewError(f"{rel} column {c}: cell mentions made-up data: {value!r}")
        kept.append(out)
    stamps = [stamp(one) for one in rels]
    file_stamp = max(stamps, key=lambda st: st.date)
    file_stamp.rows = len(kept)
    return Dataset(spec["id"], rels[0], kept, columns, file_stamp,
                   spec.get("source", ""), spec.get("note", ""), stamps)


# ---------------------------------------------------------------- formatting

def fmt(value, kind: str = "auto") -> str:
    if value is None or value == "":
        return "no data"
    if kind == "text" or isinstance(value, str):
        return str(value)
    if kind == "pct":
        # the rounding claims are checked with (tools/evidence.py, verify_stats): keep it
        pct = value * 100
        if pct == 0:
            return "0%"
        if pct < 1:
            return f"{pct:.1f}%"
        return f"{pct:.0f}%"
    if kind == "share":
        # a share in a table, chart or map: one decimal under 10%, so a table never says 3%
        # beside text that says 2.9%; a share above zero never prints as 0, and 3.0 prints as 3
        pct = value * 100
        if pct == 0:
            return "0%"
        if pct < 10:
            one = f"{pct:.1f}"
            if one == "0.0":
                return "under 0.1%"
            return (one[:-2] if one.endswith(".0") else one) + "%"
        return f"{pct:.0f}%"
    if kind == "pct1":
        return f"{value * 100:.1f}%"
    if kind == "int":
        return f"{value:,.0f}"
    if kind == "millions":
        return f"{value / 1e6:,.0f} million"
    if kind == "usd_m":
        if abs(value) < 0.5e6:
            # a few thousand dollars, or a small net amount taken back, reads as nothing
            return "under $1M" if value > 0 else "$0M"
        sign = "-" if value < 0 else ""
        return f"{sign}${abs(value) / 1e6:,.0f}M"
    if kind == "change":
        return f"{value * 100:+.0f}%"
    if kind == "points":
        # a change in a share, said in percentage points: 0.27 -> "+27 points"
        p = value * 100
        if round(p, 1) == 0:
            return "0 points"
        return f"{p:+.0f} points" if abs(p) >= 1 else f"{p:+.1f} points"
    if kind == "fall":
        # a fall written as words say it ("fell 40%"); a rise would show as "-12%" and match nothing
        return f"{-value * 100:.0f}%"
    if kind.startswith("num"):
        places = int(kind[3:] or 2)
        return f"{value:,.{places}f}"
    if kind.startswith("signed"):
        return f"{value:+.{int(kind[6:] or 4)}f}"
    if isinstance(value, float):
        return f"{value:,.3g}"
    return f"{value:,}"


def as_shown(value, kind: str = "auto") -> str:
    """A value as a table, chart or map shows it: a "pct" share keeps one decimal under 10%."""
    return fmt(value, "share" if kind == "pct" else kind)


def share_bin(value) -> int | None:
    if not isinstance(value, (int, float)):
        return None
    for index, edge in enumerate(SHARE_EDGES):
        if value < edge:
            return index
    return len(SHARE_EDGES)


def legend_bins(caption: str) -> str:
    items = "".join(f'<li><span class="sw b{i}"></span>{esc(label)}</li>'
                    for i, label in enumerate(SHARE_BIN_LABELS))
    items += '<li><span class="sw na"></span>no data in this ledger</li>'
    return f'<div class="legend"><p class="legend-title">{esc(caption)}</p><ul>{items}</ul></div>'


# ---------------------------------------------------------------- charts

def period_key(text: str):
    match = PERIOD.match(str(text))
    if match:
        return (int(match.group(1)), int(match.group(2)))
    number = to_number(text)
    return (number, 0) if isinstance(number, (int, float)) else (0, str(text))


def scroll_box(inner: str, label: str) -> str:
    """A sideways-scrolling box that keyboard users can reach and scroll with the arrow keys."""

    return f'<div class="scroll" tabindex="0" role="region" aria-label="{esc(label)}">{inner}</div>'


def label_width(chart: dict, labels, least: int) -> int:
    """Room for the longest row label (about 7 px a character at the chart's label size),
    so a long name is not cut off at the left edge. A view can still set label_width."""

    if "label_width" in chart:
        return chart["label_width"]
    longest = max((len(str(x)) for x in labels), default=0)
    return max(least, min(280, 7 * longest + 16))


def svg_open(width: float, height: float, title: str, desc: str, cls: str, min_width: int = 0, y0: float = 0) -> str:
    style = f' style="min-width:{min_width}px"' if min_width else ""
    return (f'<svg class="{cls}" viewBox="0 {y0:.0f} {width:.0f} {height:.0f}" role="img"'
            f' aria-label="{esc(title)}"{style} xmlns="http://www.w3.org/2000/svg">'
            f"<title>{esc(title)}</title><desc>{esc(desc)}</desc>")


def chart_heatmap(chart: dict, data: Dataset) -> tuple[str, list[str], list[list]]:
    row_col, col_col, val_col = chart["row"], chart["col"], chart["value"]
    kind = chart.get("format", "pct")
    one_value_each(chart, data.rows, row_col, col_col)
    cells: dict[tuple[str, str], float] = {}
    for row in data.rows:
        cells[(row[row_col], row[col_col])] = row[val_col]
    periods = every_quarter(sorted({c for _, c in cells}, key=period_key))
    entities = sorted({r for r, _ in cells})
    worst = {e: max((v for (r, _), v in cells.items() if r == e and isinstance(v, (int, float))), default=0)
             for e in entities}
    shown = [e for e in entities if worst[e] >= chart.get("rows_min_peak", -1)]
    shown.sort(key=lambda e: (-worst[e], e) if chart.get("sort", "peak") == "peak" else e)
    hidden = len(entities) - len(shown)
    label_w, cell, gap, top = label_width(chart, shown, 150), 14, 2, 34
    width = label_w + len(periods) * (cell + gap) + 8
    height = top + len(shown) * (cell + gap) + 6
    title = chart["title"]
    parts = [svg_open(width, height, title, chart.get("caption", ""), "chart heatmap",
                      min_width=int(width * 0.9))]
    years_drawn = set()
    for j, p in enumerate(periods):
        year = str(p).split(" ")[0]
        x = label_w + j * (cell + gap)
        if year not in years_drawn:
            years_drawn.add(year)
            parts.append(f'<text class="tick" x="{x}" y="{top - 20}">{esc(year)}</text>'
                         f'<line class="tickline" x1="{x}" x2="{x}" y1="{top - 16}" y2="{top - 4}"/>')
    for i, entity in enumerate(shown):
        y = top + i * (cell + gap)
        parts.append(f'<text class="rowlabel" x="{label_w - 8}" y="{y + cell - 3}">{esc(entity)}</text>')
        for j, p in enumerate(periods):
            value = cells.get((entity, p))
            b = share_bin(value)
            cls = "na" if b is None else f"b{b}"
            tip = f"{entity}, {p}: {as_shown(value, kind)}"
            parts.append(f'<rect class="cell {cls}" x="{label_w + j * (cell + gap)}" y="{y}" width="{cell}"'
                         f' height="{cell}" rx="2" tabindex="-1" data-tip="{esc(tip)}"><title>{esc(tip)}</title></rect>')
    parts.append("</svg>")
    note = ""
    if hidden:
        note = (f'<p class="note">Showing the {len(shown)} of {len(entities)} rows whose worst quarter'
                f' reached {fmt(chart["rows_min_peak"], "pct")}. Every row is in the download.</p>')
    html_out = (scroll_box("".join(parts), chart["title"] + ", scrolls sideways") + f'{note}'
                f'{legend_bins(chart.get("legend", val_col))}')
    headers = [chart.get("row_label", row_col)] + periods
    table = [[e] + [as_shown(cells.get((e, p)), kind) for p in periods] for e in shown]
    return html_out, headers, table


def nice_max(value: float, ticks: int = 4) -> float:
    """The top of an axis with `ticks` equal steps, each a round number."""
    if value <= 0:
        return 1
    raw = value / ticks
    exp = 10 ** math.floor(math.log10(raw))
    for step in (1, 2, 2.5, 5, 10):
        if raw <= step * exp * (1 + 1e-9):
            return round(step * exp * ticks, 12)
    return 10 * exp * ticks


def chart_lines(chart: dict, data: Dataset, markers: Dataset | None) -> tuple[str, list[str], list[list]]:
    x_col, y_col, kind = chart["x"], chart["y"], chart.get("format", "pct")
    facet_col, series_col = chart.get("facet"), chart.get("series")
    facets = sorted({r[facet_col] for r in data.rows}) if facet_col else [None]
    one_value_each(chart, data.rows, facet_col, series_col, x_col)
    xs = every_quarter(sorted({r[x_col] for r in data.rows}, key=period_key))
    values = [r[y_col] for r in data.rows if isinstance(r[y_col], (int, float))]
    lo = min(0, min(values, default=0))
    hi = nice_max(max(values, default=1)) if chart.get("y_max") is None else chart["y_max"]
    out, table = [], []
    small = facet_col is not None
    width, height = (320, 190) if small else (720, 300)
    left, right, top, bottom = 46, 70 if not small else 16, 16, 28
    plot_w, plot_h = width - left - right, height - top - bottom

    def sx(x) -> float:
        return left + (xs.index(x) / max(1, len(xs) - 1)) * plot_w

    def sy(y) -> float:
        return top + plot_h - (y - lo) / (hi - lo) * plot_h

    for facet in facets:
        rows = [r for r in data.rows if facet is None or r[facet_col] == facet]
        series = sorted({r[series_col] for r in rows}) if series_col else [None]
        if len(series) > 3:
            raise ViewError(f"{chart['title']}: more than three series; use a facet")
        title = f"{facet}" if facet is not None else chart["title"]
        parts = [svg_open(width, height, f"{chart['title']}: {title}" if facet else title,
                          chart.get("caption", ""), "chart lines", min_width=0 if small else int(width * 0.85))]
        for k in range(5):
            y_val = lo + (hi - lo) * k / 4
            y = sy(y_val)
            parts.append(f'<line class="grid" x1="{left}" x2="{left + plot_w}" y1="{y:.1f}" y2="{y:.1f}"/>'
                         f'<text class="tick" x="{left - 6}" y="{y + 4:.1f}" text-anchor="end">{esc(fmt(y_val, kind))}</text>')
        if lo < 0:
            parts.append(f'<line class="axis" x1="{left}" x2="{left + plot_w}" y1="{sy(0):.1f}" y2="{sy(0):.1f}"/>')
        quarterly = all(PERIOD.match(str(x)) for x in xs)
        if quarterly:
            # one tick per year, at its first quarter; years thinned to fit
            starts, seen_years = [], set()
            for i, x in enumerate(xs):  # first quarter present in each year
                year = str(x).split(" ")[0]
                if year not in seen_years:
                    seen_years.add(year)
                    starts.append(i)
            every = max(1, math.ceil(len(starts) / (4 if small else 8)))
            ticks = [(i, str(xs[i]).split(" ")[0]) for n, i in enumerate(starts) if n % every == 0]
        else:
            step = max(1, math.ceil(len(xs) / (6 if small else 10)))
            ticks = [(i, str(x)) for i, x in enumerate(xs) if i % step == 0]
            if (len(xs) - 1) % step >= step / 2:  # label the last point only if it has room
                ticks.append((len(xs) - 1, str(xs[-1])))
        for idx, label in ticks:
            parts.append(f'<text class="tick" x="{sx(xs[idx]):.1f}" y="{height - 8}" text-anchor="middle">{esc(label)}</text>')
        if markers is not None and facet is not None:
            for m in markers.rows:
                if m[chart["marker_match"]] == facet and m[chart["marker_x"]] in xs:
                    mx = sx(m[chart["marker_x"]])
                    # past the middle the words go on the left of the line, or the frame cuts them off
                    tx, side = (mx - 4, "end") if mx > left + plot_w / 2 else (mx + 4, "start")
                    parts.append(f'<line class="marker" x1="{mx:.1f}" x2="{mx:.1f}" y1="{top}" y2="{top + plot_h}"/>'
                                 f'<text class="marker-label" x="{tx:.1f}" y="{top + 10}" text-anchor="{side}">{esc(chart["marker_label"])}</text>')
        for s_index, s in enumerate(series):
            # one entry per place on the axis, so the line breaks where a quarter or year has no row
            by_x = {r[x_col]: r[y_col] for r in rows if s is None or r[series_col] == s}
            pts = [(x, by_x.get(x)) for x in xs]
            path, pen = [], "M"
            for n, (x, y) in enumerate(pts):
                if not isinstance(y, (int, float)):
                    pen = "M"
                    continue
                path.append(f"{pen}{sx(x):.1f},{sy(y):.1f}")
                alone = pen == "M" and not (n + 1 < len(pts) and isinstance(pts[n + 1][1], (int, float)))
                if alone:
                    path.append("l0,0")  # a point between two gaps shows as a dot
                pen = "L"
            parts.append(f'<path class="line s{s_index + 1}" d="{" ".join(path)}"/>')
            for x, y in pts:
                if isinstance(y, (int, float)):
                    tip = f"{str(facet) + ', ' if facet is not None else ''}{str(s) + ', ' if s is not None else ''}{x}: {as_shown(y, kind)}"
                    parts.append(f'<circle class="hit" cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="6" data-tip="{esc(tip)}">'
                                 f'<title>{esc(tip)}</title></circle>')
                table.append(["" if facet is None else facet, "" if s is None else s, x, as_shown(y, kind)])
            drawn = [(x, y) for x, y in pts if isinstance(y, (int, float))]
            if s is not None and drawn and not small:  # a small panel has no room; its legend names the lines
                lx, ly = drawn[-1]
                if lx == xs[-1]:
                    parts.append(f'<text class="direct s{s_index + 1}" x="{sx(lx) + 6:.1f}" y="{sy(ly) + 4:.1f}">{esc(s)}</text>')
        parts.append("</svg>")
        block = "".join(parts)
        out.append(f'<div class="multiple"><p class="multiple-title">{esc(facet)}</p>{block}</div>' if small
                   else scroll_box(block, chart["title"] + ", scrolls sideways"))
    wrap = f'<div class="multiples">{"".join(out)}</div>' if small else "".join(out)
    if series_col and len({r[series_col] for r in data.rows}) > 1:
        names = sorted({r[series_col] for r in data.rows})
        wrap += '<div class="legend"><ul>' + "".join(
            f'<li><span class="sw line-sw s{i + 1}"></span>{esc(n)}</li>' for i, n in enumerate(names)) + "</ul></div>"
    headers = [h for h, used in ((chart.get("facet_label", "Group"), facet_col),
                                 (chart.get("series_label", "Series"), series_col)) if used]
    headers += [chart.get("x_label", x_col), chart.get("y_label", y_col)]
    table = [[c for c, used in zip(row[:2], (facet_col, series_col)) if used] + row[2:] for row in table]
    return wrap, headers, table


def chart_bars(chart: dict, data: Dataset) -> tuple[str, list[str], list[list]]:
    cat_col, val_col, kind = chart["category"], chart["value"], chart.get("format", "pct")
    group_col = chart.get("group")
    cats = []
    for r in data.rows:
        if r[cat_col] not in cats:
            cats.append(r[cat_col])
    groups = []
    for r in data.rows:
        g = r[group_col] if group_col else None
        if g not in groups:
            groups.append(g)
    if len(groups) > 3:
        raise ViewError(f"{chart['title']}: more than three groups")
    one_value_each(chart, data.rows, cat_col, group_col)
    values = {(r[cat_col], r[group_col] if group_col else None): r[val_col] for r in data.rows}
    numbers = [v for v in values.values() if isinstance(v, (int, float))]
    # A change can fall as well as rise: with any value below zero the axis runs from -top
    # to +top around a zero line, so falls go left and rises right on one shared scale.
    signed = any(v < 0 for v in numbers)
    hi = chart.get("x_max") or nice_max(max((abs(v) for v in numbers), default=1), 2 if signed else 4)
    lo = -hi if signed else 0
    label_w, bar, gap, top = label_width(chart, cats, 130), 14, 10, 8
    width, right = 640, 60
    left = 60 if signed else 0  # room for the value label at the end of a long fall
    plot_w = width - label_w - right - left

    def xpos(v: float) -> float:
        return label_w + left + plot_w * (v - lo) / (hi - lo)

    x0 = xpos(0)
    group_h = len(groups) * (bar + 2)
    height = top + len(cats) * (group_h + gap) + 24
    # 11 px text on a 640 px drawing is unreadable squeezed onto a phone, so it scrolls instead
    parts = [svg_open(width, height, chart["title"], chart.get("caption", ""), "chart bars",
                      min_width=int(width * 0.85))]
    for k in range(5):
        tick = lo + (hi - lo) * k / 4
        x = xpos(tick)
        parts.append(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="{top}" y2="{height - 20}"/>'
                     f'<text class="tick" x="{x:.1f}" y="{height - 6}" text-anchor="middle">{esc(fmt(tick, kind))}</text>')
    table = []
    for i, c in enumerate(cats):
        y0 = top + i * (group_h + gap)
        parts.append(f'<text class="rowlabel" x="{label_w - 8}" y="{y0 + group_h / 2 + 4:.1f}">{esc(c)}</text>')
        for gi, g in enumerate(groups):
            v = values.get((c, g))
            y = y0 + gi * (bar + 2)
            tip = f"{c}{', ' + str(g) if g else ''}: {as_shown(v, kind)}"
            if isinstance(v, (int, float)):
                w = max(1.5, abs(xpos(v) - x0))
                x = x0 - w if v < 0 else x0
                end, anchor = (x - 5, "end") if v < 0 else (x0 + w + 5, "start")
                parts.append(f'<rect class="bar s{gi + 1}" x="{x:.1f}" y="{y}" width="{w:.1f}" height="{bar}" rx="3"'
                             f' data-tip="{esc(tip)}"><title>{esc(tip)}</title></rect>'
                             f'<text class="value" x="{end:.1f}" y="{y + bar - 3}" text-anchor="{anchor}">{esc(as_shown(v, kind))}</text>')
            else:
                parts.append(f'<text class="value" x="{x0 + 4:.1f}" y="{y + bar - 3}">no data</text>')
            table.append([c] + ([g] if group_col else []) + [as_shown(v, kind)])
    parts.append(f'<line class="axis" x1="{x0:.1f}" x2="{x0:.1f}" y1="{top}" y2="{height - 20}"/></svg>')
    out = scroll_box("".join(parts), chart["title"] + ", scrolls sideways")
    if group_col:
        out += '<div class="legend"><ul>' + "".join(
            f'<li><span class="sw s{i + 1}"></span>{esc(g)}</li>' for i, g in enumerate(groups)) + "</ul></div>"
    headers = [chart.get("category_label", cat_col)] + ([chart.get("group_label", group_col)] if group_col else []) \
        + [chart.get("value_label", val_col)]
    return out, headers, table


# ---------------------------------------------------------------- map

A1 = 1.340264  # Equal Earth projection constants (Savric, Patterson and Jenny 2018)
A2 = -0.081106
A3 = 0.000893
A4 = 0.003796
M = math.sqrt(3) / 2


def equal_earth(lon: float, lat: float) -> tuple[float, float]:
    lam, phi = math.radians(lon), math.radians(lat)
    theta = math.asin(M * math.sin(phi))
    t2 = theta * theta
    t6 = t2 * t2 * t2
    x = 2 * math.sqrt(3) * lam * math.cos(theta) / (3 * (9 * A4 * t6 * t2 + 7 * A3 * t6 + 3 * A2 * t2 + A1))
    y = theta * (A4 * t6 * t2 + A3 * t6 + A2 * t2 + A1)
    return x, -y


class WorldMap:
    """Country paths in the Equal Earth projection, drawn from Natural Earth 110m."""

    def __init__(self, cache: Path, enabled: bool = True) -> None:
        self.paths: dict[str, str] = {}
        self.names: dict[str, str] = {}
        self.boxes: dict[str, tuple] = {}  # code -> (x0, y0, x1, y1, Natural Earth's UN subregion)
        self.error = ""
        self.top, self.bottom = 400.0, 0.0  # vertical extent of the land drawn, to crop the frame
        if not enabled:
            self.error = "the map was switched off for this build"
            return
        target = cache / "ne_110m_admin_0_countries.geojson"
        try:
            if not target.exists():
                cache.mkdir(parents=True, exist_ok=True)
                with urllib.request.urlopen(NE_110M, timeout=60) as response:  # noqa: S310 - fixed public URL
                    target.write_bytes(response.read())
            features = json.loads(target.read_text(encoding="utf-8"))["features"]
        except Exception as exc:  # noqa: BLE001 - any failure means "no map", said on the page
            self.error = f"Natural Earth outlines could not be read ({type(exc).__name__})"
            return
        scale = 160
        for feature in features:
            props = feature["properties"]
            code = ""
            for key in ("ISO_A3", "ADM0_A3"):
                value = str(props.get(key) or "").upper()
                if len(value) == 3 and value != "-99":
                    code = value
                    break
            if not code or code == "ATA" or code in self.paths:
                continue
            geom = feature["geometry"]
            polygons = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
            d = []
            for polygon in polygons:
                for ring in polygon:
                    pts, last = [], None
                    for lon, lat in ring:
                        x, y = equal_earth(lon, lat)
                        p = (round(x * scale + 433, 1), round(y * scale + 200, 1))
                        if p != last:
                            pts.append(p)
                            last = p
                            self.top, self.bottom = min(self.top, p[1]), max(self.bottom, p[1])
                    if len(pts) > 2:
                        d.append("M" + "L".join(f"{x:g},{y:g}" for x, y in pts) + "Z")
            self.paths[code] = "".join(d)
            self.names[code] = props.get("NAME", code)
            xs = [float(v) for part in d for v in re.findall(r"[ML](-?[\d.]+),", part)]
            ys = [float(v) for part in d for v in re.findall(r",(-?[\d.]+)", part)]
            if xs:
                self.boxes[code] = (min(xs), min(ys), max(xs), max(ys), props.get("SUBREGION", ""))

    # Natural Earth's UN subregions, grouped; the US and its allies' Asia-Pacific first
    REGIONS = {"East and Southeast Asia": ("Eastern Asia", "South-Eastern Asia"),
               "Australia and the Pacific islands": ("Melanesia", "Australia and New Zealand"),
               "South and Central Asia": ("Southern Asia", "Central Asia"),
               "North and West Africa": ("Northern Africa", "Western Africa"),
               "Central and East Africa": ("Middle Africa", "Eastern Africa"),
               "South America": ("South America",),
               "Central America and the Caribbean": ("Central America", "Caribbean")}

    def regions(self, width: float) -> dict[str, list[float]]:
        """A box around each region, for the map's region buttons. A country wider than two
        fifths of the map (Russia, or one that crosses the date line) would stretch its
        region's box across the world, so it is left out of the box, not off the map."""

        out = {}
        for label, members in self.REGIONS.items():
            boxes = [b for b in self.boxes.values() if b[4] in members and b[2] - b[0] < width * 0.4]
            if not boxes:
                continue
            x0, y0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
            x1, y1 = max(b[2] for b in boxes), max(b[3] for b in boxes)
            pad = 0.04 * max(x1 - x0, y1 - y0)
            out[label] = [round(x0 - pad, 1), round(y0 - pad, 1), round(x1 - x0 + 2 * pad, 1), round(y1 - y0 + 2 * pad, 1)]
        return out

    def render(self, chart: dict, data: Dataset, names: Names) -> tuple[str, list[str], list[list]]:
        iso_col, period_col, val_col = chart["iso3"], chart["period"], chart["value"]
        kind = chart.get("format", "pct")
        one_value_each(chart, data.rows, iso_col, period_col)
        by_period: dict[str, dict[str, float]] = {}
        for row in data.rows:
            by_period.setdefault(str(row[period_col]), {})[row[iso_col]] = row[val_col]
        periods = sorted(by_period, key=period_key)
        default = str(chart.get("default_period", periods[-1]))
        if default not in by_period:
            raise ViewError(f"{chart['title']}: no rows for the default period {default}")
        table = [[names(code), as_shown(v, kind)] for code, v in sorted(by_period[default].items(), key=lambda kv: names(kv[0]))]
        headers = ["Country", f"{chart.get('legend', val_col)}, {default}"]
        if self.error:
            return (f'<p class="empty">No map on this build: {esc(self.error)}. The table below has every value.</p>',
                    headers, table)
        current = by_period[default]
        y0, y1 = math.floor(self.top) - 4, math.ceil(self.bottom) + 4
        parts = [svg_open(866, y1 - y0, chart["title"], chart.get("caption", ""), "chart map", y0=y0)]
        for code, d in self.paths.items():
            value = current.get(code)
            b = share_bin(value)
            cls = "na" if b is None else f"b{b}"
            name = names(code) if code in names.names else self.names[code]
            tip = f"{name}, {default}: {as_shown(value, kind)}"
            parts.append(f'<path class="country {cls}" data-iso="{esc(code)}" data-name="{esc(name)}" d="{d}"'
                         f' data-tip="{esc(tip)}"><title>{esc(tip)}</title></path>')
        parts.append("</svg>")
        payload = {"periods": periods, "format": "share" if kind == "pct" else kind, "values": by_period, "default": default,
                   "regions": self.regions(866)}
        control = ""
        if len(periods) > 1:
            control = (f'<div class="period-control"><label>Quarter <output>{esc(default)}</output>'
                       f'<input type="range" min="0" max="{len(periods) - 1}" value="{periods.index(default)}"'
                       f' step="1" aria-label="Quarter shown on the map"></label>'
                       f'<button type="button" class="play" aria-pressed="false">Play</button></div>')
        missing = sorted(set(self.paths) - set().union(*[set(v) for v in by_period.values()]))
        note = (f'<p class="note">Use + and − to zoom, or double-click a place; drag to move a zoomed map. '
                + (f'Hatched: no number for that place in any quarter ({len(missing)} of the map\'s outlines). '
                   if missing else '')
                + 'Outlines: Natural Earth 110m (public domain), drawn at build time and not stored in the repository.</p>')
        out = (f'<div class="map-wrap" data-map=\'{esc(json.dumps(payload, separators=(",", ":")))}\'>'
               f'{control}' + scroll_box("".join(parts), chart["title"] + ", scrolls sideways") + f'</div>{note}'
               f'{legend_bins(chart.get("legend", val_col))}')
        return out, headers, table


# ---------------------------------------------------------------- tables and stats

def render_table(spec: dict, data: Dataset, table_id: str) -> str:
    cols = spec["columns"]
    rows = list(data.rows)
    if "sort" in spec:
        key, reverse = spec["sort"].lstrip("-"), spec["sort"].startswith("-")
        present = [r for r in rows if r[key] is not None]
        present.sort(key=lambda r: r[key].lower() if isinstance(r[key], str) else r[key], reverse=reverse)
        rows = present + [r for r in rows if r[key] is None]  # no data last, either way
    limit = spec.get("max_rows")
    cut = len(rows) - limit if limit and len(rows) > limit else 0
    rows = rows[:limit] if limit else rows
    head = "".join(f'<th scope="col"><button type="button" class="sort">{esc(c.get("label", c["col"]))}</button></th>'
                   for c in cols)
    body = []
    for r in rows:
        cells = []
        for c in cols:
            value = r[c["col"]]
            numeric = isinstance(value, (int, float))
            sort_value = value if numeric else ""
            cells.append(f'<td{" class=num" if numeric else ""} data-sort="{esc(sort_value)}">{esc(as_shown(value, c.get("format", "auto")))}</td>')
        body.append("<tr>" + "".join(cells) + "</tr>")
    filter_box = ""
    example = next((r[c["col"]] for r in rows for c in cols if isinstance(r[c["col"]], str) and r[c["col"]]), "")
    if len(rows) > 10:
        filter_box = (f'<label class="filter">Filter rows <input type="search" data-table="{table_id}"'
                      f' placeholder="e.g. {esc(example)}"></label>')
    note = f'<p class="note">Showing {len(rows)} of {len(rows) + cut} rows. Every row is in the download.</p>' if cut else ""
    caption = esc(spec.get("caption", ""))
    return (f'<figure class="table-figure"><figcaption><strong>{esc(spec["title"])}</strong> {caption}</figcaption>'
            f'{filter_box}' + scroll_box(f'<table id="{table_id}" class="data"><thead><tr>{head}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table>', spec["title"] + ", table") + f'{note}'
            f'{source_line(data)}</figure>')


def median(values: list) -> float:
    ordered, n = sorted(values), len(values)
    return ordered[n // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / 2


def where_holds(row: dict, where: dict) -> bool:
    """A stat's `where`: a plain value must be equal, a list means any of these, and a rule
    such as {"lte": 2021} is read as a dataset filter on that column."""
    for column, want in where.items():
        if isinstance(want, list):
            if str(row.get(column)) not in {str(v) for v in want}:
                return False
        elif isinstance(want, dict):
            if not matches(row, {"column": column, **want}):
                return False
        elif str(row.get(column)) != str(want):
            return False
    return True


def stat_value(item: dict, datasets: dict[str, Dataset]):
    """One headline figure from a dataset. `agg` is first (default), min, max, sum, mean, median,
    count or count_distinct. With `ratio` ({"num": col, "den": col, "by": col}) the rows are grouped
    by `by`, each group gives sum(num) / sum(den), and `agg` picks among the groups: the
    area-weighted share of each quarter, then its lowest or highest, for example."""
    data = datasets[item["dataset"]]
    rows = [r for r in data.rows if where_holds(r, item.get("where", {}))]
    agg = item.get("agg", "first")
    if "ratio" in item:
        spec, groups = item["ratio"], {}
        for r in rows:
            num, den = r.get(spec["num"]), r.get(spec["den"])
            if isinstance(num, (int, float)) and isinstance(den, (int, float)):
                pair = groups.setdefault(str(r.get(spec["by"])), [0.0, 0.0])
                pair[0] += num
                pair[1] += den
        values = [a / b for a, b in groups.values() if b]
        if not values:
            raise ViewError(f"stat {item['label']!r}: no groups with a denominator in {data.path}")
        pick = {"max": max, "min": min, "mean": lambda v: sum(v) / len(v), "median": median}
        if agg not in pick:
            raise ViewError(f"stat {item['label']!r}: a ratio over groups needs agg min, max, mean or median")
        return pick[agg](values)
    if agg in ("count", "count_distinct"):
        present = [r.get(item["col"]) for r in rows if r.get(item["col"]) not in (None, "")]
        if not present:
            raise ViewError(f"stat {item['label']!r}: no matching rows in {data.path}")
        return len(present) if agg == "count" else len(set(present))
    values = [r[item["col"]] for r in rows if isinstance(r.get(item["col"]), (int, float))]
    if not values:
        raise ViewError(f"stat {item['label']!r}: no matching value in {data.path}")
    if agg == "first":
        if len(values) != 1:
            raise ViewError(f"stat {item['label']!r}: {len(values)} rows match; narrow 'where'")
        return values[0]
    pick = {"max": max, "min": min, "sum": sum, "count": len, "mean": lambda v: sum(v) / len(v), "median": median}
    if agg not in pick:
        raise ViewError(f"stat {item['label']!r}: unknown agg {agg!r}")
    return pick[agg](values)


def stat_where(item: dict, data: Dataset) -> str:
    """Where in which file a tile's number is, so a reader can find it: the file at its
    commit, the column, and the rows it was taken from."""

    files = " and ".join(f'<a href="{{repo}}/blob/{st.commit}/{esc(st.path)}"><code>{esc(st.path)}</code></a>'
                         for st in data.stamps)
    col = item.get("col", "")
    where = ", ".join(f"{k} = {v}" for k, v in item.get("where", {}).items())
    how = {"sum": "the total of", "mean": "the average of", "median": "the middle value of", "max": "the largest value in",
           "min": "the smallest value in", "count": "the number of rows with a value in", "count_distinct": "how many different values in"}.get(item.get("agg", ""), "")
    part = f", {how} column <code>{esc(col)}</code>" if how else (f", column <code>{esc(col)}</code>" if col else "")
    if "ratio" in item:
        r = item["ratio"]
        part = (f", {how or esc(item.get('agg', ''))} over <code>{esc(r['by'])}</code> of the total of "
                f"<code>{esc(r['num'])}</code> divided by the total of <code>{esc(r['den'])}</code>")
    rows = f" where {esc(where)}" if where else ""
    return f"{files}{part}{rows}"


def render_stats(items: list[dict], datasets: dict[str, Dataset]) -> str:
    tiles = []
    for item in items:
        value = stat_value(item, datasets)
        tiles.append(f'<div class="stat"><p class="stat-value">{esc(fmt(value, item.get("format", "auto")))}</p>'
                     f'<p class="stat-label">{esc(item["label"])}</p>'
                     f'<p class="stat-source">From {stat_where(item, datasets[item["dataset"]])}</p></div>')
    return f'<div class="stats">{"".join(tiles)}</div>'


def source_line(data: Dataset) -> str:
    upstream = f"{esc(data.source)}, processed in this repository. " if data.source else ""
    files = " and ".join(f'<a href="{{repo}}/blob/{st.commit}/{esc(st.path)}"><code>{esc(st.path)}</code></a>'
                         for st in data.stamps)
    word = "Files" if len(data.stamps) > 1 else "File"
    return (f'<p class="source">Source: {upstream}{word} {files}, last changed {esc(human_date(data.stamp.date))}'
            f' (<code>{esc(data.stamp.commit[:7])}</code>).</p>')


def link_terms(text_html: str, terms: list[dict], href: str) -> str:
    """Link the first use of each site term in already-escaped text to its plain definition
    on the how-to-read page. Matches whole words only and never inside a tag or a link."""

    used: set[str] = set()
    pats = sorted(((w, t) for t in terms for w in t.get("match", [])), key=lambda wt: -len(wt[0]))
    if not pats:
        return text_html
    rx = re.compile(r"<a\b.*?</a>|<[^>]+>|(?<![\w-])(" + "|".join(re.escape(w) for w, _ in pats) + r")(?![\w-])",
                    re.IGNORECASE | re.DOTALL)
    by_word = {w.lower(): t for w, t in pats}

    def sub(m: re.Match) -> str:
        word = m.group(1)
        if word is None:
            return m.group(0)
        t = by_word[word.lower()]
        if t["id"] in used:
            return word
        used.add(t["id"])
        return (f'<a class="term" href="{href}#t-{esc(t["id"])}" '
                f'title="{esc(t["means"])}">{word}</a>')

    return rx.sub(sub, text_html)


def words_on_page(page_html: str, terms: list[dict], href: str) -> str:
    """Define, beside the caveats, each site term that shows anywhere in the page's text: chart
    titles, tiles and tables use words like "dark" that the finding's first-use link misses.
    A term is found by its "match" words and its "seen" phrases (a "seen" phrase is a sign of
    the term but too common or too ambiguous to link, such as "Q1" for quarter)."""

    text = html.unescape(re.sub(r"<[^>]+>", " ", page_html))
    found = []
    for t in terms:
        words = list(t.get("match", [])) + list(t.get("seen", []))
        if words and re.search(r"(?<![\w-])(" + "|".join(re.escape(w) for w in words) + r")(?![\w-])",
                               text, re.IGNORECASE):
            found.append(t)
    if not found:
        return ""
    items = "".join(f'<dt><a href="{href}#t-{esc(t["id"])}">{esc(t["term"])}</a></dt><dd>{esc(t["means"])}</dd>'
                    for t in found)
    return (f'<details class="words"><summary>Words used on this page ({len(found)})</summary>'
            f'<dl>{items}</dl></details>')


def data_table_details(headers: list[str], rows: list[list], label: str = "Show the numbers as a table") -> str:
    if not rows:
        return ""
    head = "".join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>" for row in rows)
    return (f'<details class="as-table"><summary>{esc(label)}</summary>'
            + scroll_box(f'<table class="data"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>', "Numbers as a table")
            + '</details>')


# ---------------------------------------------------------------- prose checks

def numbers_in(text: str) -> set[str]:
    return {m.replace(",", "") for m in NUMBER.findall(text)}


def check_prose(view: dict, docs_text: str, finding_text: str | None = None) -> None:
    """Every number written in a view's prose must appear in a document the view cites. The
    finding's own numbers (its text, short line and scope) must appear in the one document
    it says it is from, so a headline figure can't lean on a number that only turns up in
    a method note."""

    corpus = numbers_in(docs_text)
    if finding_text is not None:
        own = numbers_in(finding_text)
        for key in ("text", "short", "scope"):
            for number in numbers_in(view["finding"].get(key, "")):
                short = number.rstrip("0").rstrip(".") if "." in number else number
                if number not in own and short not in own:
                    raise ViewError(f"view {view['id']}: the number {number} in the finding's {key} is not in"
                                    f" {view['finding']['from']}, the document the finding is from")
        # a chart's "what to notice" line is a claim too: held to the finding's own document
        for chart in view.get("charts", []):
            for number in numbers_in(chart.get("notice", "")):
                short = number.rstrip("0").rstrip(".") if "." in number else number
                if number not in own and short not in own:
                    raise ViewError(f"view {view['id']}: the number {number} in the notice above "
                                    f"{chart['title'][:40]!r} is not in {view['finding']['from']}")
    fields = [view["title"], view.get("question", ""), view["finding"]["text"], view["finding"].get("short", ""),
              view["finding"].get("scope", ""), view.get("waiting_for", ""), *view.get("caveats", [])]
    fields += [" ".join(str(c.get(k, "")) for k in ("title", "notice", "caption", "legend", "marker_label")) for c in view.get("charts", [])]
    fields += [t.get("title", "") + " " + t.get("caption", "") for t in view.get("tables", [])]
    fields += [s["label"] for s in view.get("stats", []) + view.get("checks", [])]
    fields += [n["text"] for n in view.get("notices", [])]
    for text in fields:
        assert_no_coordinates_in_text(text, f"view {view['id']}")
        for number in numbers_in(text):
            # "2.50" may be written "2.5" in the source; only zeros after a decimal point go.
            short = number.rstrip("0").rstrip(".") if "." in number else number
            if number not in corpus and short not in corpus:
                raise ViewError(f"view {view['id']}: the number {number} in {text[:60]!r}... is not in the"
                                f" documents it cites ({', '.join(cited_docs(view))})")


# Every key the builder reads. A key it does not know is refused, not skipped: a misspelt
# filter would otherwise put rows on the page that the author meant to leave out.
KEYS = {
    "view": {"id", "tool", "group", "order", "title", "question", "finding", "caveats", "checked", "notices",
             "datasets", "stats", "checks", "charts", "tables", "method", "sources", "waiting_for"},
    "datasets": {"id", "path", "table", "records", "rows", "filter", "derive", "aggregate", "melt", "then_derive", "columns",
                 "source", "note"},
    "charts": {"type", "dataset", "title", "notice", "caption", "legend", "format", "label_width", "row", "col", "row_label",
               "rows_min_peak", "sort", "x", "y", "x_label", "y_label", "y_max", "facet", "facet_label", "series",
               "series_label", "markers", "marker_x", "marker_match", "marker_label", "category", "category_label",
               "value", "value_label", "group", "group_label", "x_max", "iso3", "period", "default_period"},
    "tables": {"dataset", "title", "caption", "columns", "sort", "max_rows"},
    "stats": {"label", "dataset", "col", "where", "agg", "ratio", "format"},
}
# in_text: the words around a figure, with {} in its place, for the ontology's number check
KEYS["checks"] = KEYS["stats"] | {"in_text"}


def check_keys(view: dict) -> None:
    for name, known in KEYS.items():
        for item in [view] if name == "view" else view.get(name, []):
            extra = set(item) - known
            if extra:
                raise ViewError(f"view {view['id']}: {name} has a key the builder does not know: {', '.join(sorted(extra))}")


def cited_docs(view: dict) -> list[str]:
    docs = [view["finding"]["from"]] + [m["path"] for m in view.get("method", [])]
    docs += [n["from"] for n in view.get("notices", []) if "from" in n]
    return list(dict.fromkeys(docs))


def check_notices(view: dict) -> None:
    for n in view.get("notices", []):
        for key in ("kind", "date", "text", "from"):
            if not n.get(key):
                raise ViewError(f"view {view['id']}: a notice needs {key!r}")
        if n["kind"] not in NOTICE_KINDS:
            raise ViewError(f"view {view['id']}: notice kind must be one of {', '.join(NOTICE_KINDS)}")
        if not DAY.match(n["date"]):
            raise ViewError(f"view {view['id']}: notice date must be YYYY-MM-DD, not {n['date']!r}")


def render_notices(view: dict, repo: str, commit: str) -> str:
    """Newest first, above the finding, so a reader of an old link sees the change before anything else."""

    out = []
    for n in sorted(view.get("notices", []), key=lambda n: n["date"], reverse=True):
        out.append(f'<aside class="notice {esc(n["kind"])}" role="note">'
                   f'<p class="notice-head"><strong>{esc(NOTICE_KINDS[n["kind"]])}</strong> '
                   f'<time datetime="{esc(n["date"])}">{esc(human_date(n["date"]))}</time></p>'
                   f'<p>{esc(n["text"])}</p>'
                   f'<p class="notice-from">Recorded in <a href="{repo}/blob/{commit}/{esc(n["from"])}"><code>{esc(n["from"])}</code></a>.</p>'
                   f'</aside>')
    return "".join(out)


def latest_notice(view: dict) -> dict | None:
    notices = view.get("notices", [])
    return max(notices, key=lambda n: n["date"]) if notices else None


# ---------------------------------------------------------------- pages

def page(title: str, body: str, config: dict, depth: int = 0, description: str = "", path: str = "",
         preview: str = "", image: str = "") -> str:
    """One HTML page. ``path`` is where it is served from the site's root; with it the page
    carries a canonical address and the tags that chat apps and social sites read to show a
    link preview (title and ``preview``, which defaults to ``description``)."""

    up = "../" * depth
    meta = ""
    if path:
        url = f"{pages_url(config['repo'])}/{'' if path == 'index.html' else path}"
        said = preview or description or config["tagline"]
        meta = (f'\n<link rel="canonical" href="{esc(url)}">'
                f'\n<meta property="og:type" content="website">'
                f'\n<meta property="og:site_name" content="{esc(config["title"])}">'
                f'\n<meta property="og:title" content="{esc(title)}">'
                f'\n<meta property="og:description" content="{esc(said)}">'
                f'\n<meta property="og:url" content="{esc(url)}">'
                + (f'\n<meta property="og:image" content="{esc(pages_url(config["repo"]))}/{esc(image)}">'
                   f'\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">'
                   f'\n<meta property="og:image:alt" content="{esc(title)}: {esc(said)}">'
                   f'\n<meta name="twitter:card" content="summary_large_image">'
                   if image and config.get("og") else '\n<meta name="twitter:card" content="summary">'))
    data_link = f'<a href="{up}data.html">Lookup and data</a>' if config.get("public") else ""
    nav = (f'<a href="{up}index.html">All findings</a>{data_link}<a href="{up}how-to-read.html">How to read this</a>'
           f'<a href="{up}corrections.html">Corrections</a><a href="{esc(config['repo_url'])}">Code and data</a>')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | {esc(config["title"])}</title>
<meta name="description" content="{esc(description or config["tagline"])}">{meta}
<link rel="stylesheet" href="{up}static/site.css">
<link rel="alternate" type="application/atom+xml" title="{esc(config["title"])} corrections" href="{up}corrections.xml">
</head>
<body>
<svg class="defs" width="0" height="0" aria-hidden="true" focusable="false"><defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect class="hatch-bg" width="6" height="6"/><line class="hatch-line" x1="0" y1="0" x2="0" y2="6"/></pattern></defs></svg>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
<a class="wordmark" href="{up}index.html">{esc(config["title"])}<span>{esc(config["tagline"])}</span></a>
<nav aria-label="Site">{nav}</nav>
</div></header>
<main id="main" class="wrap">
{body}
</main>
<footer class="site-footer"><div class="wrap">
<p>{esc(config["footer"])}</p>
<p>Built {esc(human_date(config["built"]))} from commit <code>{esc(config["commit"][:7])}</code>.
No position of a person, village or site is published here.</p>
<p>Follow every correction as a feed: <a href="{up}corrections.xml">corrections.xml</a>.</p>
</div></footer>
<div class="tip" role="status" aria-live="polite" hidden></div>
<script src="{up}static/site.js" defer></script>{config.get("extra_script", "")}
</body>
</html>
"""


EVIDENCE: dict | None = None


def evidence_registry() -> dict:
    """site/evidence.json: for each data file, the code that wrote it, the record of where its
    inputs came from, where the rebuild steps are written and any gap in that chain."""

    global EVIDENCE
    if EVIDENCE is None:
        path = SITE / "evidence.json"
        EVIDENCE = json.loads(path.read_text(encoding="utf-8"))["files"] if path.exists() else {}
    return EVIDENCE


def evidence_for(rel: str) -> dict:
    entry = evidence_registry().get(rel)
    if entry is None:
        return {"made_by": [], "record": None, "rebuild": None, "missing": True,
                "gaps": ["Not yet traced: which code wrote this file and where its inputs came from."]}
    for ref in entry.get("made_by", []) + [r for r in (entry.get("record"), (entry.get("rebuild") or {}).get("doc")) if r]:
        if not (ROOT / ref).exists():
            raise ViewError(f"site/evidence.json: {rel} points to {ref}, which does not exist")
    return entry


EVIDENCE_STATES = {"holds": "Holds", "corrected": "Corrected", "weak": "Weak: read the doubts",
                   "failed-test": "A test that failed, reported as failed", "withdrawn": "Withdrawn"}


def evidence_claims(vid: str) -> list[dict]:
    """The records in evidence/*.json that name this page: each claim, how it stands, and
    whether a second method checked it. The page links each one to evidence/README.md."""

    out = []
    for path in sorted((ROOT / "evidence").glob("*.json")):
        for c in json.loads(path.read_text(encoding="utf-8")).get("claims", []):
            if vid in (c.get("pages") or []) and c.get("verdict") != "withdrawn":
                out.append(c)
    return out


def render_claims(vid: str, repo: str, commit: str) -> str:
    items = []
    for c in evidence_claims(vid):
        slug = re.sub(r"[^\w\- ]", "", c["claim"].lower()).replace(" ", "-")  # as tools/evidence.py writes it
        second = "checked a second way" if c["second_check"]["independent"] else "one method only"
        items.append(f'<li><a href="{repo}/blob/{commit}/evidence/README.md#{esc(slug)}">{esc(c["claim"])}</a> '
                     f'<span class="claim-state">{esc(EVIDENCE_STATES.get(c["verdict"], c["verdict"]))}; {second}.</span></li>')
    if not items:
        return '<p class="note">No claim on this page has a record in the evidence folder yet.</p>'
    return f'<ul class="claims">{"".join(items)}</ul>'


def pinned(repo: str, rel: str, line: int | None = None) -> str:
    """A link to a file as it stands at the commit that last changed it."""
    st = stamp(rel)
    anchor = f"#L{line}" if line else ""
    return f'<a href="{repo}/blob/{st.commit}/{esc(rel)}{anchor}"><code>{esc(rel)}</code></a>'


def render_evidence(datasets: list, repo: str) -> tuple[str, int]:
    """One entry per data file on the page: file, code, source record, rebuild steps, gaps.
    Returns the HTML and how many gaps it shows."""

    seen: set[str] = set()
    items, gaps = [], 0
    for d in datasets:
        for st in d.stamps:
            if st.path in seen:
                continue
            seen.add(st.path)
            e = evidence_for(st.path)
            if e.get("by_hand"):
                code = "Made by hand, not by code."
            elif e["made_by"]:
                code = "Written by " + " and ".join(pinned(repo, m) for m in e["made_by"]) + "."
            else:
                code = 'Code that wrote it: <span class="gap-word">not recorded.</span>'
            record = (f"Source record: {pinned(repo, e['record'])}." if e.get("record")
                      else 'Source record: <span class="gap-word">none committed.</span>')
            rb = e.get("rebuild")
            rebuild = f" Rebuild steps: {pinned(repo, rb['doc'], rb.get('line'))}." if rb else ""
            gap_list = "".join(f'<li><strong>Gap:</strong> {esc(g)}</li>' for g in e.get("gaps", []))
            gaps += len(e.get("gaps", []))
            gap_html = f'<ul class="gaps" aria-label="Gaps in the record">{gap_list}</ul>' if gap_list else ""
            items.append(f'<li><p><a href="{repo}/blob/{st.commit}/{esc(st.path)}"><code>{esc(st.path)}</code></a> '
                         f'<span class="hash" title="SHA-256 of the file">sha256 {esc(st.sha256[:12])}</span>, '
                         f'last changed {esc(human_date(st.date))}.</p>'
                         f'<p>{code} {record}{rebuild}</p>{gap_html}</li>')
    return "".join(items), gaps


def render_downloads(vid: str, datasets: list, repo: str) -> str:
    """One line per table on the page; a committed file read by two tables is linked once."""

    seen: set[str] = set()
    items = []
    for d in datasets:
        links = []
        fresh = [st for st in d.stamps if st.path not in seen]
        for k, st in enumerate(d.stamps):
            if st.path in seen:
                continue
            seen.add(st.path)
            name = "full file" if len(fresh) == 1 else f"full file {k + 1}"
            links.append(f'<a href="{repo}/blob/{st.commit}/{esc(st.path)}">{name}</a> '
                         f'<span class="hash" title="SHA-256 of the full file">sha256 {esc(st.sha256[:12])}</span>')
        if not links:
            links.append("full file linked above")
        items.append(f'<li><a href="../data/{esc(vid)}/{esc(d.id)}.csv" download>{esc(d.id)}.csv</a> '
                     f'({d.stamp.rows} rows, the columns shown here) · ' + " · ".join(links) + '</li>')
    return "".join(items)


def badge(label: str, scope: str = "") -> str:
    scope_html = f' <span class="scope">{esc(scope)}</span>' if scope else ""
    return f'<span class="badge {esc(label)}"><span class="badge-mark" aria-hidden="true"></span>{esc(label)}</span>{scope_html}'


@dataclass
class BuiltView:
    view: dict
    html: str
    status: str
    as_of: str
    files: list[dict] = field(default_factory=list)
    stale: list[dict] = field(default_factory=list)
    untraced: list[str] = field(default_factory=list)  # data files with no entry in site/evidence.json


def whole_datasets(view: dict, names: Names, datasets: dict[str, Dataset]) -> dict[str, Dataset]:
    """The datasets a page's figures are worked out from. The public edition leaves some
    places out of its rows, but a total or a median must still cover everything the finding's
    text covers, or the page would show one number in its text and another in its tile. A
    figure about a left-out place itself is refused."""

    global LEAVE_OUT
    if not LEAVE_OUT:
        return datasets
    for item in view.get("stats", []) + view.get("checks", []):
        if LEAVE_OUT(item.get("where", {})):
            raise ViewError(f"view {view['id']}: {item['label']!r} is about a place the public edition leaves out")
    keep, LEAVE_OUT = LEAVE_OUT, None
    try:
        out: dict[str, Dataset] = {}
        for spec in view.get("datasets", []):
            out[spec["id"]] = load_dataset(spec, names, out)
        return out
    finally:
        LEAVE_OUT = keep


def build_view(view: dict, names: Names, world: WorldMap, config: dict) -> BuiltView:
    vid = view["id"]
    for key in ("id", "tool", "title", "question", "finding", "group"):
        if key not in view:
            raise ViewError(f"view {vid}: missing {key!r}")
    if view["finding"].get("label") not in LABELS:
        raise ViewError(f"view {vid}: the finding needs a label, one of {', '.join(LABELS)}")
    check_keys(view)
    check_notices(view)
    if "checked" in view and not CHECKED.match(str(view["checked"])):
        raise ViewError(f"view {vid}: checked must be YYYY-MM-DD or YYYY-MM-DDTHH:MMZ, not {view['checked']!r}")
    if "T" in str(view.get("checked", "")) and view["checked"] > datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"):
        raise ViewError(f"view {vid}: checked {view['checked']} is in the future; it would hide later changes")
    docs = cited_docs(view)
    docs_text = ""
    for rel in docs:
        if not (ROOT / rel).exists():
            raise ViewError(f"view {vid}: cites {rel}, which does not exist")
        docs_text += (ROOT / rel).read_text(encoding="utf-8") + "\n"
    check_prose(view, docs_text, (ROOT / view["finding"]["from"]).read_text(encoding="utf-8"))

    datasets: dict[str, Dataset] = {}
    missing: list[str] = []
    for spec in view.get("datasets", []):
        try:
            datasets[spec["id"]] = load_dataset(spec, names, datasets)
        except FileNotFoundError as exc:
            missing.append(str(exc))
    repo = config["repo_url"]

    blocks = []
    if missing:
        blocks.append(f'<div class="empty"><p><strong>No real data yet for part of this page.</strong> '
                      f'{esc(view.get("waiting_for", "The results it needs are not in the repository yet."))}</p>'
                      f'<p>Missing: {", ".join(f"<code>{esc(m)}</code>" for m in missing)}</p></div>')
    if not missing:
        whole = whole_datasets(view, names, datasets)
        if view.get("stats"):
            blocks.append(render_stats(view["stats"], whole))
        for item in view.get("checks", []):
            stat_value(item, whole)  # a check that no longer computes fails the build
    toc: list[tuple[str, str]] = []
    for n, chart in enumerate(view.get("charts", [])):
        data = datasets.get(chart["dataset"])
        if data is None:
            continue
        if chart["type"] == "heatmap":
            body, headers, table = chart_heatmap(chart, data)
        elif chart["type"] == "lines":
            body, headers, table = chart_lines(chart, data, datasets.get(chart.get("markers", "")))
        elif chart["type"] == "bars":
            body, headers, table = chart_bars(chart, data)
        elif chart["type"] == "map":
            body, headers, table = world.render(chart, data, names)
        else:
            raise ViewError(f"view {vid}: unknown chart type {chart['type']!r}")
        caption = (f'<p class="chart-notice"><strong>What to notice:</strong> '
                   f'{link_terms(esc(chart["notice"]), config.get("terms", []), "../how-to-read.html")}</p>'
                   if chart.get("notice") else "")
        caption += f'<p class="caption">{esc(chart["caption"])}</p>' if chart.get("caption") else ""
        toc.append((f"{vid}-chart-{n + 1}", chart["title"]))
        blocks.append(f'<figure class="chart-figure" id="{esc(vid)}-chart-{n + 1}"><h2 class="figure-title">{esc(chart["title"])}</h2>'
                      f'{caption}{body}{data_table_details(headers, table)}{source_line(data)}</figure>')
    for n, spec in enumerate(view.get("tables", [])):
        data = datasets.get(spec["dataset"])
        if data is not None:
            toc.append((f"{vid}-table-{n + 1}-fig", spec["title"]))
            blocks.append(render_table(spec, data, f"{vid}-table-{n + 1}").replace(
                '<figure class="table-figure">', f'<figure class="table-figure" id="{esc(vid)}-table-{n + 1}-fig">', 1))

    stamps = [st for d in datasets.values() for st in d.stamps] + [stamp(rel) for rel in docs]
    as_of = max((s.date for s in stamps if s.date != "uncommitted"), default="uncommitted")
    changes = history([st.path for d in datasets.values() for st in d.stamps] + docs)
    finding = view["finding"]
    caveats = "".join(f"<li>{esc(c)}</li>" for c in view.get("caveats", []))
    method = "".join(f'<li><a href="{repo}/blob/{config["commit"]}/{esc(m["path"])}">{esc(m["text"])}</a></li>'
                     for m in view.get("method", []))
    sources = "".join(f'<li>{esc(s["name"])}' + (f' (<a href="{esc(s["url"])}">{esc(s.get("link_text", "source"))}</a>)'
                                                   if s.get("url") else "") + "</li>"
                      for s in view.get("sources", []))
    downloads = render_downloads(vid, list(datasets.values()), repo)
    evidence, gap_count = render_evidence(list(datasets.values()), repo)
    why = config.get("recheck", {}).get(vid)
    recheck_html = (f'<p class="recheck"><strong>Recheck pending:</strong> {esc(why)}. Until its numbers and '
                    'source are checked again, this page stays off the public site.</p>' if why else "")
    gap_note = (f"Gaps found in this record: {gap_count}. Each is listed under its file." if gap_count
                else "No gap is known in this record.")
    changelog = "".join(f'<li><time datetime="{esc(c["date"])}">{esc(human_date(c["date"]))}</time> '
                        f'<a href="{repo}/commit/{esc(c["commit"])}">{esc(c["subject"])}</a></li>' for c in changes)
    status = "waiting" if missing else "live"
    stale = stale_docs(view, docs)
    checked_html = (f' Page last checked against its sources {esc(human_date(view["checked"]))}.'
                    if view.get("checked") else "")
    stale_html = "".join(
        f'<p class="stale">A document this page cites, <a href="{repo}/commit/{esc(d["commit"])}"><code>{esc(d["path"])}</code></a>, '
        f'changed on {esc(human_date(d["date"]))}, after this page was last checked against it.</p>' for d in stale)
    body = f"""
<nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">All findings</a> / <a href="../index.html#{group_anchor(view["group"])}">{esc(view["group"])}</a></nav>
<article class="view">
<header class="view-header">
<p class="eyebrow">{esc(view["group"])}</p>
<h1>{esc(view["title"])}</h1>
<p class="question">{esc(view["question"])}</p>
</header>
{render_notices(view, repo, config["commit"])}
<div class="view-grid">
<section class="finding" aria-labelledby="finding-h">
<h2 id="finding-h" class="kicker">What we found</h2>
<p>{badge(finding["label"], finding.get("scope", ""))}</p>{recheck_html}
<p class="finding-text">{link_terms(esc(finding["text"]), config.get("terms", []), "../how-to-read.html")}</p>
<p class="finding-from">Stated in <a href="{repo}/blob/{config["commit"]}/{esc(finding["from"])}"><code>{esc(finding["from"])}</code></a>.
Data as of {esc(human_date(as_of))}.{checked_html}</p>
</section>
<aside class="caveats" aria-labelledby="caveats-h">
<h2 id="caveats-h" class="kicker">Read this before you use it</h2>
<ul>{caveats}</ul>
{words_on_page(finding["text"] + caveats + "".join(blocks), config.get("terms", []), "../how-to-read.html")}
</aside>
</div>
{on_this_page(toc)}
{"".join(blocks)}
<section class="provenance" aria-labelledby="prov-h">
<h2 id="prov-h">How we got this</h2>
<div class="prov-grid">
<div><h3>Method</h3><ul>{method}</ul></div>
<div><h3>Upstream data</h3><ul>{sources}</ul></div>
<div><h3>Download</h3><ul>{downloads or "<li>No data file on this page.</li>"}</ul></div>
<div><h3>Changes</h3>{stale_html}<ul class="changelog">{changelog}</ul></div>
</div>
</section>
<section class="cite" aria-labelledby="cite-h">
<h2 id="cite-h">Cite this page</h2>
<p class="note">The page and its data can change. This names the exact version you read.</p>
<blockquote class="citation">Nightjar, &ldquo;{esc(view["title"])}&rdquo;, data as of {esc(human_date(as_of))}, built from commit
<code>{esc(config["commit"][:7])}</code>. {esc(pages_url(config["repo"]))}/views/{esc(vid)}.html.
Code and data at that commit: <a href="{repo}/tree/{esc(config["commit"])}">{repo}/tree/{esc(config["commit"][:7])}</a>.</blockquote>
{report_html(config, view["title"], pages_url(config["repo"]) + "/views/" + vid + ".html",
             'Fixed mistakes are listed on the <a href="../corrections.html">Corrections</a> page.')}
</section>
<section class="evidence" aria-labelledby="evidence-h">
<h2 id="evidence-h">Evidence chain</h2>
<h3>The claims on this page, and their records</h3>
<p class="note">Each record runs from the sentence to the original source, with its web address and the day it was read.</p>
{render_claims(vid, repo, config["commit"])}
<h3>The files this page reads</h3>
<p class="note">For each file this page reads: the code that wrote it, the record of where its inputs came from,
and where the steps to rebuild it are written. Links open each file as it was at the commit shown. {gap_note}</p>
<ul class="chain">{evidence}</ul>
</section>
</article>
"""
    page_html = page(view["title"], body, config, depth=1, description=view["question"],
                     path=f"views/{view['id']}.html", preview=view["finding"].get("short") or view["finding"]["text"], image=f"og/{view['id']}.png").replace("{repo}", repo)
    files = []
    for d in datasets.values():
        buffer = io.StringIO()
        writer = csv.DictWriter(buffer, fieldnames=d.columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(d.rows)
        files.append({"name": f"{d.id}.csv", "text": buffer.getvalue(), "stamp": d.stamp.as_dict(), "files": [st.as_dict() for st in d.stamps]})
    untraced = sorted({st.path for d in datasets.values() for st in d.stamps if st.path not in evidence_registry()})
    return BuiltView(view, page_html, status, as_of, files, stale, untraced)


def report_link(config: dict, title: str = "", page_url: str = "") -> str:
    """A link that opens a new GitHub issue with the page and the exact version already filled
    in, so a reader who finds a mistake can say what is wrong and where they checked."""

    lines = ([f"Page: {page_url}", f"Built from commit: {config['commit'][:7]}", ""] if page_url else []) + [
        "What the page says:", "", "What you found instead, and where (a link if you have one):", ""]
    query = urllib.parse.urlencode({"title": f"Mistake on: {title}" if title else "Mistake on the site",
                                    "body": "\n".join(lines)})
    return f'{config["repo_url"]}/issues/new?{query}'


def report_html(config: dict, title: str = "", page_url: str = "", tail: str = "") -> str:
    """'Found a mistake?' with the issue link; tail is the sentence after it, such as where
    fixed mistakes are listed."""
    return (f'<p class="report">Found a mistake? <a href="{esc(report_link(config, title, page_url))}">Tell us '
            f'on GitHub</a> (a free account is needed) with what you checked.{" " + tail if tail else ""}</p>')


def pages_url(repo: str) -> str:
    """Where GitHub Pages serves a project site: "Owner/name" -> https://owner.github.io/name."""
    owner, name = repo.split("/", 1)
    return f"https://{owner.lower()}.github.io/{name}"


def on_this_page(toc: list[tuple[str, str]]) -> str:
    """A short list of links to each chart and table, then the record sections, so a long
    page can be read in pieces, above all on a phone."""

    links = [(i, t) for i, t in toc] + [("prov-h", "How we got this"), ("evidence-h", "Evidence chain"),
                                        ("cite-h", "Cite this page")]
    items = "".join(f'<li><a href="#{esc(i)}">{esc(t)}</a></li>' for i, t in links)
    return f'<nav class="on-page" aria-label="On this page"><p class="kicker">On this page</p><ol>{items}</ol></nav>'


def group_anchor(group: str) -> str:
    """A stable id for a topic on the front page: "US aid" -> "g-us-aid"."""
    return "g-" + re.sub(r"[^a-z0-9]+", "-", group.lower()).strip("-")


def index_page(built: list[BuiltView], config: dict) -> str:
    groups: dict[str, list[BuiltView]] = {}
    for b in built:
        groups.setdefault(b.view["group"], []).append(b)
    sections, jumps = [], []
    for group in config["groups"]:
        cards = []
        for b in sorted(groups.get(group, []), key=lambda b: (b.view.get("order", 99), b.view["id"])):
            v = b.view
            state = ('<span class="state waiting">waiting for data</span>' if b.status == "waiting" else "")
            if v["id"] in config.get("recheck", {}):
                state += '<span class="state waiting">recheck pending</span>'
            note = latest_notice(v)
            if note:
                state += (f'<span class="state {esc(note["kind"])}">{esc(NOTICE_KINDS[note["kind"]].lower())} '
                          f'{esc(human_date(note["date"]))}</span>')
            cards.append(f"""<li class="card"><a href="views/{esc(v["id"])}.html">
<h3>{esc(v["title"])}</h3>
<p class="card-finding">{esc(v["finding"].get("short", v["finding"]["text"]))}</p>
<p class="card-meta">{badge(v["finding"]["label"])} {state}<span>Data as of {esc(human_date(b.as_of))}</span></p>
</a></li>""")
        if cards:
            anchor = group_anchor(group)
            jumps.append(f'<li><a href="#{anchor}">{esc(group)}</a> <span class="count">{len(cards)} page{"s" if len(cards) > 1 else ""}</span></li>')
            sections.append(f'<section class="group" id="{anchor}" aria-labelledby="{anchor}-h">'
                            f'<h2 id="{anchor}-h">{esc(group)}</h2><ul class="cards">{"".join(cards)}</ul></section>')
    lead = next((b for b in built if b.view["id"] == config.get("lead")), None)
    lead_html = ""
    if lead is not None:
        lv = lead.view
        lead_html = f"""<div class="lead">
<p class="kicker">The main finding</p>
<p class="lead-text">{esc(lv["finding"].get("short", lv["finding"]["text"]))}</p>
<p class="lead-meta">{badge(lv["finding"]["label"])} <span>Data as of {esc(human_date(lead.as_of))}</span>
<a href="views/{esc(lv["id"])}.html">See the evidence</a></p>
</div>"""
    newest = max((b.as_of for b in built if b.as_of != "uncommitted"), default="")
    uses = "".join(f"<li>{esc(u)}</li>" for u in config.get("uses", []))
    uses_html = (f'<div class="uses"><p class="kicker">What you can do here</p><ul>{uses}</ul>'
                 + (f'<p class="note">Newest data on this site: {esc(human_date(newest))}.</p>' if newest else "")
                 + "</div>") if uses else ""
    body = f"""
<section class="intro">
<h1>{esc(config["headline"])}</h1>
{lead_html}
<p class="lede">{esc(config["intro"])}</p>
{uses_html}
<p class="label-key">Every finding carries a label: {badge("confirmed")} {badge("likely")} {badge("unverified")}
<a href="how-to-read.html">What the labels mean</a></p>
</section>
<nav class="jump" aria-label="Topics"><ul>{"".join(jumps)}</ul></nav>
{"".join(sections)}
"""
    return page("All findings", body, config, path="index.html", image="og/index.png" if lead is not None else "")


def corrections_feed(built: list[BuiltView], config: dict) -> str:
    """The Corrections page as an Atom feed (corrections.xml), so a reader, a reporter or a
    newsroom tool can follow every correction and retirement without checking back. Built
    from the same notices as the page, newest first; addresses are absolute, as feeds need."""

    from xml.sax.saxutils import escape as x

    site = pages_url(config["repo"])
    # an entry's id must not change when a newer notice is added above it, so it comes from
    # the page, the day and the words, not from the notice's place in the list
    rows = sorted(((n["date"], b.view["title"], b.view["id"], n)
                   for b in built for n in b.view.get("notices", [])),
                  key=lambda r: (r[0], r[1]), reverse=True)
    updated = (rows[0][0] if rows else config["built"][:10]) + "T00:00:00Z"
    entries = "".join(
        f"""<entry>
<id>{x(site)}/views/{x(vid)}.html#notice-{hashlib.sha1(f"{vid}|{day}|{n['text']}".encode()).hexdigest()[:10]}</id>
<title>{x(NOTICE_KINDS[n["kind"]])}: {x(title)}</title>
<updated>{x(day)}T00:00:00Z</updated>
<link rel="alternate" type="text/html" href="{x(site)}/views/{x(vid)}.html"/>
<content type="text">{x(n["text"])} Recorded in {x(n["from"])}.</content>
</entry>
""" for day, title, vid, n in rows)
    return f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
<id>{x(site)}/corrections.xml</id>
<title>{x(config["title"])}: corrections</title>
<subtitle>Every correction and retirement on the site, newest first.</subtitle>
<updated>{updated}</updated>
<author><name>{x(config["title"])}</name></author>
<link rel="self" type="application/atom+xml" href="{x(site)}/corrections.xml"/>
<link rel="alternate" type="text/html" href="{x(site)}/corrections.html"/>
{entries}</feed>
"""


def corrections_page(built: list[BuiltView], config: dict) -> str:
    """Every correction and retirement on the site in one list, newest first, so a reader
    can see what changed without opening each page. Only pages in this edition are listed."""

    rows = []
    for b in built:
        for n in b.view.get("notices", []):
            rows.append((n["date"], b.view["title"], b.view["id"], n))
    rows.sort(key=lambda r: (r[0], r[1]), reverse=True)
    items = "".join(
        f'<li class="notice {esc(n["kind"])}"><p class="notice-head"><strong>{esc(NOTICE_KINDS[n["kind"]])}</strong> '
        f'<time datetime="{esc(day)}">{esc(human_date(day))}</time>: <a href="views/{esc(vid)}.html">{esc(title)}</a></p>'
        f'<p>{esc(n["text"])}</p>'
        f'<p class="notice-from">Recorded in <a href="{esc(config["repo_url"])}/blob/{config["commit"]}/{esc(n["from"])}">'
        f'<code>{esc(n["from"])}</code></a>.</p></li>'
        for day, title, vid, n in rows)
    listing = f'<ol class="corrections">{items}</ol>' if rows else "<p>No page has been corrected yet.</p>"
    body = f"""
<article class="view prose">
<h1>Corrections</h1>
<p>When a check finds that a page said something wrong, the page is fixed and keeps a dated note saying what
changed. When part of a finding no longer holds, it is marked retired. This list gathers those notes from every
page, newest first.</p>
{report_html(config, tail="Each fix is added to this list.")}
{listing}
</article>
"""
    return page("Corrections", body, config, path="corrections.html")


def how_to_read_page(config: dict) -> str:
    rules = "".join(f"<li>{esc(r)}</li>" for r in config["rules"])
    labels = "".join(f"<dt>{badge(k)}</dt><dd>{esc(v)}</dd>" for k, v in config["labels"].items())
    glossary = "".join(f'<dt id="t-{esc(t["id"])}">{esc(t["term"])}</dt><dd>{esc(t["means"])}'
                       + (f' Source: <a href="{esc(config["repo_url"])}/blob/{config["commit"]}/{esc(t["from"])}">'
                          f'<code>{esc(t["from"])}</code></a>.' if t.get("from") else "") + "</dd>"
                       for t in config.get("terms", []))
    body = f"""
<article class="view prose">
<h1>How to read this site</h1>
<h2>Words used on every page</h2>
<dl class="labels">{glossary}</dl>
<h2>How sure we are</h2>
<p>Every finding carries one of three labels, the same ones used in
<a href="{esc(config['repo_url'])}/blob/{config["commit"]}/MANIFESTO.md"><code>MANIFESTO.md</code></a>.</p>
<dl class="labels">{labels}</dl>
<h2>Colours on the maps and grids</h2>
<p>A stronger blue means a larger share. Grey stripes mean there is no number for that place, which is not the same as zero.</p>
{legend_bins("Share of a country")}
<h2>What this site will not show</h2>
<ul>{rules}</ul>
<h2>Where the numbers come from</h2>
<p>Every chart is drawn from a file saved in the project. The file is named under the chart, with the
date it last changed. The site will not build if a page's text has a number that is not in the
document the page points to, or if a table holds a location.</p>
<p>At the end of each finding page, the evidence chain lists every file the page reads: the code that
wrote it, the record of where its inputs came from, and where the steps to rebuild it are written.
Anything missing from that chain is listed there as a gap, not hidden. The "Cite this page" box names
the exact version you read.</p>
</article>
"""
    return page("How to read this site", body, config, path="how-to-read.html")


# ---------------------------------------------------------------- main

def load_views(only: list[str] | None = None) -> list[dict]:
    views = []
    for path in sorted((SITE / "views").glob("*.json")):
        view = json.loads(path.read_text(encoding="utf-8"))
        if view.get("id") != path.stem:
            raise ViewError(f"{path.name}: id must match the file name")
        if only and view["id"] not in only:
            continue
        views.append(view)
    return views


def public_toolkit():
    """The ontology's public toolkit, imported from the repository (standard library only)."""
    src = str(ROOT / "ontology" / "src")
    if src not in sys.path:
        sys.path.insert(0, src)
    from hontology.public import Toolkit  # noqa: PLC0415

    return Toolkit(ROOT)


RECHECK_WORDS = {
    "its text changed after the last passing check": "its wording changed after it was last checked",
    "corrected after the last passing check": "it was corrected after it was last checked",
    "no check of this finding by name": "it has not been checked a second time yet",
    "labelled unverified": "it is labelled unverified",
}


def recheck_pending(config: dict) -> dict[str, str]:
    """Findings that are not (or no longer) cleared for the public site, with the plain reason,
    so their pages and cards say a recheck is pending beside the label. Empty when the
    ontology cannot be read, which only hides the note; the public gate itself still holds."""

    try:
        kit = public_toolkit()  # puts the ontology on the import path
        from hontology.queries import readiness  # noqa: PLC0415
        rows = readiness(kit.graph)
    except Exception:  # noqa: BLE001
        return {}
    out = {}
    for r in rows:
        if r["tier"] == "full" and not r["why_not"]:
            continue
        reason = next((RECHECK_WORDS[w] for w in r["why_not"] if w in RECHECK_WORDS), "its latest check did not pass")
        out[r["finding"]] = reason
    return out


def build(out: Path | None, *, use_map: bool = True, cache: Path | None = None, only=None,
          public: bool = False) -> list[BuiltView]:
    global LEAVE_OUT, GIT_ANSWERS
    GIT_ANSWERS = {}
    try:
        return _build(out, use_map=use_map, cache=cache, only=only, public=public)
    finally:
        # neither the public edition's row filter nor git's answers may outlive the build
        LEAVE_OUT = GIT_ANSWERS = None


def _build(out: Path | None, *, use_map: bool, cache: Path | None, only, public: bool) -> list[BuiltView]:
    global LEAVE_OUT
    config = json.loads((SITE / "site.json").read_text(encoding="utf-8"))
    kit = None
    LEAVE_OUT = None
    if public:
        # Only findings the ontology gives the full tier (a passing rerun and a cited
        # source), and no row on the leave-out list.
        kit = public_toolkit()
        gated = kit.public_ids()
        only = [v for v in (only or gated) if v in gated]
        LEAVE_OUT = lambda row: not kit.allowed(row)  # noqa: E731
        config["public"] = True
    # In GitHub Actions the repository's current name wins, so a renamed repository
    # builds with its new links and site address before site.json is updated.
    config["repo"] = os.environ.get("GITHUB_REPOSITORY") or config["repo"]
    config["repo_url"] = f"https://github.com/{config['repo']}"
    config["commit"] = git("rev-parse", "HEAD") or "uncommitted"
    config["built"] = git("log", "-1", "--format=%cs") or date.today().isoformat()
    config["og"] = out is not None and og_maker() is not None
    config["recheck"] = {} if public else recheck_pending(config)
    names = Names()
    world = WorldMap(cache or SITE / ".cache", enabled=use_map and out is not None)
    if public and not only:
        raise ViewError("no finding passes the public gate; nothing to publish")
    built = []
    for v in load_views(only):
        if v.get("group") not in config["groups"]:  # the front page lists only these, so the page would have no link
            raise ViewError(f"view {v['id']}: group {v.get('group')!r} is not one of the groups in site.json")
        built.append(build_view(v, names, world, config))
    if out is None:
        return built
    if out.exists():
        inside = out.resolve()
        if inside == ROOT or inside in ROOT.parents or any(out.iterdir()) and not (out / "data" / "index.json").exists():
            raise ViewError(f"{out} is not an earlier build; it would be deleted. Give --out a new or built folder")
        shutil.rmtree(out)
    (out / "views").mkdir(parents=True)
    shutil.copytree(SITE / "static", out / "static")
    manifest = {"commit": config["commit"], "built": config["built"], "views": []}
    for b in built:
        (out / "views" / f"{b.view['id']}.html").write_text(b.html, encoding="utf-8")
        folder = out / "data" / b.view["id"]
        folder.mkdir(parents=True, exist_ok=True)
        for f in b.files:
            (folder / f["name"]).write_text(f["text"], encoding="utf-8")
        (folder / "provenance.json").write_text(json.dumps([f["stamp"] for f in b.files], indent=1), encoding="utf-8")
        manifest["views"].append({"id": b.view["id"], "title": b.view["title"], "status": b.status,
                                  "as_of": b.as_of, "label": b.view["finding"]["label"]})
    (out / "index.html").write_text(index_page(built, config), encoding="utf-8")
    (out / "how-to-read.html").write_text(how_to_read_page(config), encoding="utf-8")
    (out / "corrections.html").write_text(corrections_page(built, config), encoding="utf-8")
    (out / "corrections.xml").write_text(corrections_feed(built, config), encoding="utf-8")
    (out / "data" / "index.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    if kit is not None:
        outlines = (cache or SITE / ".cache") / "ne_110m_admin_0_countries.geojson"
        files = kit.write(out / "api", outlines if world.paths else None)
        page_config = dict(config, extra_script='\n<script src="static/lookup.js" defer></script>')
        (out / "data.html").write_text(data_page(kit, files, page_config), encoding="utf-8")
    if config["og"]:
        make = og_maker()
        for b in built:
            f = b.view["finding"]
            make(out / "og" / f"{b.view['id']}.png", site=config["title"], title=b.view["title"],
                 text=f.get("short") or f["text"], label=f["label"], as_of=human_date(b.as_of))
        lead = next((b for b in built if b.view["id"] == config.get("lead")), None)
        if lead is not None:
            f = lead.view["finding"]
            make(out / "og" / "index.png", site=config["title"], title=config["headline"],
                 text=f.get("short") or f["text"], label=f["label"], as_of=human_date(lead.as_of))
    (out / ".nojekyll").write_text("", encoding="utf-8")
    return built


def og_maker():
    """The preview-picture maker in site/og_image.py, or None where Pillow is not installed;
    the pages then carry no picture tag, so no link points at a missing file."""

    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("og_image", SITE / "og_image.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.card
    except ImportError:
        return None


def data_page(kit, files: list[str], config: dict) -> str:
    countries = kit.countries()
    options = "".join(f'<option value="{esc(c["iso3"])}">{esc(c["name"])}</option>' for c in countries)
    left_out = ", ".join(e["name"] for e in kit.left_out)
    added = [e.get("name", e["iso3"]) for e in kit.added.values()]
    added_note = (f"<p>Covers the crisis countries, plus {esc(', '.join(added))} from the world ledger, "
                  "built the same way.</p>" if added else "")
    geo = ('<li><a href="api/coverage.geojson">coverage.geojson</a>: the same, on Natural Earth country '
           'outlines (public domain), one feature per country with every quarter as a property.</li>'
           if "coverage.geojson" in files else "")
    body = f"""<div class="data-page">
<section class="intro">
<h1>Was free radar watching?</h1>
<p class="lede">For aid analysts, newsroom and open-source researchers, and US and allied policy
staff. Before you lean on a satellite claim about a crisis country, check whether the free
Sentinel-1 radar archive could have seen that country in that quarter, and which findings here
have been checked.</p>
</section>
<section class="group" aria-labelledby="lookup-h">
<h2 id="lookup-h">Look up a country and quarter</h2>
<form id="lookup" class="lookup">
<label for="lk-country">Country</label>
<select id="lk-country" name="country">{options}</select>
<label for="lk-period">Quarter</label>
<select id="lk-period" name="period" disabled><option>Loading quarters</option></select>
<button type="submit">Check</button>
</form>
<p id="lk-answer" class="lookup-answer" role="status" aria-live="polite">Pick a country and a quarter.</p>
<p class="note">The answer updates as you choose, and the page address keeps the choice, so a copied link opens the same answer.</p>
<noscript><p>The lookup needs JavaScript. The same answers are in the files below.</p></noscript>
{added_note}
<p>A country counts as dark in a quarter (three months) when 25% or more of its land got fewer
than three radar passes in it, the rule in <a href="{esc(config['repo_url'])}/blob/main/{esc(kit.provenance()['method'])}">the
ledger's method</a>. Country and quarter level only.</p>
</section>
<section class="group" aria-labelledby="files-h">
<h2 id="files-h">Download or call it</h2>
<p>Plain files, rebuilt from the repository on every change, so they also work as a read-only API.</p>
<ul>
<li><a href="api/findings.json">findings.json</a>: the findings that passed the check (a passing
rerun and a cited source), with their caveats, sources, checks and corrections.</li>
<li><a href="api/coverage.csv">coverage.csv</a> and <a href="api/coverage.json">coverage.json</a>:
every crisis country and quarter, the share of land that free Sentinel-1 radar left dark, and NISAR where it exists.</li>
<li><code>api/coverage/&lt;ISO3&gt;.json</code>, for example <a href="api/coverage/SDN.json">SDN.json</a>:
one country's quarters. <a href="api/countries.json">countries.json</a> lists the codes.</li>
{geo}
</ul>
<pre><code>curl -s {esc(pages_url(config["repo"]))}/api/coverage/SDN.json</code></pre>
<p>Or run it yourself from the repository:</p>
<pre><code>pip install -e ./common -e ./ontology
python -m hontology coverage SDN 2024Q1
python -m hontology export out/</code></pre>
</section>
<section class="group" aria-labelledby="out-h">
<h2 id="out-h">What this edition leaves out</h2>
<p>Findings that have not passed the check, any position of a person, village or site, and rows for
{esc(left_out)}. The reasons are in <a href="{esc(config['repo_url'])}/blob/main/ontology/public.json">ontology/public.json</a>.</p>
</section>
</div>
"""
    return page("Lookup and data", body, config, description="Was free satellite radar watching a crisis country in a given quarter?",
                path="data.html")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, help="folder to write the site into (replaced)")
    parser.add_argument("--check", action="store_true", help="validate every view, write nothing")
    parser.add_argument("--no-map", action="store_true", help="leave the country map out")
    parser.add_argument("--cache", type=Path, help="where to keep the Natural Earth download")
    parser.add_argument("--view", action="append", help="build only this view (repeatable)")
    parser.add_argument("--strict", action="store_true",
                        help="fail when a cited document changed after its page was last checked")
    parser.add_argument("--public", action="store_true",
                        help="the public edition: only gated findings, leave-out list applied, lookup and exports")
    args = parser.parse_args(argv)
    if not args.check and args.out is None:
        parser.error("give --out, or --check")
    try:
        built = build(None if args.check else args.out, use_map=not args.no_map, cache=args.cache, only=args.view,
                      public=args.public)
    except ViewError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    stale = 0
    for b in built:
        print(f"{b.status:8} {b.as_of}  {b.view['id']}")
        for d in b.stale:
            stale += 1
            print(f"  stale: {d['path']} changed {d['date']} ({d['commit'][:7]}), after this view was last checked;"
                  f" re-read it, then update the view or set \"checked\"")
            if os.environ.get("GITHUB_ACTIONS"):
                # shows on the pull request as a warning beside the view file
                print(f"::warning file=site/views/{b.view['id']}.json::{d['path']} changed {d['date']},"
                      f" after this page was last checked. Re-read it, then update the view or set checked.")
    unread = [f"{b.view['id']}: {c['title']}" for b in built for c in b.view.get("charts", []) if not c.get("notice")]
    for u in unread:
        print(f"  no what-to-notice line: {u}")
    if unread and args.strict:
        print(f"error: {len(unread)} chart(s) with no what-to-notice line", file=sys.stderr)
        return 1
    untraced = sorted({p for b in built for p in b.untraced})
    for p in untraced:
        print(f"  untraced: {p} is not in site/evidence.json; record the code that wrote it and its source record")
    if untraced and args.strict:
        print(f"error: {len(untraced)} data file(s) with no evidence entry", file=sys.stderr)
        return 1
    if stale and args.strict:
        print(f"error: {stale} cited document(s) changed after their pages were checked", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
