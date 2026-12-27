# Restart brief: Sri Lanka

The US used to pay for aid programs in Sri Lanka. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $124M on average in 2023-24, $24M in 2025 (-81%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Economic development | $41M | $4.3M | cut back |
| Democracy and governance | $22M | $1.8M | stopped |
| Peace and security | $20M | $13M | cut back |
| Health | $17M | -$0.0M | stopped |
| Program support | $16M | $3.8M | cut back |
| Humanitarian | $8.4M | -$0.0M | stopped |
| Everything else (under $1M a year in 2023-24) | $0.3M | $1.5M | not rated |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.
A negative amount means the US took back more old money than it agreed to spend new.

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| Peace Corps | Education and social services | the US government itself | 6 | 0 |
| Treasury | Economic Development | companies | 4 | 3 |
| State Department | Peace and Security | charities (NGOs) | 3 | 8 |
| State Department | Health | companies | 1 | 0 |
| State Department | Emergency relief | the UN and similar international bodies | 1 | 0 |
| State Department | Peace and Security | the UN and similar international bodies | 1 | 3 |
| Treasury | Economic Development | the US government itself | 1 | 2 |
| USAID | Economic Development | companies | 1 | 8 |

The Peace Corps books every country as about six cost lines (training, medical care, safety and so on), so
its count shows that it is there, not how big it is.

Full table: `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- State Department: Emergency relief, through the UN and similar international bodies (1 program)

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- Peace Corps: one country program, booked under education and social services

## Timeline

- 2025-03: USAID country program, Sri Lanka: stopped (United States). [a-cgd-lka]
- 2025-12: US response to Cyclone Ditwah, Sri Lanka: another donor paid (China). US$1M cash plus relief goods worth RMB 10M, reported 4 December 2025. [d-036]
- 2025-12: US response to Cyclone Ditwah, Sri Lanka: restarted (United States). US$4M announced by 13 January 2026 through WFP and an NGO. [d-037]

## Other countries' aid

Here:
- China, paid out: After Cyclone Ditwah the Government of China handed Sri Lanka US$1M in cash plus relief supplies worth RMB 10M (reported 4 Dec 2025); the Red Cross Society of China gave US$100,000. [d-036, weaker]

## Lessons from past cases

Strong means at least two sources and one claim checked twice. Weaker means less than that.

- **appropriations-not-the-limit** (strong, 4 sources): After 2025 Congress kept foreign-aid money near prior levels under new accounts, but obligations and disbursements collapsed; delivery capacity, not legal authority, is the binding limit.
- **dod-cannot-substitute** (strong, 10 sources; disputed by c-049): DoD's own aid authorities are narrow, small and shrinking, and need a civilian partner to assess needs and distribute; military lift helps only beside a civilian team.
- **exercises-build-trust** (strong, 3 sources): Fast disaster response in allied Asia-Pacific countries came from trust built in earlier joint exercises, with a civilian disaster team leading.
- **gains-need-presence** (strong, 3 sources): Stabilization gains rarely outlasted the physical presence of US personnel; build with local authorities that will stay.
- **local-partners-lost-first** (strong, 4 sources): Local partners are hard to rebuild: they were a small, disputed share of funding before 2025, and in a small 2025 survey over half of local peacebuilding groups had run out of money or expected to.
- **narrow-first-channel** (strong, 5 sources): The long absences studied (Burma, Vietnam, Ecuador) each ended with one narrow, politically safe program first (health, prosthetics or migrant relief), tied to a diplomatic step, before a full mission came back.
- **ngo-channels-are-the-bridge** (strong, 6 sources): In Cambodia, Thailand, Pakistan and Myanmar, humanitarian, health or NGO programs kept running while aid to the government stopped. In 2025 many local groups ran out of money, so that bridge is weaker now.
- **restorations-reverse** (strong, 4 sources): Restored aid is often cut again (Cambodia 2018, Burma 2021, Pakistan 2018). A rebuild plan needs a fallback channel that survives the next break.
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

3 claims about this place or its region rest on one source or are disputed. The first few:
- CGD estimated USAID award cancellations cut about 100% of the Sri Lanka country program, about $53M of FY24-25 obligations. [a-cgd-lka, one source, not yet confirmed]
- After Cyclone Ditwah the Government of China handed Sri Lanka US$1M in cash plus relief supplies worth RMB 10M (reported 4 Dec 2025); the Red Cross Society of China gave US$100,000. [d-036, one source, not yet confirmed]
- News 1st reported on 13 Jan 2026 that the US added $2 million for Cyclone Ditwah, on top of $2 million announced in December 2025, bringing US aid for the response to $4 million. Partners such as WFP and World Vision carry out the work, and the US ambassador also pointed to early US airlift and logistics help. [d-037, one source, not yet confirmed]

## Sources

- a-cgd-lka: USAID Cuts: New Estimates at the Country Level (Center for Global Development (Sandefur, Kenny)). https://www.cgdev.org/blog/usaid-cuts-new-estimates-country-level
- c-049: Trump's Disaster Aid Rebound (Council on Foreign Relations). https://www.cfr.org/expert-brief/trumps-disaster-aid-rebound
- d-017: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- d-036: Sri Lanka receives USD 1 million donation and emergency relief aid from China (Ada Derana). https://www.adaderana.lk/news/115576/sri-lanka-receives-usd-1-million-donation-and-emergency-relief-aid-from-china
- d-037: US Doubles Aid for Cyclone Ditwah Recovery (News 1st (Sri Lanka)). https://newsfirst.lk/2026/01/13/us-doubles-aid-for-cyclone-ditwah-recovery-total-hits-4-million

