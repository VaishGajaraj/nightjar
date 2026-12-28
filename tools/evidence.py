"""Keep a chain of evidence for every public claim, and refuse a claim that has none.

    python tools/evidence.py check            # what CI runs; the exit code is the number of problems
    python tools/evidence.py render           # rewrite evidence/README.md from the records
    python tools/evidence.py show CLAIM       # one claim, link by link
    python tools/evidence.py stamp FILE --made 2026-12-26 --how "..."   # after a file is rebuilt

A stranger should be able to start at a sentence and end at the original source. So each
claim has a record in `evidence/*.json` with every link in between:

    the claim          -> where we say it, word for word
    each number in it  -> one cell, or one sum over cells, of a saved file, worked out again here
    each saved file    -> `files`: the exact command, the script, the inputs, the
                          day it was made, a fingerprint (SHA-256), and the last rerun
    each source        -> `sources`: web address, the day it was read, how
    what is uncertain  -> `doubts`, and `second_check`, which says so when one method stands alone

The check fails when
- a finding on a site page, a headline bullet in README.md or a numbered finding in EDITORIAL.md
  has no record, or its record has no link for a number written in it;
- the words a record says we wrote are no longer in the file;
- a number no longer comes out of the saved file;
- a saved file changed since it was last fingerprinted, or its script is gone;
- a source has no web address or no day it was read;
- the doubts or the second check are blank;
- a claim on a page does not say what else would give the same number, or what a percentage in it
  is a share of;
- a page's rebuild step in `site/evidence.json` points at a line that has moved, or a file a page
  reads is described in no area;
- a claim marked withdrawn is still being made.

It cannot tell whether the original source is right, and it does not read numbers written as
words ("two fifths"). A person has to check those.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "evidence"
VERDICTS = {"holds": "Holds", "corrected": "Corrected", "weak": "Weak: read the doubts", "failed-test": "A test that failed, reported as failed",
            "withdrawn": "Withdrawn"}
CHAIN_KEYS = {"id", "claim", "sensitive", "said_in", "pages", "figures", "files", "sources", "second_check", "doubts",
              "verdict", "checked", "how_checked", "rival", "share"}
ANSWERS = ("ruled out", "partly", "open")
STAT_KEYS = {"col", "where", "agg", "ratio", "format"}
DATA_KEYS = {"path", "table", "records", "filter", "derive", "aggregate", "melt", "then_derive"}
FIGURE_KEYS = {"says", "note", "source", "not_recomputed", "between", "divide_by"} | STAT_KEYS | DATA_KEYS
FILE_KEYS = {"command", "script", "inputs", "made", "sha256", "rerun", "private_inputs", "note"}
SOURCE_KEYS = {"name", "url", "read", "how"}
# Text that only names a time or a thing: 2024, 2023-24, Q1, 12 June, June 2024, Sentinel-1, A-2.
NUMBER = re.compile(r"(?<![\w.])(?<![A-Za-z]-)\d[\d,]*(?:\.\d+)?")
MONTH = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"
TIMES = re.compile(rf"\b(?:19|20)\d\d(?:\s?[-–/]\s?\d\d(?:\d\d)?)?\b(?!,\d)|\bQ[1-4]\b|\b\d{{1,2}} {MONTH}\b|\b{MONTH} \d{{1,2}}\b(?!%|,\d)")
LINK = re.compile(r"\]\([^)]*\)|https?://\S+|`[^`]*`")
DAY = re.compile(r"^20\d\d-\d\d-\d\d$")


def site():
    """The site builder, for the one way this repository reads a table and writes a number."""

    if "nightjar_site_build" not in sys.modules:
        spec = importlib.util.spec_from_file_location("nightjar_site_build", ROOT / "site/build.py")
        module = importlib.util.module_from_spec(spec)
        sys.modules["nightjar_site_build"] = module
        spec.loader.exec_module(module)
        module.GIT_ANSWERS = {}  # ask git once per file: hundreds of figures read the same few files
    return sys.modules["nightjar_site_build"]


def numbers(text: str) -> set[str]:
    """The numbers a sentence states: no years, days, quarters, links or names like Sentinel-1."""

    text = TIMES.sub(" ", LINK.sub(" ", text))
    return {n.rstrip(",").replace(",", "") for n in NUMBER.findall(text)}


def flat(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def load(root: Path):
    """Every area's claims, files and sources. An area is one JSON file; areas may cite each
    other's files and sources, but each is described once."""

    chains, files, sources = [], {}, {}
    for path in sorted((root / FOLDER).glob("*.json")):
        area = json.loads(path.read_text(encoding="utf-8"))
        chains += [{**c, "_group": path.stem} for c in area.get("claims", [])]
        for name, into in (("files", files), ("sources", sources)):
            twice = set(area.get(name, {})) & set(into)
            if twice:
                raise SystemExit(f"{path.name}: described in two areas: {', '.join(sorted(twice))}")
            into.update(area.get(name, {}))
    return chains, files, sources


def public_claims(root: Path) -> list[tuple[str, str]]:
    """(place, text) of everything that needs a chain. A place is a site page's id, or a file
    with the words that open the claim."""

    out = []
    for path in sorted((root / "site/views").glob("*.json")):
        view = json.loads(path.read_text(encoding="utf-8"))
        f = view["finding"]
        out.append((f"page:{view['id']}", " ".join([f["text"], f.get("short", "")])))
    readme = (root / "README.md").read_text(encoding="utf-8")
    section = re.search(r"^## What we found so far\n(.*?)^## ", readme, re.S | re.M)
    if section:
        for bullet in re.findall(r"^- (\*\*.*?)$", section[1], re.M):
            out.append(("README.md", bullet))
    editorial = root / "EDITORIAL.md"
    if editorial.exists():
        text = editorial.read_text(encoding="utf-8")
        for block in re.findall(r"^### ([A-Z]\. .*?)(?=^#{2,3} |\Z)", text, re.S | re.M):
            hook = re.search(r"\*\*Hook\.\*\*(.*?)(?=\n- \*\*|\Z)", block, re.S)
            out.append(("EDITORIAL.md", block.split("\n", 1)[0] + "\n" + (hook[1] if hook else "")))
    return out


def figure_value(fig: dict, names, cache: dict):
    s = site()
    data = {k: fig[k] for k in DATA_KEYS if k in fig}
    stat = {k: fig[k] for k in STAT_KEYS if k in fig}
    ratio = fig.get("ratio", {})
    columns = [c for c in [fig.get("col"), *fig.get("where", {}), ratio.get("num"), ratio.get("den"), ratio.get("by")] if c]
    key = json.dumps([data, sorted(set(columns))], sort_keys=True)
    if key not in cache:
        cache[key] = s.load_dataset({"id": "d", "columns": sorted(set(columns)), **data}, names, {})
    value = s.stat_value({"label": fig["says"], "dataset": "d", **stat}, {"d": cache[key]})
    return value / fig["divide_by"] if "divide_by" in fig else value


def check_figure(fig: dict, sources: dict, names, cache: dict) -> str | None:
    extra = set(fig) - FIGURE_KEYS
    if extra or "says" not in fig:
        return f"unknown or missing key {', '.join(sorted(extra)) or 'says'}"
    if "source" in fig:
        return None if fig["source"] in sources else f"{fig['says']}: no source called {fig['source']}"
    if "not_recomputed" in fig:
        return None if len(fig["not_recomputed"]) > 15 else f"{fig['says']}: say why it is not worked out again"
    if "path" not in fig:
        return f"{fig['says']}: no file, source or reason"
    try:
        value = figure_value(fig, names, cache)
    except Exception as exc:  # a missing column, file or row all mean the link is broken
        return f"{fig['says']}: {type(exc).__name__}: {exc}"
    if "between" in fig:
        low, high = fig["between"]
        return None if low <= value <= high else f"{fig['says']}: the file gives {value:.4g}, not {low} to {high}"
    shown = site().fmt(value, fig.get("format", "auto"))
    if numbers(shown) and numbers(shown) == numbers(fig["says"]):
        return None
    return f"{fig['says']}: the file gives {shown}"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def files_of(chain: dict) -> set[str]:
    out = set(chain.get("files", []))
    for fig in chain.get("figures", []):
        path = fig.get("path", [])
        out |= {path} if isinstance(path, str) else set(path)
    if chain.get("second_check", {}).get("file"):
        out.add(chain["second_check"]["file"])
    return out


def bad_day(text) -> bool:
    if not DAY.match(str(text or "")):
        return True
    try:
        return date.fromisoformat(text) > date.today()
    except ValueError:
        return True


def unasked(c: dict) -> list[str]:
    """The two questions a claim must answer before it goes on a page.

    Most of our wrong headlines had the right number. Either something else would have given
    the same number, or the words did not say what the number was a share of.
    """

    out, rival, share = [], c.get("rival") or {}, c.get("share") or {}
    if len(rival.get("else", "")) < 15 or rival.get("answer") not in ANSWERS or len(rival.get("how", "")) < 15:
        out.append(f"say what else would give the same number (rival: else, answer as {', '.join(ANSWERS)}, how)")
    if "%" in c.get("claim", "") and not (share.get("of") and share.get("left_out")):
        out.append("a share of what? say what the percentage counts and what it leaves out (share: of, left_out)")
    return out


def check(root: Path = ROOT) -> list[str]:
    chains, files, sources = load(root)
    problems, cache, names = [], {}, site().Names()
    ids = [c["id"] for c in chains]
    problems += [f"{i}: two records with this id" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for c in chains:
        at = f"{c['_group']}/{c['id']}"
        extra = set(c) - CHAIN_KEYS - {"_group"}
        if extra:
            problems.append(f"{at}: unknown key {', '.join(sorted(extra))}")
        if c.get("verdict") not in VERDICTS:
            problems.append(f"{at}: verdict must be one of {', '.join(VERDICTS)}")
        if not c.get("claim") or bad_day(c.get("checked")) or not c.get("how_checked"):
            problems.append(f"{at}: needs the claim, the day it was checked and how")
        if not c.get("doubts"):
            problems.append(f"{at}: say what is still uncertain")
        second = c.get("second_check", {})
        if "independent" not in second or not second.get("what"):
            problems.append(f"{at}: second_check needs \"independent\" (true or false) and \"what\"")
        if c.get("pages") and c.get("verdict") != "withdrawn":
            problems += [f"{at}: {line}" for line in unasked(c)]
        if not c.get("sources"):
            problems.append(f"{at}: no source")
        problems += [f"{at}: no source called {s}" for s in c.get("sources", []) if s not in sources]
        problems += [f"{at}: no files entry for {f}" for f in sorted(files_of(c)) if f not in files]
        if not files_of(c) and not any("source" in f for f in c.get("figures", [])):
            problems.append(f"{at}: no saved file and no sourced figure behind it")
        for fig in c.get("figures", []):
            bad = check_figure(fig, sources, names, cache)
            if bad:
                problems.append(f"{at}: {bad}")
        stated = numbers(c.get("claim", ""))
        linked = set().union(*[numbers(f.get("says", "")) for f in c.get("figures", [])])
        if stated - linked:
            problems.append(f"{at}: no link for {', '.join(sorted(stated - linked))} in the claim")
        for place in c.get("said_in", []):
            path = root / place["file"]
            found = path.exists() and flat(place["words"]) in flat(path.read_text(encoding="utf-8"))
            if c.get("verdict") == "withdrawn" and found:
                problems.append(f"{at}: withdrawn, but {place['file']} still says it")
            elif c.get("verdict") != "withdrawn" and not found:
                problems.append(f"{at}: {place['file']} no longer says {place['words'][:60]!r}")

    for rel, f in files.items():
        extra, path = set(f) - FILE_KEYS, root / rel
        if extra:
            problems.append(f"file {rel}: unknown key {', '.join(sorted(extra))}")
        if not path.exists():
            problems.append(f"file {rel}: no such file")
        elif sha(path) != f.get("sha256"):
            problems.append(f"file {rel}: the file changed since it was fingerprinted; check it, then run"
                            f" python tools/evidence.py stamp {rel}")
        if not f.get("command") or not f.get("inputs") or bad_day(f.get("made")):
            problems.append(f"file {rel}: needs the command, the inputs and the day it was made")
        for script in [f["script"]] if isinstance(f.get("script"), str) else f.get("script", [None]):
            if not script or not (root / script).exists():
                problems.append(f"file {rel}: no script at {script}")
        rerun = f.get("rerun", "")
        if rerun is not None and (not isinstance(rerun, dict) or bad_day(rerun.get("date")) or not rerun.get("result")):
            problems.append(f"file {rel}: rerun needs a date and a result, or null when it never was")
    for sid, s in sources.items():
        if set(s) - SOURCE_KEYS or not s.get("name") or not str(s.get("url", "")).startswith("http") or bad_day(s.get("read")) or not s.get("how"):
            problems.append(f"source {sid}: needs a name, a web address, the day it was read and how")

    pages = root / "site/evidence.json"
    for rel, f in (json.loads(pages.read_text(encoding="utf-8"))["files"] if pages.exists() else {}).items():
        if rel not in files:
            problems.append(f"site/evidence.json {rel}: a page reads it, but no area in {FOLDER}/ describes it")
        step = f.get("rebuild") or {}
        if step.get("line"):
            lines = (root / step["doc"]).read_text(encoding="utf-8").split("\n")
            if not step.get("starts") or step["line"] > len(lines) or not lines[step["line"] - 1].strip().startswith(step["starts"]):
                problems.append(f"site/evidence.json {rel}: line {step['line']} of {step['doc']} is no longer its rebuild step")

    live = [c for c in chains if c.get("verdict") != "withdrawn"]
    for place, text in public_claims(root):
        if place.startswith("page:"):
            mine = [c for c in live if place[5:] in c.get("pages", [])]
        else:
            mine = [c for c in live if any(s["file"] == place and flat(s["words"]) in flat(text) for s in c.get("said_in", []))]
        if not mine:
            problems.append(f"{place}: no chain of evidence for {flat(text)[:80]!r}")
            continue
        if place.startswith("page:"):
            view = json.loads((root / "site/views" / f"{place[5:]}.json").read_text(encoding="utf-8"))
            if view["finding"]["label"] == "confirmed":
                problems += [f"{place}: says confirmed, but {c['id']} is marked {c['verdict']}"
                             for c in mine if c.get("verdict") in ("weak", "failed-test")]
        linked = set().union(*[numbers(f.get("says", "")) for c in mine for f in c.get("figures", [])])
        missing = numbers(text) - linked
        if missing:
            problems.append(f"{place}: no link for {', '.join(sorted(missing))} in {flat(text)[:60]!r}")
    return problems


RULES = {"gt": "over", "gte": "at least", "lt": "under", "lte": "at most", "equals": "is", "not_equals": "is not"}


def in_words(want) -> str:
    """A filter as a reader would say it: `2022 Q1 to 2025 Q1`, `at least 0.25`."""

    if isinstance(want, dict):
        return " and ".join(f"{RULES.get(k, k)} {in_words(v)}" for k, v in want.items())
    if isinstance(want, list):
        return f"{want[0]} to {want[-1]} ({len(want)} in all)" if len(want) > 4 else " or ".join(map(str, want))
    return str(want)


def link_of(fig: dict, sources: dict) -> str:
    if "source" in fig:
        text = f"from [{sources[fig['source']]['name']}]({sources[fig['source']]['url']})"
    elif "not_recomputed" in fig:
        text = f"not worked out again: {fig['not_recomputed']}"
    else:
        paths = [fig["path"]] if isinstance(fig["path"], str) else fig["path"]
        rows = ", ".join(f"{k} {in_words(v)}" for k, v in fig.get("where", {}).items())
        column = fig.get("col") or f"{fig['ratio']['num']} / {fig['ratio']['den']}"
        agg = {"first": "", "count": "number of rows with "}.get(fig.get("agg", "first"), fig.get("agg", "") + " of ")
        text = f"{' + '.join(f'[`{p}`](../{p})' for p in paths)}, {agg}`{column}`" + (f" where {rows}" if rows else "")
    return text + (f". {fig['note']}" if fig.get("note") else "")


def describe(c: dict, files: dict, sources: dict) -> str:
    second = c["second_check"]
    out = [f"### {c['claim']}", "", f"**{VERDICTS[c['verdict']]}.** Checked {c['checked']}: {c['how_checked']}", ""]
    said = [f"[{p}](../site/views/{p}.json) page" for p in c.get("pages", [])]
    said += sorted({f"[{s['file']}](../{s['file']})" for s in c.get("said_in", [])})
    if said:
        out += [f"- **Where we {'said' if c['verdict'] == 'withdrawn' else 'say'} it:** {', '.join(said)}"]
    out += [f"- **{f['says']}:** {link_of(f, sources)}" for f in c.get("figures", [])]
    for rel in sorted(files_of(c)):
        f = files[rel]
        last = f"rerun {f['rerun']['date']}: {f['rerun']['result']}" if f.get("rerun") else "never rerun since"
        out += [f"- **File** [`{rel}`](../{rel}): made {f['made']} with `{f['command']}`; {last}"]
    out += [f"- **Source:** [{sources[s]['name']}]({sources[s]['url']}), read {sources[s]['read']} ({sources[s]['how']})" for s in c["sources"]]
    out += [f"- **Second, separate check:** {'yes' if second['independent'] else 'none; one method only'}. {second['what']}"]
    if c.get("rival"):
        out += [f"- **What else would give this number?** {c['rival']['else']} **{c['rival']['answer'].capitalize()}.** {c['rival']['how']}"]
    if c.get("share"):
        out += [f"- **A share of what?** {c['share']['of']}. Left out: {c['share']['left_out']}."]
    out += [f"- **Still uncertain:** {d}" for d in c["doubts"]]
    return "\n".join(out) + "\n"


def render(root: Path = ROOT) -> str:
    chains, files, sources = load(root)
    chains.sort(key=lambda c: (not c.get("sensitive"), c["verdict"] == "withdrawn"))
    n = len(chains)
    alone = sum(not c["second_check"]["independent"] for c in chains if c["verdict"] != "withdrawn")
    head = (root / FOLDER / "ABOUT.md").read_text(encoding="utf-8").rstrip()
    out = [head, "", f"There are {n} claims here. {alone} of them rest on one method only, and each says so.", "",
           "| Claim | State | Second check | Could something else give this number? |", "|---|---|---|---|"]
    for c in chains:
        slug = re.sub(r"[^\w\- ]", "", c["claim"].lower()).replace(" ", "-")
        out.append(f"| [{c['claim']}](#{slug}) | {VERDICTS[c['verdict']]} | {'yes' if c['second_check']['independent'] else 'no'} | {(c.get('rival') or {}).get('answer', 'not asked yet')} |")
    for title, keep in (("The most sensitive claims", True), ("The rest", False)):
        out += ["", f"## {title}", ""] + [describe(c, files, sources) for c in chains if bool(c.get("sensitive")) is keep]
    return "\n".join(out).rstrip() + "\n"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    sub.add_parser("render")
    sub.add_parser("show").add_argument("claim")
    st = sub.add_parser("stamp")
    st.add_argument("file")
    st.add_argument("--made", help="the day the file was made again (YYYY-MM-DD)")
    st.add_argument("--how", help="what the rerun showed")
    a = p.parse_args(argv)
    if a.cmd == "check":
        problems = check()
        page = ROOT / FOLDER / "README.md"
        if not problems and (not page.exists() or page.read_text(encoding="utf-8") != render()):
            problems.append("evidence/README.md is out of date: run python tools/evidence.py render")
        for line in problems:
            print(line)
        print(f"{len(problems)} problems")
        return min(len(problems), 100)
    if a.cmd == "render":
        (ROOT / FOLDER / "README.md").write_text(render(), encoding="utf-8")
        return 0
    chains, files, sources = load(ROOT)
    if a.cmd == "show":
        found = [c for c in chains if c["id"] == a.claim]
        print(describe(found[0], files, sources) if found else f"no claim called {a.claim}")
        return 0 if found else 1
    for path in sorted((ROOT / FOLDER).glob("*.json")):
        area = json.loads(path.read_text(encoding="utf-8"))
        entry = area.get("files", {}).get(a.file)
        if entry is None:
            continue
        entry["sha256"] = sha(ROOT / a.file)
        if a.made:
            entry["made"] = a.made
        if a.how:
            entry["rerun"] = {"date": date.today().isoformat(), "result": a.how}
        path.write_text(json.dumps(area, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0
    print(f"{a.file} is in no area's files; add its command, script and inputs first")
    return 1


if __name__ == "__main__":
    sys.exit(main())
