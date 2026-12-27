# Free radar coverage ledger

Footprints from Microsoft Planetary Computer STAC (sentinel-1-grd), read 2026-12-26T23:21:14Z. Grid 0.25 degrees. A cell is dark in a quarter if it got fewer than 3 distinct passes over its centre. A spell is a run of quarters in which at least 25% of a country's cells were dark.

Counts are of catalogued products in one archive. A country with no spell can still have dark strips smaller than the threshold.

## Dark spells

| Country | From | To | Quarters | Worst share dark |
|---|---|---|---|---|
| Cook Islands (COK) | 2019 Q1 | 2026 Q3 | 31 | 100% |
| Micronesia (FSM) | 2019 Q1 | 2026 Q3 | 31 | 100% |
| Kiribati (KIR) | 2019 Q1 | 2026 Q3 | 31 | 100% |
| Marshall Islands (MHL) | 2019 Q1 | 2026 Q3 | 31 | 100% |
| Niue (NIU) | 2019 Q1 | 2026 Q3 | 31 | 100% |
| Nauru (NRU) | 2019 Q1 | 2026 Q3 | 31 | 100% |
| Tuvalu (TUV) | 2019 Q1 | 2026 Q3 | 31 | 100% |
| French Polynesia (PYF) | 2019 Q1 | 2026 Q3 | 31 | 90% |
| American Samoa (ASM) | 2019 Q1 | 2026 Q3 | 31 | 75% |
| Palau (PLW) | 2019 Q1 | 2025 Q1 | 25 | 100% |
| Maldives (MDV) | 2019 Q1 | 2022 Q4 | 16 | 100% |
| Mongolia (MNG) | 2022 Q1 | 2025 Q2 | 14 | 82% |
| Guam (GUM) | 2022 Q1 | 2025 Q1 | 13 | 100% |
| Solomon Islands (SLB) | 2022 Q1 | 2025 Q1 | 13 | 92% |
| Northern Mariana Islands (MNP) | 2022 Q1 | 2025 Q1 | 13 | 83% |
| Australia (AUS) | 2022 Q1 | 2025 Q1 | 13 | 41% |
| Tonga (TON) | 2019 Q1 | 2021 Q4 | 12 | 36% |
| Guam (GUM) | 2019 Q2 | 2021 Q2 | 9 | 100% |
| North Korea (PRK) | 2022 Q2 | 2024 Q2 | 9 | 61% |
| New Caledonia (NCL) | 2022 Q1 | 2022 Q2 | 2 | 100% |
| Palau (PLW) | 2026 Q2 | 2026 Q3 | 2 | 90% |
| South Korea (KOR) | 2023 Q4 | 2023 Q4 | 1 | 31% |
| Mongolia (MNG) | 2020 Q2 | 2020 Q2 | 1 | 28% |

Full table: `ledger.csv` (one row per country and quarter).
