# Restart brief: Maldives

The US used to pay for aid programs in Maldives. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $13M on average in 2023-24, $1.2M in 2025 (-91%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Peace and security | $8.1M | $0.5M | stopped |
| Program support | $3.1M | -$0.0M | stopped |
| Economic development | $1.4M | $0.3M | cut back |
| Everything else (under $1M a year in 2023-24) | $0.7M | $0.4M | not rated |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.
A negative amount means the US took back more old money than it agreed to spend new.

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| Treasury | Economic Development | companies | 3 | 4 |
| State Department | Health | companies | 1 | 0 |
| Treasury | Economic Development | the US government itself | 1 | 2 |

Full table: `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- None found here.

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- None found here.

## Timeline

- 2024 (month not known): USAID programs through aid groups, Maldives (democracy, disaster preparedness): new law (Congress). Congress directed $9.5M of bilateral aid to the Maldives for FY2024 (P.L. 118-47); the US had opened an embassy in Malé in 2023. [j-001]
- 2025-01-27: USAID programs through aid groups, Maldives (democracy, disaster preparedness): paused (USAID). The Red Crescent's US-funded disaster-preparedness work halted. [j-003]
- 2025-05: USAID programs through aid groups, Maldives (democracy, disaster preparedness): stopped (USAID). All 12 local staff of IRI's US$19M democracy program made redundant by the end of May. [j-003]

## Lessons from past cases

Strong means at least two sources and one claim checked twice. Weaker means less than that.

- **appropriations-not-the-limit** (strong, 4 sources): After 2025 Congress kept foreign-aid money near prior levels under new accounts, but obligations and disbursements collapsed; delivery capacity, not legal authority, is the binding limit.
- **gains-need-presence** (strong, 3 sources): Stabilization gains rarely outlasted the physical presence of US personnel; build with local authorities that will stay.
- **local-partners-lost-first** (strong, 4 sources): Local partners are hard to rebuild: they were a small, disputed share of funding before 2025, and in a small 2025 survey over half of local peacebuilding groups had run out of money or expected to.
- **ngo-channels-are-the-bridge** (strong, 6 sources): In Cambodia, Thailand, Pakistan and Myanmar, humanitarian, health or NGO programs kept running while aid to the government stopped. In 2025 many local groups ran out of money, so that bridge is weaker now.
- **restorations-reverse** (strong, 4 sources): Restored aid is often cut again (Cambodia 2018, Burma 2021, Pakistan 2018). A rebuild plan needs a fallback channel that survives the next break.
- **surge-corps-never-funded** (strong, 7 sources): Staff, not money, binds a rebuild. The standing civilian surge forces set up after 2004 were never fully staffed or funded, and rotations erased memory.
- **us-edge-is-grants** (strong, 5 sources; disputed by d-017): Where China is the larger financier, its money is mostly non-concessional loans and much of it was never spent; the US was the region's largest grant donor. A rebuild competes best on grants in health, governance and civil society, not on infrastructure lending.
- **waivers-saved-ally-work** (strong, 4 sources): Ally-relevant war-legacy work (demining, dioxin, Rohingya food) survived through waivers and quick restarts; these are the cheapest footholds for a wider return.
- **where-aid-sits-is-contested** (strong, 6 sources): Whether rebuilt aid should sit inside State or in its own agency is contested. Analysts who weigh the merger route warn it lasts only with a statute and protected specialist staff; the 1999 USIA merger is the cautionary case.

## Similar past cases

- Here: Maldives: US aid programs stopped in 2025, two years after the US opened an embassy there. First step back: None yet; the Red Crescent kept some disaster work going with the national disaster agency.
- In the region: Nepal: MCC compact halted in the 2025 freeze, resumed and extended. First step back: Select procurements allowed during the review.
- Elsewhere: Bolivia: USAID expelled in 2013; diplomatic ties back in 2026. First step back: Ambassadors and drug-enforcement coordination (February 2026).
- Elsewhere: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- Elsewhere: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.
- Elsewhere: Cambodia: demining frozen, waived and refunded in 2025; China pledged in the gap. First step back: Waiver for scheduled demining money, then a small new grant.

## Not settled

Nothing recorded here is unconfirmed or disputed.

## Sources

- d-017: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- j-001: Maldives: Background and Issues Facing Congress (IF12677) (Congressional Research Service). https://www.congress.gov/crs_external_products/IF/PDF/IF12677/IF12677.3.pdf
- j-003: A year after Trump's aid freeze, Maldivian civil society counts the cost (Maldives Independent (Shafaa Hameed)). https://maldivesindependent.com/society/a-year-after-trumps-aid-freeze-maldivian-civil-society-counts-the-cost-b0ac

