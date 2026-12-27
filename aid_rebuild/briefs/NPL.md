# Restart brief: Nepal

The US used to pay for aid programs in Nepal. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $231M on average in 2023-24, $55M in 2025 (-76%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Health | $77M | $36M | cut back |
| Economic development | $68M | $2.9M | stopped |
| Program support | $36M | $16M | cut back |
| Education and social services | $22M | -$5.6M | stopped |
| Democracy and governance | $12M | $3.8M | cut back |
| Peace and security | $9.9M | $1.9M | cut back |
| Humanitarian | $5.2M | $0.1M | stopped |
| Environment | $1.4M | $0.0M | stopped |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.
A negative amount means the US took back more old money than it agreed to spend new.

MCC (the Millennium Challenge Corporation) signs large deals that run for years, so it is counted by money actually spent: $21M in 2024, $75M in 2025 (kept going).

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| Millennium Challenge Corporation | Economic Development | the US government itself | 10 | 8 |
| Peace Corps | Democracy and rights | the US government itself | 6 | 6 |
| Peace Corps | Education and social services | the US government itself | 6 | 6 |
| Peace Corps | Environment | the US government itself | 6 | 0 |
| State Department | Health | charities (NGOs) | 3 | 0 |
| State Department | Peace and Security | charities (NGOs) | 3 | 4 |
| USAID | Economic Development | companies | 2 | 12 |
| Agriculture Department | Economic Development | universities | 1 | 2 |
| Transportation Department | Economic Development | the US government itself | 1 | 0 |
| State Department | Health | companies | 1 | 0 |

The Peace Corps books every country as about six cost lines (training, medical care, safety and so on), so
its count shows that it is there, not how big it is.

5 more rows are in `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- State Department: Health, through charities (NGOs) (3 programs)
- State Department: Health, through the UN and similar international bodies (1 program)
- State Department: Emergency relief, through charities (NGOs) (1 program)

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- Millennium Challenge Corporation: Economic Development (10 programs)
- Peace Corps: one country program, booked under democracy and rights; education and social services; environment

## Timeline

- 2017-09-14: Millennium Challenge Corporation compact, Nepal (power transmission and roads): agreement (MCC and Nepal). [e-034]
- 2022-02: Millennium Challenge Corporation compact, Nepal (power transmission and roads): agreement (Nepal). House endorsement with an interpretive declaration. [e-036]
- 2023-08-30: Millennium Challenge Corporation compact, Nepal (power transmission and roads): reopened (MCC). [e-035]
- 2025-02-18: Millennium Challenge Corporation compact, Nepal (power transmission and roads): paused (United States). [e-036]
- 2025-03: Millennium Challenge Corporation compact, Nepal (power transmission and roads): allowed to continue (United States). Select activities allowed to resume during the review (reported 23 March 2025). [e-037]
- 2025-07: Millennium Challenge Corporation compact, Nepal (power transmission and roads): restarted (United States). Continued implementation under an exception to the freeze (reported 2 July 2025). [e-038]
- 2025-07: Millennium Challenge Corporation compact, Nepal (power transmission and roads): restarted (United States). Resumption announced by Nepal after a US review. [d-042]
- 2025 (month not known): USAID country program, Nepal: cut back (United States). ForeignAssistance.gov: USAID's new obligations fell 98%, from an average $175.6M a year in FY2023-24 to $3.9M in FY2025. New promises, not ended awards. [fa-usaid-npl]
- 2026-12: Millennium Challenge Corporation compact, Nepal (power transmission and roads): agreement (MCC and Nepal). Extended to August 2029; US $550M. [e-039]

## Other countries' aid

Here:
- China, signed up to: Nepal and China signed a BRI cooperation framework in December 2024 with ten projects to expedite, but by mid-2025 there was little progress amid a dispute over loans versus grants; the article judges China is not filling the US aid gap unconditionally. [d-041, weaker]

## Lessons from past cases

Strong means at least two sources and one claim checked twice. Weaker means less than that.

- **appropriations-not-the-limit** (strong, 4 sources): After 2025 Congress kept foreign-aid money near prior levels under new accounts, but obligations and disbursements collapsed; delivery capacity, not legal authority, is the binding limit.
- **certification-after-election** (strong, 4 sources): After the coups in Thailand (2006, 2014) and Fiji (2006), military aid came back when the State Department certified an elected government, five weeks to four months after the vote. In Thailand in 2008 the first restored amounts were below the pre-cut level. Know the certification route before a restart is needed.
- **dod-cannot-substitute** (strong, 10 sources; disputed by c-049): DoD's own aid authorities are narrow, small and shrinking, and need a civilian partner to assess needs and distribute; military lift helps only beside a civilian team.
- **gains-need-presence** (strong, 3 sources): Stabilization gains rarely outlasted the physical presence of US personnel; build with local authorities that will stay.
- **local-partners-lost-first** (strong, 3 sources): Local partners are hard to rebuild: they were a small, disputed share of funding before 2025, and in a small 2025 survey over half of local peacebuilding groups had run out of money or expected to.
- **narrow-first-channel** (strong, 5 sources): The long absences studied (Burma, Vietnam, Ecuador) each ended with one narrow, politically safe program first (health, prosthetics or migrant relief), tied to a diplomatic step, before a full mission came back.
- **ngo-channels-are-the-bridge** (strong, 6 sources): In Cambodia, Thailand, Pakistan and Myanmar, humanitarian, health or NGO programs kept running while aid to the government stopped. In 2025 many local groups ran out of money, so that bridge is weaker now.
- **political-foundation-first** (strong, 2 sources): Put a political strategy and local governance in place before high-cost sector programs; aid conditioned on results, shared with other donors.
- **restorations-reverse** (strong, 4 sources): Restored aid is often cut again (Cambodia 2018, Burma 2021, Pakistan 2018). A rebuild plan needs a fallback channel that survives the next break.
- **rivals-pledge-fast-deliver-less** (strong, 13 sources; disputed by a-aus-119m, d-002, d-007): We found no sign that China filled the 2025 US gap in the Asia-Pacific. It pledged fast and visibly after disasters and gave a few small grants (Cambodian demining, Rohingya cooking gas). How much of its 2025 pledges it has paid is not known. Lowy, CGD and the experts Devex asked all say it has not replaced the US work.
- **start-small** (strong, 5 sources; disputed by b-045): Large, fast reconstruction spending in a live conflict fed waste and corruption; money cannot stand in for time. Start small and grow with absorptive capacity.
- **surge-corps-never-funded** (strong, 7 sources): Staff, not money, binds a rebuild. The standing civilian surge forces set up after 2004 were never fully staffed or funded, and rotations erased memory.
- **us-edge-is-grants** (strong, 5 sources; disputed by d-017): Where China is the larger financier, its money is mostly non-concessional loans and much of it was never spent; the US was the region's largest grant donor. A rebuild competes best on grants in health, governance and civil society, not on infrastructure lending.
- **waivers-saved-ally-work** (strong, 4 sources): Ally-relevant war-legacy work (demining, dioxin, Rohingya food) survived through waivers and quick restarts; these are the cheapest footholds for a wider return.
- **where-aid-sits-is-contested** (strong, 6 sources): Whether rebuilt aid should sit inside State or in its own agency is contested. Analysts who weigh the merger route warn it lasts only with a statute and protected specialist staff; the 1999 USIA merger is the cautionary case.

## Similar past cases

- Here: Nepal: MCC compact halted in the 2025 freeze, resumed and extended. First step back: Select procurements allowed during the review.
- Elsewhere: Bolivia: USAID expelled in 2013; diplomatic ties back in 2026. First step back: Ambassadors and drug-enforcement coordination (February 2026).
- Elsewhere: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- Elsewhere: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.
- Elsewhere: Cambodia: demining frozen, waived and refunded in 2025; China pledged in the gap. First step back: Waiver for scheduled demining money, then a small new grant.
- Elsewhere: Ecuador: USAID ended in 2014, presence back in November 2020. First step back: Venezuelan migrant response ($30M) before the 2019 MOU.

## Not settled

7 claims about this place or its region rest on one source or are disputed. The first few:
- Nepal and China signed a BRI cooperation framework in December 2024 with ten projects to expedite, but by mid-2025 there was little progress amid a dispute over loans versus grants; the article judges China is not filling the US aid gap unconditionally. [d-041, one source, not yet confirmed]
- Nepal said in July 2025 that the US$500M MCC Nepal Compact (power transmission line and road project) would resume after a US review; seven other USAID-funded projects stalled in February were not addressed. [d-042, one source, not yet confirmed]
- MCC signed a $500 million compact with Nepal on September 14, 2017 for electricity transmission and road maintenance; Nepal committed $130 million at signing. [e-034, disputed by e-036]
- Kathmandu Post: Nepal's House endorsed the compact in February 2022 with a 12-point interpretive declaration; MCC notified Nepal on February 18 (2025) that payments were halted under the 90-day freeze; on July 25-26, 2025 the US Embassy told Nepal a State Department review recommended continuing the compact. [e-036, disputed by e-034, e-039]
- Kathmandu Post reported on March 23, 2025 that the US had permitted select MCC Nepal activities (critical procurements and operational activities) to resume while the review continued. [e-037, one source, not yet confirmed]

## Sources

- a-aus-119m: Australia redirects foreign aid to Pacific and Southeast Asia after US cuts (SBS News). https://www.sbs.com.au/news/article/budget-redirects-foreign-aid-to-pacific-islands-and-southeast-asia-after-trump-aid-cuts/nneoqzs8t
- b-045: The State Department Does Foreign Aid Better (German Marshall Fund). https://www.gmfus.org/download/article/24191
- c-049: Trump's Disaster Aid Rebound (Council on Foreign Relations). https://www.cfr.org/expert-brief/trumps-disaster-aid-rebound
- d-002: 2026 Pacific Aid Map: Australia expands Pacific aid lead as China shifts strategy (Lowy Institute). https://www.lowyinstitute.org/newsroom/2026-pacific-aid-map-australia-expands-pacific-aid-lead-as-china-shifts-strategy
- d-007: China now favours frequent small grants as big project lending subsides (2026 Pacific Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-pacific-aid-map-report/china-now-favours-frequent-small-grants-as-big-project-lending-subsides
- d-017: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- d-041: Why Are BRI Projects in Nepal Stalled? (The Diplomat). https://sv7.thediplomat.com/2025/06/why-are-bri-projects-in-nepal-stalled
- d-042: US to resume grants to Nepal for two key infrastructure projects (Reuters via AOL). https://www.aol.com/us-resume-grants-nepal-two-113940540.html
- e-034: Press release: MCC and Nepal sign compact (Millennium Challenge Corporation). https://www.mcc.gov/news-and-events/release/release-091417-nepal-signing-event
- e-035: Nepal Compact program page (Millennium Challenge Corporation). https://www.mcc.gov/where-we-work/program/nepal-compact/
- e-036: US pulls MCC Nepal compact back from the brink (The Kathmandu Post). https://kathmandupost.com/national/2025/07/26/us-pulls-mcc-nepal-compact-back-from-the-brink
- e-037: US allows select work under MCC Nepal compact to resume (The Kathmandu Post). https://kathmandupost.com/national/2025/03/23/us-allows-select-work-under-mcc-nepal-compact-to-resume
- e-038: MCC Nepal compact gets green light as US allows continued implementation (The Kathmandu Post). https://kathmandupost.com/national/2025/07/02/mcc-nepal-compact-gets-green-light-as-us-allows-continued-implementation
- e-039: Nepal, US formalise extension of MCC projects by a year (The Kathmandu Post). https://kathmandupost.com/national/2026/12/08/nepal-us-formalise-extension-of-mcc-projects-by-a-year

