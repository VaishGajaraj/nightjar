# Restart brief: Bangladesh

The US used to pay for aid programs in Bangladesh. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $552M on average in 2023-24, $319M in 2025 (-42%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Humanitarian | $261M | $142M | cut back |
| Economic development | $88M | $33M | cut back |
| Health | $70M | $104M | kept going |
| Program support | $34M | $15M | cut back |
| Education and social services | $34M | $0.0M | stopped |
| Democracy and governance | $33M | $22M | cut back |
| Peace and security | $31M | $1.9M | stopped |
| Everything else (under $1M a year in 2023-24) | $0.1M | $0.0M | not rated |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| State Department | Emergency relief | charities (NGOs) | 5 | 9 |
| Treasury | Economic Development | companies | 5 | 0 |
| State Department | Health | charities (NGOs) | 4 | 0 |
| State Department | Emergency relief | the UN and similar international bodies | 4 | 11 |
| State Department | Health | companies | 2 | 0 |
| State Department | Health | the UN and similar international bodies | 2 | 0 |
| USAID | Health | charities (NGOs) | 2 | 19 |
| USAID | Emergency relief | charities (NGOs) | 2 | 15 |
| State Department | Democracy and rights | charities (NGOs) | 1 | 0 |
| State Department | Health | religious groups | 1 | 0 |

5 more rows are in `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- State Department: Emergency relief, through charities (NGOs) (5 programs)
- State Department: Health, through charities (NGOs) (4 programs)
- State Department: Emergency relief, through the UN and similar international bodies (4 programs)
- State Department: Health, through the UN and similar international bodies (2 programs)
- USAID: Health, through charities (NGOs) (2 programs)
- USAID: Emergency relief, through charities (NGOs) (2 programs)
- State Department: Health, through religious groups (1 program)

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- None found here.

## Timeline

- 2025-03: USAID country program, Bangladesh: cut back (United States). CGD estimate, about 56% of the program. [a-cgd-bgd]
- 2025-03-27: Food for Rohingya refugees through WFP: restarted (United States). [a-bgd-73m]
- 2025-06: Food for Rohingya refugees through WFP: another donor paid (China). Chinese government contribution enabling WFP to buy 2,100 metric tons of food, about three months of rations for 45,000 refugees. [d-038]
- 2025-12: Food for Rohingya refugees through WFP: another donor promised money (China). Contribution to UNHCR for cooking gas; not food. [d-040]

## Other countries' aid

Here:
- China, signed up to: UNHCR welcomed a US$2.5M Chinese contribution (Dec 2025) for LPG cooking gas for about 458,000 Rohingya refugees through October 2026. [d-040, strong]
- China, paid out: WFP received a Chinese government contribution in June 2025 enabling it to procure 2,100 metric tons of food, a three-month ration for about 45,000 Rohingya refugees (no dollar value stated). [d-038, strong]

## Lessons from past cases

Strong means at least two sources and one claim checked twice. Weaker means less than that.

- **appropriations-not-the-limit** (strong, 4 sources): After 2025 Congress kept foreign-aid money near prior levels under new accounts, but obligations and disbursements collapsed; delivery capacity, not legal authority, is the binding limit.
- **gains-need-presence** (strong, 3 sources): Stabilization gains rarely outlasted the physical presence of US personnel; build with local authorities that will stay.
- **local-partners-lost-first** (strong, 4 sources): Local partners are hard to rebuild: they were a small, disputed share of funding before 2025, and in a small 2025 survey over half of local peacebuilding groups had run out of money or expected to.
- **monitoring-from-day-one** (strong, 6 sources): Plan third-party monitoring and vetting from the start in restricted places; when it stopped in 2025, food and medicines spoiled and assets were stranded.
- **ngo-channels-are-the-bridge** (strong, 6 sources): In Cambodia, Thailand, Pakistan and Myanmar, humanitarian, health or NGO programs kept running while aid to the government stopped. In 2025 many local groups ran out of money, so that bridge is weaker now.
- **restorations-reverse** (strong, 4 sources): Restored aid is often cut again (Cambodia 2018, Burma 2021, Pakistan 2018). A rebuild plan needs a fallback channel that survives the next break.
- **start-small** (strong, 5 sources; disputed by b-045): Large, fast reconstruction spending in a live conflict fed waste and corruption; money cannot stand in for time. Start small and grow with absorptive capacity.
- **surge-corps-never-funded** (strong, 7 sources): Staff, not money, binds a rebuild. The standing civilian surge forces set up after 2004 were never fully staffed or funded, and rotations erased memory.
- **us-edge-is-grants** (strong, 5 sources; disputed by d-017): Where China is the larger financier, its money is mostly non-concessional loans and much of it was never spent; the US was the region's largest grant donor. A rebuild competes best on grants in health, governance and civil society, not on infrastructure lending.
- **waivers-saved-ally-work** (strong, 4 sources): Ally-relevant war-legacy work (demining, dioxin, Rohingya food) survived through waivers and quick restarts; these are the cheapest footholds for a wider return.
- **where-aid-sits-is-contested** (strong, 6 sources): Whether rebuilt aid should sit inside State or in its own agency is contested. Analysts who weigh the merger route warn it lasts only with a statute and protected specialist staff; the 1999 USIA merger is the cautionary case.

## Similar past cases

- In the region: Nepal: MCC compact halted in the 2025 freeze, resumed and extended. First step back: Select procurements allowed during the review.
- Elsewhere: Bolivia: USAID expelled in 2013; diplomatic ties back in 2026. First step back: Ambassadors and drug-enforcement coordination (February 2026).
- Elsewhere: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- Elsewhere: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.
- Elsewhere: Cambodia: demining frozen, waived and refunded in 2025; China pledged in the gap. First step back: Waiver for scheduled demining money, then a small new grant.

## Not settled

2 claims about this place or its region rest on one source or are disputed. The first few:
- After two UN agencies warned a funding deficit would curb Rohingya rations, the State Department announced $73M through WFP on 27 Mar 2025 for food and nutrition aid for more than one million Rohingya refugees. [a-bgd-73m, one source, not yet confirmed]
- CGD estimated USAID award cancellations cut about 56% of the Bangladesh country program, about $229M of FY24-25 obligations. [a-cgd-bgd, one source, not yet confirmed]

## Sources

- a-bgd-73m: US to give $73 million to aid Rohingya refugees: State Dept (The Daily Star (Reuters)). https://www.thedailystar.net/rohingya-influx/news/us-give-73-million-aid-rohingya-refugees-state-dept-3859101
- a-cgd-bgd: USAID Cuts: New Estimates at the Country Level (Center for Global Development (Sandefur, Kenny)). https://www.cgdev.org/blog/usaid-cuts-new-estimates-country-level
- b-045: The State Department Does Foreign Aid Better (German Marshall Fund). https://www.gmfus.org/download/article/24191
- d-017: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- d-038: China contributes to WFP's lifesaving food assistance for Rohingya refugees in Bangladesh (WFP). https://www.wfp.org/news/china-contributes-wfps-lifesaving-food-assistance-rohingya-refugees-bangladesh
- d-040: UNHCR welcomes China's USD 2.5 million support for Rohingya refugees in Bangladesh (UNHCR Operational Data Portal). https://data.unhcr.org/en/documents/details/120114

