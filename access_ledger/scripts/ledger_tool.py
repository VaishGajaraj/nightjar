"""Keep the access ledger as data: check it, and render the README's table from it.

    python access_ledger/scripts/ledger_tool.py check            # fails on a bad row
    python access_ledger/scripts/ledger_tool.py render           # rewrite the README table
    python access_ledger/scripts/ledger_tool.py render --check   # fail if the README is stale
    python access_ledger/scripts/ledger_tool.py summary          # rows per region, kind and label

`access_ledger/data/entries.csv` is the record: one row per dated restriction, delay or
reprioritisation, with the actor, a region and kind for filtering, a quote of 25 words or
fewer, the source address, a label and the day the row was added. The README's table is
generated from it between the two `ledger:` markers, so the prose and the data cannot drift.

A row is refused when a field is empty, the label does not start with confirmed, likely or
unverified, the quote runs past 25 words, the source has no web address, an id repeats, or
the region or kind is not in the lists below. New rows on Israel and Gaza are refused
(out of scope since 17 December 2026); rows added before that stay. A withdrawn row's
number can't be used again, and a row that says it rests on leaked material is refused.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "access_ledger" / "data" / "entries.csv"
README = ROOT / "access_ledger" / "README.md"
FIELDS = ["id", "date", "actor", "region", "kind", "what", "quote", "source", "label", "added"]
REGIONS = {"United States", "Europe", "Germany", "Global", "Middle East", "Israel and Gaza", "Russia and Ukraine",
           "China", "India", "Japan", "South Korea", "Taiwan", "Australia", "Southeast Asia", "Pacific Islands"}
KINDS = {"law", "regulation", "policy", "priority", "capacity loss", "capacity restored", "data release",
         "company hold", "company access control", "company commitment", "company practice", "government decision",
         "government agreement", "government guidance", "sanction", "accusation"}
LABEL = re.compile(r"^(confirmed|likely|unverified)\b")
URL = re.compile(r"https?://\S+")
START, END = "<!-- ledger:start -->", "<!-- ledger:end -->"
WITHDRAWN = {"14": "it rested on a leaked document", "15a": "a copied claim that better sources contradict"}
LEAKED = re.compile(r"\b(?:leaked|leaks?|hacked)\b", re.I)
FROZEN_REGION = ("Israel and Gaza", "2026-12-17")
HEADER = ["| # | Date | Actor | What was restricted, delayed or deprioritised | Short quote | Source | Label |",
          "|---|------|-------|-----------------------------------------------|-------------|--------|-------|"]


def read(path: Path = DATA) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def problems(rows: list[dict]) -> list[str]:
    out, seen = [], set()
    for n, row in enumerate(rows, 2):
        where = f"row {n} (id {row.get('id', '?')})"
        missing = [f for f in FIELDS if not (row.get(f) or "").strip()]
        if missing:
            out.append(f"{where}: empty {', '.join(missing)}")
            continue
        if row["id"] in seen:
            out.append(f"{where}: id repeats")
        seen.add(row["id"])
        if not LABEL.match(row["label"]):
            out.append(f"{where}: label must start with confirmed, likely or unverified")
        if row["region"] not in REGIONS:
            out.append(f"{where}: region {row['region']!r} not in the list")
        if row["kind"] not in KINDS:
            out.append(f"{where}: kind {row['kind']!r} not in the list")
        if not URL.search(row["source"]):
            out.append(f"{where}: source has no web address")
        quoted = re.findall(r'"([^"]+)"', row["quote"])
        if any(len(q.split()) > 25 for q in quoted):
            out.append(f"{where}: a quote runs past 25 words")
        if row["id"] in WITHDRAWN:
            out.append(f"{where}: this row was withdrawn ({WITHDRAWN[row['id']]}); don't bring it back or reuse the number")
        if LEAKED.search(" ".join(row[f] for f in FIELDS)):
            out.append(f"{where}: rests on leaked material, which this project does not use")
        if row["region"] == FROZEN_REGION[0] and row["added"] >= FROZEN_REGION[1]:
            out.append(f"{where}: no new rows on Israel and Gaza (out of scope since 17 Dec 2026)")
        if "|" in "".join(row[f] for f in FIELDS):
            out.append(f"{where}: a field holds '|', which breaks the table")
    return out


def table(rows: list[dict]) -> str:
    lines = list(HEADER)
    for r in rows:
        lines.append("| " + " | ".join([r["id"], r["date"], r["actor"], r["what"], r["quote"], r["source"], r["label"]])
                     + " |")
    return "\n".join(lines)


def rendered(text: str, rows: list[dict]) -> str:
    if START not in text or END not in text:
        raise SystemExit(f"README has no {START} ... {END} markers")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{START}\n{table(rows)}\n{END}{tail}"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["check", "render", "summary"])
    parser.add_argument("--check", action="store_true", help="with render: fail if the README is out of date")
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--readme", type=Path, default=README)
    args = parser.parse_args(argv)
    rows = read(args.data)
    if args.command == "check":
        found = problems(rows)
        for p in found:
            print(p)
        print(f"{len(rows)} rows; {len(found)} problem(s)")
        return min(len(found), 100)
    if args.command == "summary":
        for name in ("region", "kind"):
            print(f"## by {name}")
            for key, n in Counter(r[name] for r in rows).most_common():
                print(f"{n:3d}  {key}")
        print("## by label")
        for key, n in Counter(LABEL.match(r["label"]).group(1) for r in rows if LABEL.match(r["label"])).most_common():
            print(f"{n:3d}  {key}")
        return 0
    text = args.readme.read_text(encoding="utf-8")
    new = rendered(text, rows)
    if args.check:
        if new != text:
            print("access_ledger/README.md is out of date with data/entries.csv; run render")
            return 1
        return 0
    args.readme.write_text(new, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
