# A second event list (26 December 2026)

The claim that most of Sudan's recorded war deaths in 2024 fell where free radar was dark
rested on one event list, UCDP's. This folder tests it with a list from another publisher.

**In 2024, 87% of the incidents on the second list were where free radar was dark. It was 71% in
2023 and 36% in 2025.** [confirmed for this list and this archive] UCDP's own share of events is
91%, 63% and 37%.

## The second list

Insecurity Insight records attacks on hospitals, schools, aid workers and camps, and explosive
weapons that hit them. It has its own team and its own files, free to use on the UN's data
exchange (HDX), licence CC BY-SA. We used its five worldwide files and counted each incident once.

It is not a list of all war deaths. It can test **where** the violence was. It can't confirm how
many died. Both lists read news reports, so some incidents will be on both.

## Method

The list names the state but hides the exact place. So we spread each incident over its state. If
80% of a state's land was dark that quarter, an incident there counts as 0.8 dark. State outlines
are the UN's. Dark means fewer than three passes in the quarter, as everywhere else here.

The low number counts only states that were wholly dark. The high number counts every state with
any dark land. The truth must lie between them.

## What we said would count as agreement

We wrote six tests in the script before counting, on the same day. We had already seen the column
names and the number of rows. We had not seen any count by state, year or radar.

| Test | Result | Passed |
|---|---|---|
| The state method gives nearly UCDP's exact count on UCDP's own events (within 10 points) | 2023: 68% against 63%. 2024: 91% against 91%. 2025: 30% against 37% | yes |
| Sudan 2024 is at least 80% dark | 87% (low 42%, high 97%) | yes |
| 2024 is darker than 2023 and 2025 | 87%, 71%, 36% | yes |
| 2023 and 2025 are within 15 points of UCDP's share of events | 71% against 63%, 36% against 37% | yes |
| The world without Sudan is at most 3% dark, each year 2022 to 2025 | 3.5%, 3.0%, 2.5%, 0.7% | **no, 2022 failed** |
| Sudan has at least half of the world's dark incidents, 2022 to 2024 | 72% | yes |

**The failed test.** Outside Sudan we used the share of the whole country that was dark. That is
rough: the high number is 11% to 21%. In South Sudan and Libya, for example, it counts empty dark land. After seeing the failure
we split seven more countries by state. That gave 2.7%, 2.5%, 2.0% and 0.6%. We did not plan that
step, so the test still counts as failed.

## Deaths

The second list names 441 aid workers, health workers, teachers, students and camp residents
killed in Sudan in 2024. 89% of them were in the dark by the same method (low 21%, high 97%). It
was 27% of 283 in 2023 and 37% of 1,099 in 2025. UCDP's shares of deaths are 17%, 90% and 8% for
2023, 2024 and 2025. So 2024 fits well and 2025 does not. The two lists count different people, and
we set no pass mark for this. A person who fits two groups may be counted twice.

The UN Human Rights Office counted 3,933 civilians killed from 16 December 2023 to 15 November
2024. It names Gezira as the worst-hit state, then North Darfur and Khartoum.[^un] In every quarter
of 2024, all of Gezira and Khartoum and 93% of North Darfur were dark.

## What it does not settle

- **The radar side is still one archive.** Both lists were matched to Microsoft's copy. NASA's
  saved table has the same share of Sudan dark in every quarter of 2024 (82%), but it has no
  split by state.
- **The 85% is not confirmed.** That number is Sudan's share of dark deaths. This list gives its
  share of dark incidents, 72%.
- **The world's share of deaths in the dark is not confirmed.** With Sudan included, 4% to 11% of this
  list's incidents were dark each year. It records more of Sudan than UCDP does.
- **ACLED was not used.** ACLED keeps the largest other list of war deaths, with counts by district
  on HDX. Its user agreement (1 November 2026) says software may read its data only through its own
  sign-in service, and that companies need a licence. We found this after downloading the files. We had
  looked only at the column names and first rows. We deleted the files and counted nothing. ACLED's
  permission would allow a direct test of the 90%.

Rows for Israel and Palestine are left out of the world count.

## Files

- `sudan.csv`: Sudan by year, for both lists. `total` is incidents, events or deaths.
  `no_state_known` was left out.
- `world.csv`: the world and six countries. `method` says which way the countries were split. Rows
  with fewer than five incidents are left out.

The incident files and the counts by state stay out of git.

## Rerun

```
python gapwatch/scripts/second_list.py fetch --cache local/second_list
python gapwatch/scripts/second_list.py radar --cache local/second_list --states sdn_admin1.geojson
python gapwatch/scripts/second_list.py more  --cache local/second_list --outlines ne_10m_admin_1_states_provinces.geojson
python gapwatch/scripts/second_list.py count --cache local/second_list --states sdn_admin1.geojson \
    --ucdp GEDEvent_v26_1.csv --out gapwatch/ledger/conflict/second_list
```

`sdn_admin1.geojson` is in the `cod-ab-sdn` dataset on data.humdata.org. The publisher updates its
files each week, so a later run can differ by a few incidents.

Data: Insecurity Insight, CC BY-SA. The two tables here are shared under the same licence.

[^un]: UN Human Rights Office, "Situation of human rights in the Sudan", A/HRC/58/29, paragraph 7,
    https://documents.un.org/doc/undoc/gen/g25/001/95/pdf/g2500195.pdf, read 26 December 2026.
