"""access_ledger/scripts/ledger_tool.py: the rules on rows, and the shipped ledger passes them."""

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("ledger_tool", ROOT / "access_ledger" / "scripts" / "ledger_tool.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)

GOOD = {"id": "1", "date": "2020", "actor": "An agency", "region": "Japan", "kind": "law", "what": "A rule.",
        "quote": '"a short quote"', "source": "https://example.org/rule", "label": "confirmed", "added": "2026-12-19"}


def test_a_good_row_passes():
    assert tool.problems([GOOD]) == []


def test_each_rule_catches_its_fault():
    bad = [dict(GOOD, id="2", label="probably"), dict(GOOD, id="3", region="Mars"), dict(GOOD, id="4", source="a book"),
           dict(GOOD, id="5", quote='"' + "word " * 30 + '"'), dict(GOOD, id="6", region="Israel and Gaza"),
           dict(GOOD, id="7", what="a | b"), dict(GOOD, id="1"), dict(GOOD, id="8", actor="")]
    found = "\n".join(tool.problems([GOOD] + bad))
    for words in ("label must start", "region 'Mars'", "no web address", "past 25 words", "Israel and Gaza",
                  "breaks the table", "id repeats", "empty actor"):
        assert words in found


def test_withdrawn_rows_cannot_come_back():
    # Row 14 rested on a leaked document; row 15a repeated a claim better sources contradict.
    assert set(tool.WITHDRAWN) == {"14", "15a"}
    assert not {r["id"] for r in tool.read()} & set(tool.WITHDRAWN)
    for number in tool.WITHDRAWN:
        assert any("withdrawn" in p for p in tool.problems([dict(GOOD, id=number)]))
    assert any("leaked" in p for p in tool.problems([dict(GOOD, what="A rule, known from a leaked file.")]))
    table = tool.README.read_text(encoding="utf-8").split(tool.START, 1)[1].split(tool.END, 1)[0]
    assert "| 14 |" not in table and "| 15a |" not in table


def test_old_rows_on_israel_and_gaza_stay():
    assert tool.problems([dict(GOOD, region="Israel and Gaza", added="2026-12-16")]) == []


def test_render_replaces_only_the_table():
    text = f"intro\n{tool.START}\nold\n{tool.END}\noutro"
    out = tool.rendered(text, [GOOD])
    assert out.startswith("intro\n") and out.endswith("\noutro") and "| 1 | 2020 | An agency |" in out


def test_shipped_ledger_is_clean_and_rendered():
    rows = tool.read()
    assert tool.problems(rows) == []
    assert tool.rendered(tool.README.read_text(encoding="utf-8"), rows) == tool.README.read_text(encoding="utf-8")


def test_every_document_that_counts_the_rows_agrees_with_the_data():
    # README.md and MANIFESTO.md said 37 rows for days after the ledger had grown to 41.
    n = len(tool.read())
    for name in ("README.md", "MANIFESTO.md", "ROADMAP.md", "access_ledger/README.md"):
        said = re.findall(r"(\d+) dated,? (?:and )?(?:sourced|rows)", (ROOT / name).read_text(encoding="utf-8"))
        assert said, f"{name} no longer states how many rows the ledger has"
        assert set(said) == {str(n)}, f"{name} says {said}, the ledger has {n}"


def _stac_count():
    s = importlib.util.spec_from_file_location("stac_count", ROOT / "access_ledger" / "scripts" / "stac_count.py")
    mod = importlib.util.module_from_spec(s)
    s.loader.exec_module(mod)
    return mod


def test_stac_count_refuses_a_count_cut_short():
    # Made-up pages. The script used to stop at 41 pages and print the part it had read.
    mod = _stac_count()

    def pages(total):
        def fetch(url, body, method="POST"):
            i = body.get("page", 0)
            out = {"features": [{"id": str(i), "properties": {"datetime": f"2025-01-{i % 28 + 1:02d}T00:00:00Z"}}]}
            if i + 1 < total:
                out["links"] = [{"rel": "next", "href": url, "method": "POST", "body": {"page": i + 1}}]
            return out
        return fetch

    got = mod.count("c", [0, 0, 1, 1], "a", "b", fetch=pages(60))
    assert (got["items"], got["distinct_days"], got["pages"]) == (60, 28, 60)
    with pytest.raises(SystemExit):
        mod.count("c", [0, 0, 1, 1], "a", "b", fetch=pages(60), max_pages=50)
