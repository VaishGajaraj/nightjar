# Restart brief: Mongolia

The US used to pay for aid programs in Mongolia. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $15M on average in 2023-24, $16M in 2025 (+2%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Economic development | $5.7M | $0.0M | stopped |
| Peace and security | $3.5M | $6.0M | kept going |
| Education and social services | $2.0M | $2.3M | kept going |
| Democracy and governance | $2.0M | $4.0M | kept going |
| Program support | $1.2M | $2.2M | kept going |
| Everything else (under $1M a year in 2023-24) | $1.1M | $1.3M | not rated |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.

MCC (the Millennium Challenge Corporation) signs large deals that run for years, so it is counted by money actually spent: $93M in 2024, $67M in 2025 (kept going).

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| Peace Corps | Education and social services | the US government itself | 6 | 6 |
| Millennium Challenge Corporation | Health | the US government itself | 4 | 4 |
| Treasury | Economic Development | companies | 3 | 1 |
| Transportation Department | Economic Development | the US government itself | 2 | 4 |
| State Department | Health | charities (NGOs) | 1 | 0 |
| State Department | Peace and Security | charities (NGOs) | 1 | 2 |
| Treasury | Democracy and rights | the US government itself | 1 | 2 |
| Treasury | Economic Development | the US government itself | 1 | 0 |
| USAID | Economic Development | companies | 1 | 1 |

The Peace Corps books every country as about six cost lines (training, medical care, safety and so on), so
its count shows that it is there, not how big it is.

Full table: `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- State Department: Health, through charities (NGOs) (1 program)

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- Millennium Challenge Corporation: Health (4 programs)
  - Not a starting point: the record `mng:mcc-compact` says this program was finished as planned (since 2026-03-31). Told to wind down in April 2025, but finished on its planned end date. The 2026 spending rows cover months both before and after it finished.
- Peace Corps: one country program, booked under education and social services

## Timeline

- 2025-04-19: MCC water compact, Mongolia (water for Ulaanbaatar): paused (MCC). Staff told MCC's programs would end; the compact was given three months to wind down. [i-001]
- 2026-03-31: MCC water compact, Mongolia (water for Ulaanbaatar): finished as planned (MCC). Finished on its planned end date; the wastewater recycling plant opened on 16 March 2026. [i-002, i-003]

## Lessons from past cases

Strong means at least two sources and one claim checked twice. Weaker means less than that.

- **appropriations-not-the-limit** (strong, 4 sources): After 2025 Congress kept foreign-aid money near prior levels under new accounts, but obligations and disbursements collapsed; delivery capacity, not legal authority, is the binding limit.
- **certification-after-election** (strong, 4 sources): After the coups in Thailand (2006, 2014) and Fiji (2006), military aid came back when the State Department certified an elected government, five weeks to four months after the vote. In Thailand in 2008 the first restored amounts were below the pre-cut level. Know the certification route before a restart is needed.
- **dod-cannot-substitute** (strong, 10 sources; disputed by c-049): DoD's own aid authorities are narrow, small and shrinking, and need a civilian partner to assess needs and distribute; military lift helps only beside a civilian team.
- **narrow-first-channel** (strong, 5 sources): The long absences studied (Burma, Vietnam, Ecuador) each ended with one narrow, politically safe program first (health, prosthetics or migrant relief), tied to a diplomatic step, before a full mission came back.
- **political-foundation-first** (strong, 2 sources): Put a political strategy and local governance in place before high-cost sector programs; aid conditioned on results, shared with other donors.
- **restorations-reverse** (strong, 4 sources): Restored aid is often cut again (Cambodia 2018, Burma 2021, Pakistan 2018). A rebuild plan needs a fallback channel that survives the next break.
- **rivals-pledge-fast-deliver-less** (strong, 13 sources; disputed by a-aus-119m, d-002, d-007): We found no sign that China filled the 2025 US gap in the Asia-Pacific. It pledged fast and visibly after disasters and gave a few small grants (Cambodian demining, Rohingya cooking gas). How much of its 2025 pledges it has paid is not known. Lowy, CGD and the experts Devex asked all say it has not replaced the US work.
- **start-small** (strong, 5 sources; disputed by b-045): Large, fast reconstruction spending in a live conflict fed waste and corruption; money cannot stand in for time. Start small and grow with absorptive capacity.
- **us-edge-is-grants** (strong, 5 sources; disputed by d-017): Where China is the larger financier, its money is mostly non-concessional loans and much of it was never spent; the US was the region's largest grant donor. A rebuild competes best on grants in health, governance and civil society, not on infrastructure lending.
- **waivers-saved-ally-work** (strong, 4 sources): Ally-relevant war-legacy work (demining, dioxin, Rohingya food) survived through waivers and quick restarts; these are the cheapest footholds for a wider return.
- **where-aid-sits-is-contested** (strong, 6 sources): Whether rebuilt aid should sit inside State or in its own agency is contested. Analysts who weigh the merger route warn it lasts only with a statute and protected specialist staff; the 1999 USIA merger is the cautionary case.

## Similar past cases

- Here: Mongolia: MCC's $350M water compact was told to wind down in April 2025, then finished on schedule in March 2026. First step back: The same compact, allowed to run to its planned end date.
- Elsewhere: Bolivia: USAID expelled in 2013; diplomatic ties back in 2026. First step back: Ambassadors and drug-enforcement coordination (February 2026).
- Elsewhere: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- Elsewhere: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.
- Elsewhere: Cambodia: demining frozen, waived and refunded in 2025; China pledged in the gap. First step back: Waiver for scheduled demining money, then a small new grant.
- Elsewhere: Ecuador: USAID ended in 2014, presence back in November 2020. First step back: Venezuelan migrant response ($30M) before the 2019 MOU.

## Not settled

1 claims about this place or its region rest on one source or are disputed. The first few:
- The Diplomat reported in May 2025 that MCC staff were told on 19 April 2025 that the agency's programs would be ended, and that Mongolia's $350M water compact was given three months to wind down, which would end it in July 2025 instead of March 2026. Mongolian officials said they would have to seek other partners. [i-001, one source, not yet confirmed]

## Sources

- a-aus-119m: Australia redirects foreign aid to Pacific and Southeast Asia after US cuts (SBS News). https://www.sbs.com.au/news/article/budget-redirects-foreign-aid-to-pacific-islands-and-southeast-asia-after-trump-aid-cuts/nneoqzs8t
- b-045: The State Department Does Foreign Aid Better (German Marshall Fund). https://www.gmfus.org/download/article/24191
- c-049: Trump's Disaster Aid Rebound (Council on Foreign Relations). https://www.cfr.org/expert-brief/trumps-disaster-aid-rebound
- d-002: 2026 Pacific Aid Map: Australia expands Pacific aid lead as China shifts strategy (Lowy Institute). https://www.lowyinstitute.org/newsroom/2026-pacific-aid-map-australia-expands-pacific-aid-lead-as-china-shifts-strategy
- d-007: China now favours frequent small grants as big project lending subsides (2026 Pacific Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-pacific-aid-map-report/china-now-favours-frequent-small-grants-as-big-project-lending-subsides
- d-017: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- i-001: How Dismantling the US Millennium Challenge Corporation Will Undermine Mongolia (The Diplomat). https://sv7.thediplomat.com/2025/05/how-dismantling-the-us-millennium-challenge-corporation-will-undermine-mongolia
- i-002: Reliable Water, Stronger Economy: US-Mongolia Compact Delivers Landmark Infrastructure to Support Growth (Millennium Challenge Corporation). https://www.mcc.gov/news-and-events/release/release-033126-mongolia-water-compact-completion/
- i-003: Mongolia Water Compact (Millennium Challenge Corporation). https://www.mcc.gov/where-we-work/program/mongolia-water-compact

