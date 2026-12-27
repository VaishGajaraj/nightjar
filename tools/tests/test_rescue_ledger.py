"""rescue_ledger/scripts/rescue_tool.py: the rules on rows, and what the README says about them."""

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("rescue_tool", ROOT / "rescue_ledger" / "scripts" / "rescue_tool.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)

GOOD = {"id": "1", "setting": "sea", "date": "2020", "tester": "A coast guard", "searcher": "software",
        "platform": "drone", "tool": "A camera", "target_kind": "person in water", "target": "A mannequin",
        "height": "50 m", "waves": "1 m", "light": "day", "truth": "known", "empty": "yes", "chances": "20",
        "found": "12", "misses": "counted", "false_alarms": "counted", "finding": "12 of 20.",
        "quote": '"a short quote"', "source": "https://example.org/test", "licence": "not stated", "label": "confirmed",
        "added": "2026-12-27"}


def test_a_good_row_passes():
    assert tool.problems([GOOD]) == []


def test_each_rule_catches_its_fault():
    faults = {
        "empty tester": {"tester": ""},
        "truth 'maybe'": {"truth": "maybe"},
        "label must start": {"label": "probably"},
        "no web address": {"source": "a book"},
        "past 25 words": {"quote": '"' + "word " * 30 + '"'},
        "more found than": {"found": "21"},
        "misses are 'counted' exactly": {"found": "not stated"},
        "waves are 'not applicable'": {"setting": "land"},
        "leaked material": {"finding": "Known from a leaked file."},
        "Israel or Gaza": {"target": "People off Gaza"},
        "breaks the table": {"finding": "a | b"},
    }
    for words, change in faults.items():
        assert any(words in p for p in tool.problems([dict(GOOD, **change)])), words
    assert any("id repeats" in p for p in tool.problems([GOOD, GOOD]))


def test_the_counts_follow_the_rows():
    # One row that would fill the gap the README reports, and one that would not.
    seen = dict(tool.groups([GOOD, dict(GOOD, id="2", truth="picture only", waves="not stated")]))
    assert seen["... and misses published too, as far as I could read"] == ["1"]
    assert seen["... of the same group, wave height given"] == ["1"]


def test_shipped_ledger_is_clean_and_rendered():
    rows = tool.read()
    assert tool.problems(rows) == []
    text = tool.README.read_text(encoding="utf-8")
    assert tool.rendered(text, rows) == text


def test_the_findings_in_words_match_the_counts():
    # The README's numbered findings are written by hand. If a new row changes a count, they must change too.
    n = {name: len(ids) for name, ids in tool.groups(tool.read())}
    words = tool.README.read_text(encoding="utf-8")
    eyes = n["Over water, by eye or with night goggles"]
    assert n["... of those, wave height given and misses published"] == eyes and f"All {eyes} do." in words
    group = n["Over water, a camera or software looking for someone already in the water"]
    known = n["... of those, true position known without the picture"]
    waves = n["... of the same group, wave height given"]
    day, night = n["... of the same group, said to be by day only"], n["... of the same group, said to include night"]
    assert f"{group} rows cover a camera or software" in words and f"Only {waves} gives a wave height" in words
    assert f"Only {known} knew the true position" in words
    assert n["... and misses published too, as far as I could read"] == 0
    assert f"Only {night} of those {group} is known to have run at night" in words
    assert f"Another {day} ran by day, and {group - day - night} do not say" in words
    land = n["On land, a camera or software searching, true position known, misses published"]
    assert f"{land} rows know the true positions and publish misses" in words
    assert f"Only {n['... of those, said to include night']} of them ran at night" in words


def test_a_row_that_is_named_in_the_text_is_the_right_row():
    rows = {r["id"]: r for r in tool.read()}
    assert "Coast Guard" in rows["8"]["tester"] and "infrared" in rows["8"]["tool"]
    assert "SAVIOUR" in rows["35"]["tester"]


def test_every_document_that_counts_the_tests_agrees_with_the_data():
    n = len(tool.read())
    said = re.findall(r"(\d+) published tests", (ROOT / "README.md").read_text(encoding="utf-8"))
    assert said == [str(n)], f"README.md says {said}, the ledger has {n}"
