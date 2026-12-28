"""Fail CI if words we have already taken back are still used somewhere else.

    python tools/withdrawn_wording.py            # check the files tracked by git
    python tools/withdrawn_wording.py --prove    # and show each entry finds the old mistake in history

When a sentence turns out to be wrong it is usually fixed in the file where someone noticed
it, and the copies in other files stay. So every sentence we take back goes on the list in
`tools/withdrawn_wording.json`, and this check looks for it in every text file.

An entry holds the old words, a pattern that finds them (`find`), what is true now, the day
and the file that records the change. The records themselves (any VALIDATION.md, RETRO.md,
`withdrawn.jsonl` and the ontology's log) may quote old words. Any other file may do so only if the entry
names it under `may_quote`, with how many times.

What it can't see: a mistake nobody has found yet, a correction nobody added to the list,
and the same wrong idea in new words.

The exit code is the number of problems, capped at 100.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIST = ROOT / "tools" / "withdrawn_wording.json"
TEXT = {".md", ".json", ".jsonl", ".csv", ".srt", ".txt", ".html", ".py", ".toml", ".yml"}
RECORDS = {"VALIDATION.md", "RETRO.md", "withdrawn.jsonl"}
SKIP = ("tools/withdrawn_wording", "tools/tests/", "ontology/log/", "ontology/branches/")
NEEDED = ("old_words", "find", "now", "since", "recorded_in")


def tracked() -> list[str]:
    return subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()


def finder(entry: dict) -> re.Pattern:
    """The entry's pattern, with any space also matching a line break."""
    return re.compile(entry["find"].replace(" ", r"\s+"), re.I)


def problems(root: Path, entries: list[dict], files: list[str]) -> list[str]:
    found, ready = [], []
    for e in entries:
        missing = [k for k in NEEDED if not e.get(k)]
        if missing:
            found.append(f"list entry {e.get('id')}: needs {', '.join(missing)}")
        elif not finder(e).search(e["old_words"]):
            found.append(f"list entry {e['id']}: its pattern does not find its own old words")
        elif not (root / e["recorded_in"]).is_file():
            found.append(f"list entry {e['id']}: no such file as {e['recorded_in']}")
        else:
            ready.append((e, finder(e), dict(e.get("may_quote", {}))))

    for name in files:
        path = root / name
        if path.suffix not in TEXT or path.name in RECORDS or name.startswith(SKIP) or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for e, pattern, allowed in ready:
            hits = list(pattern.finditer(text))
            quota = allowed.pop(name, 0)
            if hits and len(hits) != quota:
                lines = ", ".join(str(text.count("\n", 0, h.start()) + 1) for h in hits[1:])
                found.append(f"{name}:{text.count(chr(10), 0, hits[0].start()) + 1}: {e['old_words']!r} was taken back on"
                             f" {e['since']} ({e['recorded_in']}). Now: {e['now']}" + (f" (also line {lines})" if lines else ""))
            elif quota and not hits:
                found.append(f"list entry {e['id']}: {name} no longer quotes the old words; drop it from may_quote")
    return found


def prove(entries: list[dict]) -> list[str]:
    """Run each pattern on the old commit where the words were live. Needs the full git history."""
    bad = []
    for e in entries:
        for place in e.get("was_live_at", []):
            old = subprocess.run(["git", "show", place], cwd=ROOT, capture_output=True, text=True)
            hit = finder(e).search(old.stdout) if old.returncode == 0 else None
            print(f"{'found  ' if hit else 'MISSED '} {place}  {e['id']}")
            if not hit:
                bad.append(place)
    return bad


def main(argv: list[str]) -> int:
    entries = json.loads(LIST.read_text(encoding="utf-8"))
    found = problems(ROOT, entries, tracked())
    for line in found:
        print(line)
    print(f"{len(entries)} taken-back sentences looked for, {len(found)} problems")
    if "--prove" in argv:
        found += prove(entries)
    return min(len(found), 100)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
