import importlib.util
import json
import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("evidence_tool", ROOT / "tools/evidence.py")
ev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ev)


def test_every_public_claim_in_this_repository_has_its_chain():
    assert ev.check(ROOT) == []
    assert (ROOT / "evidence/README.md").read_text(encoding="utf-8") == ev.render(ROOT)


def test_numbers_skips_times_and_names_but_not_figures():
    text = "In 2024 Q1 Sentinel-1 saw 1,411 places (53%), from 12 June to 3 July 2024; 2023-24 was 0.7%. See [90](x/12.csv)."
    assert ev.numbers(text) == {"1411", "53", "0.7", "90"}


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A copy of the parts the check reads, so a test can break one link at a time."""

    for name in ("README.md", "EDITORIAL.md"):
        shutil.copy(ROOT / name, tmp_path / name)
    for name in ("evidence", "site/views"):
        shutil.copytree(ROOT / name, tmp_path / name)
    shutil.copy(ROOT / "site/evidence.json", tmp_path / "site/evidence.json")
    # Everything else is read in place: a link to the real file, copied only if a test changes it.
    chains, files, _ = ev.load(ROOT)
    need = set(files) | {s["file"] for c in chains for s in c.get("said_in", [])}
    for f in files.values():
        need |= {f["script"]} if isinstance(f["script"], str) else set(f["script"])
    for f in json.loads((ROOT / "site/evidence.json").read_text(encoding="utf-8"))["files"].values():
        need |= {(f.get("rebuild") or {}).get("doc")} - {None}
    for rel in need:
        target = tmp_path / rel
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to(ROOT / rel)
    assert ev.check(tmp_path) == []
    return tmp_path


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text
    if path.is_symlink():
        path.unlink()
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def area(repo: Path, claim: str):
    for path in (repo / "evidence").glob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        for c in data["claims"]:
            if c["id"] == claim:
                return path, data, c
    raise KeyError(claim)


def broken(repo: Path, words: str) -> None:
    problems = ev.check(repo)
    assert any(words in p for p in problems), problems


def test_a_new_headline_without_a_record_is_refused(repo):
    edit(repo / "README.md", "- **When one satellite broke", "- **A new claim nobody checked.** It was 77%.\n- **When one satellite broke")
    broken(repo, "README.md: no chain of evidence for '**A new claim")


def test_a_new_number_in_a_page_finding_is_refused(repo):
    path = repo / "site/views/nisar.json"
    view = json.loads(path.read_text(encoding="utf-8"))
    view["finding"]["text"] += " Another 64% were missed."
    path.write_text(json.dumps(view), encoding="utf-8")
    broken(repo, "page:nisar: no link for 64")


def test_a_new_page_without_a_record_is_refused(repo):
    view = json.loads((repo / "site/views/nisar.json").read_text(encoding="utf-8"))
    (repo / "site/views/new.json").write_text(json.dumps({**view, "id": "new"}), encoding="utf-8")
    broken(repo, "page:new: no chain of evidence")


def test_a_saved_file_that_changed_is_refused(repo):
    edit(repo / "gapwatch/ledger/world/global.csv", "2019", "2018")
    broken(repo, "global.csv: the file changed since it was fingerprinted")


def test_a_number_that_no_longer_comes_out_of_its_file_is_refused(repo):
    path, data, claim = area(repo, "world-land-dark")
    fig = next(f for f in claim["figures"] if "path" in f and "between" not in f)
    fig["says"] = "61%"
    path.write_text(json.dumps(data), encoding="utf-8")
    broken(repo, "61%: the file gives")


@pytest.mark.parametrize("field, value, words", [
    ("doubts", [], "say what is still uncertain"),
    ("second_check", {}, "second_check needs"),
    ("sources", [], "no source"),
    ("sources", ["nobody"], "no source called nobody"),
])
def test_a_missing_link_is_refused(repo, field, value, words):
    path, data, claim = area(repo, "world-land-dark")
    claim[field] = value
    path.write_text(json.dumps(data), encoding="utf-8")
    broken(repo, words)


def test_a_confirmed_page_may_not_rest_on_a_weak_record(repo):
    path, data, claim = area(repo, "allies-low-average")
    claim["verdict"] = "weak"
    path.write_text(json.dumps(data), encoding="utf-8")
    broken(repo, "page:pacific-allies: says confirmed, but allies-low-average is marked weak")


def test_a_withdrawn_claim_may_not_still_be_made(repo):
    path, data, claim = area(repo, "world-land-dark")
    claim["verdict"] = "withdrawn"
    path.write_text(json.dumps(data), encoding="utf-8")
    broken(repo, "withdrawn, but README.md still says it")


def test_a_source_needs_an_address_and_a_day(repo):
    path = repo / "evidence/shared.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["sources"]["pc-sentinel1"].update(url="", read="last week")
    path.write_text(json.dumps(data), encoding="utf-8")
    broken(repo, "source pc-sentinel1: needs")


def test_a_rebuild_step_that_moved_is_refused(repo):
    path = repo / "site/evidence.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    step = next(f["rebuild"] for f in data["files"].values() if (f.get("rebuild") or {}).get("line"))
    step["line"] += 1
    path.write_text(json.dumps(data), encoding="utf-8")
    broken(repo, "is no longer its rebuild step")


def change(repo: Path, claim: str, **new) -> None:
    path, data, c = area(repo, claim)
    c.update(new)
    for key in [k for k, v in new.items() if v is None]:
        del c[key]
    path.write_text(json.dumps(data), encoding="utf-8")


def test_a_page_must_say_what_else_could_give_its_number(repo):
    change(repo, "fire-flags-burned-villages", rival=None)
    assert any("what else would give the same number" in p for p in ev.check(repo))


@pytest.mark.parametrize("rival", [
    {"else": "Fires burn everywhere.", "answer": "no", "how": "We looked at other villages nearby."},
    {"else": "Fires burn everywhere.", "answer": "ruled out", "how": ""},
    {"else": "", "answer": "open", "how": "Nobody has tested it so far."},
])
def test_the_answer_must_be_one_of_three_and_say_how(repo, rival):
    change(repo, "fire-flags-burned-villages", rival=rival)
    assert any("what else would give the same number" in p for p in ev.check(repo))


def test_a_page_with_a_percentage_must_say_what_it_is_a_share_of(repo):
    change(repo, "war-deaths-dark-share", share=None)
    assert any("a share of what" in p for p in ev.check(repo))
    change(repo, "war-deaths-dark-share", share={"of": "war deaths tied to a known place", "left_out": ""})
    assert any("a share of what" in p for p in ev.check(repo))


def test_claims_that_are_on_no_page_need_neither(repo):
    assert "rival" not in area(repo, "khartoum-no-radar")[2]
    assert ev.check(repo) == []
