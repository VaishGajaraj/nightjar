"""Count the links missing from the chain of evidence behind `data/claims.jsonl`.

    python aid_rebuild/claim_gaps.py            # counts
    python aid_rebuild/claim_gaps.py --list     # and the claim ids

A claim should carry a web address, the words it rests on, and a day someone read the page.
The claims have no field for the day they were first read, so the only day on record is the
one in `data/rechecks.json`, written when a second reader opened the page again.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def gaps(data: Path = DATA) -> dict[str, list[str]]:
    rows = [json.loads(l) for l in (data / "claims.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    dated = {c["claim"] for c in json.loads((data / "rechecks.json").read_text(encoding="utf-8")) if c.get("date")}
    out = {
        "no web address": [r["id"] for r in rows if not str(r.get("url", "")).startswith("https://")],
        "no saved words from the page": [r["id"] for r in rows if not str(r.get("quote") or "").strip()],
        "no day read (never opened a second time)": [r["id"] for r in rows if r["id"] not in dated],
    }
    out["marked confirmed, but no saved words"] = [r["id"] for r in rows if r["label"] == "confirmed" and r["id"] in out["no saved words from the page"]]
    out["neither saved words nor a day read"] = [i for i in out["no saved words from the page"] if i not in dated]
    print(f"{len(rows)} claims")
    return out


def main(argv: list[str]) -> int:
    for name, ids in gaps().items():
        print(f"{len(ids):4d}  {name}" + (": " + ", ".join(ids) if "--list" in argv and ids else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
