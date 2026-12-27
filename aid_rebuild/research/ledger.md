# What ForeignAssistance.gov's own data says about the 2025 cuts in the Asia-Pacific

19 December 2026, revised in round 3 and again on 23 December 2026 (see the corrections).
Numbers come from `../fa_ledger/summary.md`, built from two ForeignAssistance.gov downloads (provenance in `../fa_ledger/provenance.json`
and `../fa_ledger/complete_provenance.json`): the USG sector summary and the 3.7 GB
activity file, which carries the managing agency and the implementing-partner type. The
two downloads agree to the dollar for every tracked country, category and year (a test
checks this). Amounts are constant dollars; the baseline is the mean of FY2023 and
FY2024; FY2026 is a partial year.

## Corrections of 23 December 2026

A fresh review recomputed everything from the source file with new code. The committed tables
matched it exactly, but five statements built on them were wrong:

1. **The totals left out small programs.** They were added up from the measured channels, which
   skip any country and category that got under $1M a year. Counting everything, the fall is
   39%, not 40% ($3,299M to $2,011M, not $3,279M to $1,983M); it is still 54% without the Compact
   states. The effect on small countries was large: Fiji fell 31%, not 55%, and Vanuatu 74%, not
   97%. FY2026 to date is $71M, not $49M. Totals now come from `../fa_ledger/obligations.csv`.
2. **The baseline holds a one-time item nobody mentioned.** On 30 September 2024 the US booked
   $554M of military financing for the Philippines in one record, from a special law (claim
   f-018). The same account got $42M in FY2023 and $40M in FY2025. Without that record the
   total fall is 33% (48% without the Compact states) and the Philippines' fall is 44%, not 74%.
   Vietnam also had a $103M record in 2024; without it, new promises to Vietnam rose 9%. Single records of $100M or more are now listed in
   `../fa_ledger/large_items.csv`.
3. **Education was not the second-deepest fall.** Environment fell further (-88%), from a small
   budget ($14M a year).
4. **UN agencies did not lose least of all partners.** US religious groups got 17% more. UN
   agencies lost least among the partner types that got $100M a year or more.
5. **Activity counts by agency counted some activities twice.** USAID's true figures for the six
   largest cuts are 928, 828 and 84, not 1,015, 907 and 85.

## Correction of 26 December 2026

**"To about August" was wrong.** The file was last changed on 2 September 2026, and we took that to
mean its FY2026 figures ran to about August. They don't. The newest dated entry for any country is
June 2026, for USAID and the State Department. For other agencies it is older: December 2025 for the
Peace Corps and the Interior Department, January 2026 for MCC. So the $71M covers nine months at most.

**A separate check on the size of the fall.** USAspending.gov is filled in by agencies from their own
budget accounts, not from ForeignAssistance.gov. For USAID alone, worldwide and before inflation, it shows
$38.2B promised in FY2023, $25.3B in FY2024 and $15.8B in FY2025: a fall of 50% from the two-year
average. ForeignAssistance.gov shows $36.5B, $25.9B and $13.7B for the same agency's money: a fall of
56%. So the direction and rough size hold, but ForeignAssistance.gov may still be missing some of
FY2025. USAspending.gov could only be read for the whole agency here, not by country.

## Correction to round 2

Round 2 counted all new obligations, including the Millennium Challenge Corporation's.
MCC obligates a whole five-year compact in the year it is signed or enters into force:
$644M for Indonesia in FY2024 and $484M for Nepal in FY2023. Against a FY2023-FY2024
baseline that made two continuing compacts look like cuts. MCC is now measured apart, on
disbursements, and both compacts are spending more, not less (Nepal $21M in FY2024 to $75M
in FY2025; Indonesia $14M to $19M). This changes three round-2 statements:

- Indonesia's fall is 44%, not 79%; Nepal's is 76%, not 88%.
- The tracked total fell about 40% (54% without the Compact states), not 49% (62%).
- Nepal's $49M of FY2026 obligations was the MCC compact, not a restart of other aid.
  Without MCC, about $71M was newly obligated to all the countries in FY2026 to
  June. The largest items are economic development in the Philippines ($21M) and Indonesia
  ($10M), and peace and security in Tuvalu ($10M).

## Findings

1. **New US obligations (all agencies but MCC) to 26 Asia-Pacific countries fell 39% in
   FY2025**, from an average of $3.30B a year to $2.01B. Without the three Compact states
   (Micronesia, the Marshall Islands, Palau) the fall is 54% ($2.64B to $1.23B). Southeast
   Asia alone fell 52%. The comparison year matters: the fall is 26% from FY2023 and 48%
   from FY2024. Part of FY2024's height is the $554M Philippines record (correction 2 above).
   In dollars not adjusted for inflation the fall is 37%.
2. **Money paid out fell less: 25%** ($3.25B a year to $2.42B). Old promises were still being
   paid in FY2025. The US also took back at least $161M of old promises that year, about twice
   the usual amount, and that is already subtracted from the $2.01B.
3. **Among countries that got $50M a year or more:** deepest falls in Sri Lanka -81%,
   Nepal -76%, the Philippines -74% (-44% without the one record), Myanmar -69% and Papua New
   Guinea -66%; smallest in Vietnam -12%, Laos -34%, Bangladesh -42%, Cambodia -43% and
   Indonesia -44%. The Compact states got more than their average before, though less than in
   FY2024, when their new treaty payments began. Kiribati and Tuvalu got nothing new, and
   Maldives fell 91%.
4. **By sector:** among the named kinds, health fell least (-13%). Environment (-88%, a small
   budget), governance (-81%), education (-77%), peace and security (-70%, much of it the
   Philippines record) and humanitarian (-60%) fell furthest. "Multi-sector" rose 23%; it is
   almost all payments to the Compact states.
5. **By implementing partner (no MCC or Interior):** among types that got $100M a year or more,
   UN agencies lost least (-18%), then foreign companies (-20%). US NGOs fell 70%, US government
   implementers 69%, non-US NGOs 56%, international NGOs 44% and US universities 84%. Two smaller
   types went opposite ways: US religious groups rose 17%, non-US universities fell 98%. Grants to host governments ($29M
   a year before) went slightly negative. So a larger share of what was left went to the UN,
   consistent with the $2B OCHA pledge (claim a-ocha-2b).
6. **MCC kept spending in every country where it had a program** (Indonesia, Nepal, Mongolia,
   Timor-Leste, Kiribati, Solomon Islands). Of all US channels in the region, MCC compacts
   are the ones the 2025 freeze paused but did not end (see case `case:nepal-mcc-2025`). In all
   it paid out $141M in FY2024 and $175M in FY2025.

**Why MCC is measured by money paid out.** MCC promises a whole five-year compact on one day, so
its obligations jump from hundreds of millions to almost nothing without anything being cut. That
is a fair reason to measure it differently, but it does change the headline: with MCC's
obligations counted in, the total would have fallen 48% ($3.90B to $2.01B), not 39%.

## Which programs were still running (round 4)

`../fa_ledger/activities.csv` counts the distinct activities that received any money each
year (names and ids are not kept). Two readings:

- **FY2025 hides the cut.** Activities with a disbursement barely moved in FY2025 (the
  Philippines 291 to 293, Bangladesh 290 to 280), while activities with a new obligation
  fell by about half (the Philippines 222 to 155, Bangladesh 233 to 106). Terminated
  awards keep receiving close-out payments, so disbursement counts lag the decision.
- **FY2026 so far shows it.** In the six largest cuts (the Philippines, Bangladesh, Nepal,
  Myanmar, Sri Lanka, Indonesia), 928 USAID-managed activities got money in FY2024, 828 in
  FY2025 and 84 in FY2026 to June. The last figure is a floor, because the year was not
  over and reporting lags. But State's count over the same part-year is 183 (255 and 313 before)
  and MCC's 38 (40 and 46), so late reporting alone does not explain USAID's.
- **The Peace Corps' count says nothing about its size.** It books every country as about six
  cost lines (training, medical care, safety and so on), so it shows 25, 25 and 24 whatever
  happens. Its money is the better sign: $26.5M paid out in FY2024 and $28.1M in FY2025.

For a rebuild this means the State-managed, MCC and Peace Corps activities still running
in each country are the live channels to build on; `summary.md` lists the counts by
country. One caution: from July 2025 State took over about 1,500 USAID programs (claims
a-oig-1504, b-022), and some activities are reported under State after that. Part of
State's steadiness is relabelling, not new programming.

## Live channels per country

`../fa_ledger/live_channels.csv` lists, for each tracked country, every agency, US
category and partner type with at least one activity that received money in FY2026, and
`python -m hontology query rebuild PHL` shows them under `still_funded_fy2026`. Operating
costs ("Program Support") are kept in the file but marked non-programmatic and left out of
the dossier, because they keep offices running rather than deliver aid; they are a large
share of what is still being paid.

What the programmatic list shows (FY2026 to June). These add up the rows, so an activity
that spans several categories is counted in each:
- **The Philippines (47), Nepal (44), Vietnam (40), Indonesia (34) and Bangladesh (33)**
  have the most live programs. In Bangladesh most are State-managed health and
  humanitarian grants (18 of 33); in the Philippines State is the largest share (19 of
  47). In Nepal the MCC compact (10) and State (9) lead; in Indonesia the MCC compact (12) and
  State (10). The Peace Corps is also in the Philippines, Nepal, Vietnam and Indonesia.
- **The Peace Corps is the main live channel in the small Pacific states** (Samoa, Tonga,
  Vanuatu), and is in Mongolia and Sri Lanka alongside Treasury technical assistance.
- **Most of Myanmar's live programs are State's** (19 of 23), and 14 of those 19 are health or
  relief work through NGOs, the UN or religious groups, the kind of channel the case history says
  carries a return.

## The crosswalk

`../fa_ledger/crosswalk.csv` links each US category and sector to the OECD DAC sector and
purpose codes that the same activities carry, weighted by FY2022-FY2025 obligations, for
all countries. It is the dated crosswalk the roadmap asked for. Two things it shows:

- Most categories map cleanly (governance 99% to DAC "government and civil society",
  humanitarian 95% to "emergency response", peace and security 98% to "conflict, peace and
  security").
- "Economic development" does not: 65% of it maps to DAC "government and civil society",
  not to agriculture or infrastructure. Comparisons of US economic aid with other donors'
  should use the DAC codes, not the US category name.

## Where the measures disagree

CGD estimated award cancellations cut 95% of the Philippines program, 98% of Indonesia's
and 100% of Nepal's (claims a-cgd-*). The ledger shows FY2025 new obligations down 74%
(44% without the one military record), 44% and 76%. CGD counts cancelled USAID awards; the ledger counts all new obligations by
every US agency but MCC, including State's security aid and the bilateral health
agreements. Use the ledger for "how much new US money went in", and CGD for "how much of
USAID's program was cancelled".

Lowy estimated US assistance to Southeast Asia fell 76% in 2025 (claim d-013); the ledger
shows 52% in new obligations. Lowy measures disbursed development finance by calendar
year, so the two are not expected to match.

## How the channels use this

Each tracked country and US category with a baseline of at least $1M is a measured
channel (`<iso3>:fa:<category>`), and each MCC country program is one (`<iso3>:mcc`),
with numbers and a status by the fixed rule in `../fa_ledger/measure.py`.
`python -m hontology query rebuild PHL` shows them next to the hand-built channels, the
cases and the claims.
