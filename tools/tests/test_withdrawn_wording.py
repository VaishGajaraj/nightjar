"""Tests for tools/withdrawn_wording.py, on small hand-written files."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import withdrawn_wording as ww  # noqa: E402

ENTRY = {
    "id": "who-said-it",
    "old_words": "ESA's mission manager described the plan",
    "find": "mission manager",
    "now": "an ESA talk; the slides do not say who gave it",
    "since": "2026-12-17",
    "recorded_in": "VALIDATION.md",
}


def write(root: Path, name: str, text: str) -> None:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def run(root: Path, entries: list[dict]) -> list[str]:
    write(root, "VALIDATION.md", "\"Mission manager\" is withdrawn: the slides do not say who.\n")
    files = [str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()]
    return ww.problems(root, entries, files)


def test_a_leftover_copy_is_found_with_its_line(tmp_path):
    write(tmp_path, "world/README.md", "# Map\n\nThe mission manager said so.\n")
    found = run(tmp_path, [ENTRY])
    assert len(found) == 1
    assert found[0].startswith("world/README.md:3: ") and "an ESA talk" in found[0]


def test_words_split_over_two_lines_are_still_found(tmp_path):
    write(tmp_path, "README.md", "ESA's\nmission\n  manager described it.\n")
    assert len(run(tmp_path, [ENTRY])) == 1


def test_the_records_of_what_changed_may_quote_the_old_words(tmp_path):
    write(tmp_path, "gapwatch/VALIDATION.md", "This used to credit a mission manager.\n")
    write(tmp_path, "RETRO.md", "We said mission manager.\n")
    assert run(tmp_path, [ENTRY]) == []


def test_a_named_file_may_quote_the_old_words_only_as_often_as_it_says(tmp_path):
    entry = {**ENTRY, "may_quote": {"notes.md": 1}}
    write(tmp_path, "notes.md", "An earlier version said mission manager.\n")
    assert run(tmp_path, [entry]) == []
    write(tmp_path, "notes.md", "An earlier version said mission manager.\n\nThe mission manager said so.\n")
    assert len(run(tmp_path, [entry])) == 1
    write(tmp_path, "notes.md", "All gone.\n")
    assert "no longer" in run(tmp_path, [entry])[0]


def test_an_entry_must_find_its_own_old_words(tmp_path):
    assert "does not find" in run(tmp_path, [{**ENTRY, "find": "mision manager"}])[0]


def test_an_entry_must_be_complete_and_its_record_must_exist(tmp_path):
    assert "needs now" in run(tmp_path, [{**ENTRY, "now": ""}])[0]
    assert "no such file" in run(tmp_path, [{**ENTRY, "recorded_in": "gone.md"}])[0]


def test_the_committed_list_is_clean_against_the_repository():
    entries = json.loads(ww.LIST.read_text(encoding="utf-8"))
    assert entries and ww.problems(ww.ROOT, entries, ww.tracked()) == []
