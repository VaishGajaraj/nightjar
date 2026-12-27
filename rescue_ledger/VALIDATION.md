# Validation log: rescue test ledger

This log records each time the ledger was checked against its sources, what was wrong and what changed.

## 27 December 2026: first version, then two reviews before it was published

**How the sources were read.** Almost every page was read through a web fetch tool. It answers questions about a page, often from a stored copy, and reads only the first 100,000 to 120,000 characters. So the ends of the long US Coast Guard reports were not read, and some scanned tables were garbled. Two pages were read directly in a browser: the Danish paper (row 23) and the abstract of the 1982 test (row 8). Check a quote against the original before you repeat it.

The first version had 31 rows. Two separate reviews followed, by AI agents that had not built it. One compared each row with its source. The other looked for tests that were missing.

**What the reviews changed:**

| What the first version said | What was found | What changed |
|---|---|---|
| No camera test over water gave a wave height, and none was at night | A 2024 test from Croatia did both | Added as row 18. Findings 2 and 3 rewritten |
| Nothing on infrared cameras at sea | The US Coast Guard reported a test in 1982. Only the abstract is free | Added as row 8, with its results marked "not read". Finding 4 added |
| Row 27 (Linz, 2020): only a share published | The paper counts 53 of 57 people and 2 false alarms | Corrected |
| Row 32 (Split): only a share published | Its Table 3 counts 28 found, 3 missed and 370 false alarms | Corrected |
| Row 15 (MOBDrone): the AI "found" 81.8% | It drew a box, but mostly gave it the wrong name | Reworded |
| Row 6: 20 of 328 | True, but a second test in the same report did better, 29 of 82 | Second result added |
| Row 28 (Purdue): one object missed by everyone | Two were | Corrected |
| Row 34: scenes with nobody were part of the test | They were left out of the score | Corrected |
| Rows 2, 5, 11, 12, 16, 19 to 22, 24, 30 and 36 | Smaller gaps or loose wording | Corrected, or marked "not read" |

Three more tests were added: row 11 (Norway, 2018), row 26 (Canada, 2015) and row 33 (Athens, 2022).

**What is still weak:**

- Row 23 could not be reopened in the review. It rests on one reading in a browser.
- Rows 10, 16, 17, 19 and 20 rest on what the makers say about their own products.
- "Not published" means "not found in the part I could read".
- The search was mostly in English. Japanese, Korean and Chinese searches found nothing usable, which does not mean nothing exists.
- These would not open and may matter: the full 1982 report, two UK exercises with drones (2017 and later), and the current US Coast Guard search manual's pages on infrared.
