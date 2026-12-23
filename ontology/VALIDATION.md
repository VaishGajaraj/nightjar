# Validation: ontology

## 23 December 2026: fresh re-review

A new reviewer tried to get a finding past the gate without a real check. Six ways worked; each
is closed, with a test (`tests/test_ontology.py`, `tests/test_public.py`). `DESIGN.md`, section 9,
says what each hole was.

| What | What was done | Verdict |
|---|---|---|
| A check survives a change to the data | Changed one digit in a copy of a data file | Hole, closed: reruns now carry a fingerprint of the data |
| A figure found in the text for another reason | Listed the words around every match for all 14 findings that have figures | Hole, closed. One finding (conflict-dark) had passed on a number in a caveat; it now has two checks of its own |
| A hand-written "recomputed: pass" | Recorded one | Hole, closed |
| A check dated in the future | Recorded one | Hole, closed |
| A correction made the same day as a check | Recorded one | Hole, closed |
| A retired finding checked again | Recorded one | Hole, closed |
| A check recorded for different wording | Reworded a finding | Held already |
| Leave-out list in every export file | Exported all files, map included, and searched each for the left-out codes and names | Rows held. Findings were not searched; now one that names a left-out place is not exported (none does today) |
| Figures of every finding that has them | `python -m hontology recheck`, which recomputes them from the saved data | 14 of 14 pass. The new reruns count once a reviewer merges the branch that holds them |
| Counts in `DESIGN.md` and `README.md` | Rebuilt the record and counted | Corrected: 15 findings (was 13 and 14), about 1,130 objects and 2,320 links |
| Test time | Links are now indexed instead of searched one by one, and the graph is built once per test run | 53 tests took 245 seconds; the larger suite now takes about 20 |

The old reruns do not say which data they read, so none of them counts any more. Until the new
ones are merged, no finding passes the gate. That is the safe side to fail on.
