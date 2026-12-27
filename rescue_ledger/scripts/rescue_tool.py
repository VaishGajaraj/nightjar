"""Keep the rescue test ledger as data: check it, and render the README's tables from it.

    python rescue_ledger/scripts/rescue_tool.py check            # fails on a bad row
    python rescue_ledger/scripts/rescue_tool.py render           # rewrite the README tables
    python rescue_ledger/scripts/rescue_tool.py render --check   # fail if the README is stale
    python rescue_ledger/scripts/rescue_tool.py summary          # the counts and the row numbers behind them

`rescue_ledger/data/entries.csv` is the record: one row per published test, or public set of
pictures, of a lookout, a camera or software searching for people, or for objects standing in
for people. The README's counts and tables are generated from it between the `counts:` and
`ledger:` markers, so the prose and the data cannot drift.

A row is refused when a field is empty, a fixed-choice field holds another word, the label does
not start with confirmed, likely or unverified, a quote runs past 25 words, the source has no web
address, an id repeats, more was found than there were chances, misses are "counted" without both
numbers, or the row rests on leaked material or is about Israel or Gaza (the owner's rules).
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "rescue_ledger" / "data" / "entries.csv"
README = ROOT / "rescue_ledger" / "README.md"
FIELDS = ["id", "setting", "date", "tester", "searcher", "platform", "tool", "target_kind", "target", "height", "waves",
          "light", "truth", "empty", "chances", "found", "misses", "false_alarms", "finding", "quote", "source",
          "licence", "label", "added"]
CHOICES = {
    "setting": {"sea", "lake", "mixed", "land"},
    "searcher": {"eyes", "night goggles", "camera and people", "software", "software and people"},
    "platform": {"ship", "helicopter", "plane", "drone", "foot", "mixed", "not stated"},
    "target_kind": {"person in water", "person falling", "raft or boat", "marker", "person on land",
                    "person on land and in water", "aircraft wreck"},
    "light": {"day", "night", "day and night", "not stated", "not read"},
    # How the test knew the right answer. "picture only": someone marked the people they could see
    # in the same pictures, so a person nobody could see is not in the count.
    "truth": {"known", "number only", "picture only", "not stated", "not read"},
    "empty": {"yes", "no", "not stated", "not read"},
    "misses": {"counted", "by distance", "rate only", "not published", "not read"},
    "false_alarms": {"counted", "rate only", "mentioned", "not published", "not read"},
}
LABEL = re.compile(r"^(confirmed|likely|unverified)\b")
URL = re.compile(r"https?://[^\s;)]+")
LEAKED = re.compile(r"\b(?:leaked|leaks?|hacked)\b", re.I)
LEFT_OUT = re.compile(r"\b(?:israel\w*|gaza\w*)\b", re.I)
MARKS = {name: (f"<!-- {name}:start -->", f"<!-- {name}:end -->") for name in ("counts", "ledger")}
HEADER = ["| # | When and who | Searcher and tool | Looking for | Conditions | True position known? | Empty scenes? "
          "| Found / chances | False alarms | What it found | Source | Label |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]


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
        for name, allowed in CHOICES.items():
            if row[name] not in allowed:
                out.append(f"{where}: {name} {row[name]!r} not in the list")
        if not LABEL.match(row["label"]):
            out.append(f"{where}: label must start with confirmed, likely or unverified")
        if not URL.search(row["source"]):
            out.append(f"{where}: source has no web address")
        if any(len(q.split()) > 25 for q in re.findall(r'"([^"]+)"', row["quote"])):
            out.append(f"{where}: a quote runs past 25 words")
        both = row["chances"].isdigit() and row["found"].isdigit()
        if both and int(row["found"]) > int(row["chances"]):
            out.append(f"{where}: more found than there were chances")
        if (row["misses"] == "counted") != both:
            out.append(f"{where}: misses are 'counted' exactly when chances and found are both numbers")
        if (row["waves"] == "not applicable") != (row["setting"] == "land"):
            out.append(f"{where}: waves are 'not applicable' on land and only there")
        text = " ".join(row[f] for f in FIELDS)
        if LEAKED.search(text):
            out.append(f"{where}: rests on leaked material, which this project does not use")
        if LEFT_OUT.search(text):
            out.append(f"{where}: no rows on Israel or Gaza (owner's rule)")
        if "|" in text:
            out.append(f"{where}: a field holds '|', which breaks the table")
    return out


def water(row: dict) -> bool:
    return row["setting"] != "land"


def camera(row: dict) -> bool:
    return row["searcher"] not in ("eyes", "night goggles")


def waves(row: dict) -> bool:
    """True when the row gives a wave or swell height."""

    return any(c.isdigit() for c in row["waves"])


def groups(rows: list[dict]) -> list[tuple[str, list[str]]]:
    """Each count the README states, with the row numbers behind it."""

    def ids(keep):
        return [r["id"] for r in rows if keep(r)]

    def floating(r):
        return water(r) and camera(r) and "in water" in r["target_kind"]

    def measured(r):
        return r["misses"] in ("counted", "by distance", "rate only")

    def lost_on_land(r):
        return (not water(r) and camera(r) and r["target_kind"] != "person falling" and r["truth"] == "known"
                and measured(r))

    return [
        ("Tests in the ledger", ids(lambda r: True)),
        ("Tests over water", ids(water)),
        ("Over water, by eye or with night goggles", ids(lambda r: water(r) and not camera(r))),
        ("... of those, wave height given and misses published",
         ids(lambda r: water(r) and not camera(r) and waves(r) and measured(r))),
        ("Over water, a camera or software looking for someone already in the water", ids(floating)),
        ("... of those, true position known without the picture", ids(lambda r: floating(r) and r["truth"] == "known")),
        ("... and misses published too, as far as I could read", ids(lambda r: floating(r) and r["truth"] == "known" and measured(r))),
        ("... of the same group, wave height given", ids(lambda r: floating(r) and waves(r))),
        ("... of the same group, said to be by day only", ids(lambda r: floating(r) and r["light"] == "day")),
        ("... of the same group, said to include night", ids(lambda r: floating(r) and "night" in r["light"])),
        ("Detectors that watch for someone falling from a ship", ids(lambda r: r["target_kind"] == "person falling")),
        ("Tests on land", ids(lambda r: not water(r))),
        ("On land, a camera or software searching, true position known, misses published", ids(lost_on_land)),
        ("... of those, said to include night", ids(lambda r: lost_on_land(r) and "night" in r["light"])),
        ("Any test that counts its false alarms", ids(lambda r: r["false_alarms"] == "counted")),
    ]


def counts(rows: list[dict]) -> str:
    lines = ["| Count | Tests | Rows |", "|---|---|---|"]
    for name, found in groups(rows):
        shown = "all" if len(found) == len(rows) else ", ".join(found) or "none"
        lines.append(f"| {name} | {len(found)} | {shown} |")
    return "\n".join(lines)


def comma(value: str) -> str:
    return f"{int(value):,}" if value.isdigit() else value


def score(row: dict) -> str:
    if row["misses"] == "counted":
        return f"{comma(row['found'])} / {comma(row['chances'])}"
    if row["misses"] in ("not published", "not read"):
        return f"misses {row['misses']}"
    chances = "" if row["chances"].startswith("not ") else f"; {comma(row['chances'])} chances"
    return {"by distance": "only by distance", "rate only": "only a share"}[row["misses"]] + chances


def line(r: dict) -> str:
    conditions = [f"height: {r['height']}"] if r["height"] != "not applicable" else []
    if water(r):
        conditions.append(f"waves: {r['waves']}")
    conditions.append(f"light: {r['light']}")
    links = ", ".join(f"[{n}]({url})" for n, url in enumerate(URL.findall(r["source"]), 1))
    quote = "" if r["quote"] == "none taken" else f" {r['quote']}"
    cells = [r["id"], f"{r['date']}. {r['tester']}", f"{r['searcher']}: {r['tool']}", r["target"], "; ".join(conditions),
             r["truth"], r["empty"], score(r), r["false_alarms"], r["finding"] + quote, links, r["label"]]
    return "| " + " | ".join(cells) + " |"


def tables(rows: list[dict]) -> str:
    parts = []
    for title, keep in (("### Over water", water), ("### On land", lambda r: not water(r))):
        parts.append("\n".join([title, "", *HEADER, *(line(r) for r in rows if keep(r))]))
    return "\n\n".join(parts)


def rendered(text: str, rows: list[dict]) -> str:
    for name, body in (("counts", counts(rows)), ("ledger", tables(rows))):
        start, end = MARKS[name]
        if start not in text or end not in text:
            raise SystemExit(f"README has no {start} ... {end} markers")
        head, rest = text.split(start, 1)
        text = f"{head}{start}\n{body}\n{end}{rest.split(end, 1)[1]}"
    return text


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
        for name, ids in groups(rows):
            print(f"{len(ids):3d}  {name}: {', '.join(ids) or 'none'}")
        return 0
    text = args.readme.read_text(encoding="utf-8")
    new = rendered(text, rows)
    if args.check:
        if new != text:
            print("rescue_ledger/README.md is out of date with data/entries.csv; run render")
            return 1
        return 0
    args.readme.write_text(new, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
