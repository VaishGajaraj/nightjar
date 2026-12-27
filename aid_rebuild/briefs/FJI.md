# Restart brief: Fiji

The US used to pay for aid programs in Fiji. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $12M on average in 2023-24, $8.0M in 2025 (-31%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Program support | $4.3M | $1.6M | cut back |
| Peace and security | $2.0M | $0.3M | cut back |
| Education and social services | $1.9M | $1.9M | kept going |
| Everything else (under $1M a year in 2023-24) | $3.4M | $4.3M | not rated |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| Peace Corps | Education and social services | the US government itself | 6 | 6 |
| State Department | Health | charities (NGOs) | 1 | 0 |
| USAID | Emergency relief | charities (NGOs) | 1 | 1 |

The Peace Corps books every country as about six cost lines (training, medical care, safety and so on), so
its count shows that it is there, not how big it is.

Full table: `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- State Department: Health, through charities (NGOs) (1 program)
- USAID: Emergency relief, through charities (NGOs) (1 program)

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- Peace Corps: one country program, booked under education and social services

## Timeline

- 2006-12: US assistance to Fiji after the 2006 coup: paused (United States). More than $2M of direct aid frozen (VOA). [e-026, e-027]
- 2014-10-24: US assistance to Fiji after the 2006 coup: government certified aid could resume (United States). [e-028]
- 2015-05: US assistance to Fiji after the 2006 coup: restarted (United States). Ban on military equipment sales rescinded. [e-029]
- 2020-03: Peace Corps volunteers, Fiji: paused (Peace Corps). Program put on hold when COVID-19 began. [f-011]
- 2022-10: Peace Corps volunteers, Fiji: restarted (Peace Corps). First volunteers in over two years arrived. [f-011]
- 2025-08-21: MCC compact being developed, Fiji: agreement (MCC board). Fiji chosen to develop a compact. [f-015]
- 2026-02: MCC compact being developed, Fiji: agreement (United States and Fiji). Development funding agreement signed to pick the sectors a compact will fund. [f-016]

## Other countries' aid

Across the region:
- Australia, paid out: Australia disbursed US$1.5 billion to the Pacific in 2024, 37% of all regional ODF; total Pacific ODF was US$4.1B in 2024 and is estimated at US$3.8B in 2025. [d-004, strong]
- China, signed up to: Chinese grant commitments in the Pacific hit a record in 2024 (about twice the pre-pandemic average), while new Chinese loan commitments fell from ~US$360M/yr in the 2010s to ~US$90M/yr since 2020. [d-002, strong]
- China, paid out: The Lowy Institute says Chinese aid spending in the Pacific totalled $255 million in 2024, a modest rise on its post-pandemic yearly average of $225 million but well below its 2010s yearly average of $330 million. [d-001, strong]
- China, paid out: Lowy's 2026 Pacific Aid Map report does not say that China filled gaps left by 2025 US aid cuts. In a method note it assumes Chinese aid stays stable in the near term, and it says new Chinese lending to the Pacific remains subdued. [d-005, strong]
- China, paid out: The Lowy Institute says China's total aid spending in the Pacific rose to $256 million in 2022, that grants now make up nearly two-thirds of China's aid to the region, and that in 2020, for the first time on record, China signed no new loan-financed deals in the Pacific. [d-009, strong]

## Lessons from past cases

Strong means at least two sources and one claim checked twice. Weaker means less than that.

- **appropriations-not-the-limit** (strong, 4 sources): After 2025 Congress kept foreign-aid money near prior levels under new accounts, but obligations and disbursements collapsed; delivery capacity, not legal authority, is the binding limit.
- **certification-after-election** (strong, 4 sources): After the coups in Thailand (2006, 2014) and Fiji (2006), military aid came back when the State Department certified an elected government, five weeks to four months after the vote. In Thailand in 2008 the first restored amounts were below the pre-cut level. Know the certification route before a restart is needed.
- **dod-cannot-substitute** (strong, 10 sources; disputed by c-049): DoD's own aid authorities are narrow, small and shrinking, and need a civilian partner to assess needs and distribute; military lift helps only beside a civilian team.
- **gains-need-presence** (strong, 3 sources): Stabilization gains rarely outlasted the physical presence of US personnel; build with local authorities that will stay.
- **narrow-first-channel** (strong, 5 sources): The long absences studied (Burma, Vietnam, Ecuador) each ended with one narrow, politically safe program first (health, prosthetics or migrant relief), tied to a diplomatic step, before a full mission came back.
- **political-foundation-first** (strong, 2 sources): Put a political strategy and local governance in place before high-cost sector programs; aid conditioned on results, shared with other donors.
- **restorations-reverse** (strong, 4 sources): Restored aid is often cut again (Cambodia 2018, Burma 2021, Pakistan 2018). A rebuild plan needs a fallback channel that survives the next break.
- **rivals-pledge-fast-deliver-less** (strong, 13 sources; disputed by a-aus-119m, d-002, d-007): We found no sign that China filled the 2025 US gap in the Asia-Pacific. It pledged fast and visibly after disasters and gave a few small grants (Cambodian demining, Rohingya cooking gas). How much of its 2025 pledges it has paid is not known. Lowy, CGD and the experts Devex asked all say it has not replaced the US work.
- **start-small** (strong, 5 sources; disputed by b-045): Large, fast reconstruction spending in a live conflict fed waste and corruption; money cannot stand in for time. Start small and grow with absorptive capacity.
- **surge-corps-never-funded** (strong, 7 sources): Staff, not money, binds a rebuild. The standing civilian surge forces set up after 2004 were never fully staffed or funded, and rotations erased memory.
- **us-edge-is-grants** (strong, 5 sources; disputed by d-017): Where China is the larger financier, its money is mostly non-concessional loans and much of it was never spent; the US was the region's largest grant donor. A rebuild competes best on grants in health, governance and civil society, not on infrastructure lending.
- **waivers-saved-ally-work** (strong, 4 sources): Ally-relevant war-legacy work (demining, dioxin, Rohingya food) survived through waivers and quick restarts; these are the cheapest footholds for a wider return.
- **where-aid-sits-is-contested** (strong, 6 sources): Whether rebuilt aid should sit inside State or in its own agency is contested. Analysts who weigh the merger route warn it lasts only with a statute and protected specialist staff; the 1999 USIA merger is the cautionary case.

## Similar past cases

- Here: Fiji: aid frozen after the 2006 coup, certified back in 2014. First step back: Certification after elections; arms-sales ban lifted seven months later.
- Here: Fiji, Samoa and Tonga: all Peace Corps volunteers left in 2020 and came back in 2022-23. First step back: Volunteers back at each government's invitation, after the US promised their return at the Pacific Islands Forum in July 2022.
- Elsewhere: Bolivia: USAID expelled in 2013; diplomatic ties back in 2026. First step back: Ambassadors and drug-enforcement coordination (February 2026).
- Elsewhere: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- Elsewhere: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.
- Elsewhere: Cambodia: demining frozen, waived and refunded in 2025; China pledged in the gap. First step back: Waiver for scheduled demining money, then a small new grant.

## Not settled

10 claims about this place or its region rest on one source or are disputed. The first few:
- Australia's March 2025 budget shifted A$119M toward the Pacific and Southeast Asia, explicitly to fill US gaps, including A$5M to sustain HIV programs in PNG, Fiji and the Philippines; the money was reallocated from multilateral funds, not new. [a-aus-119m, one source, not yet confirmed]
- CGD estimated 100% cuts to small USAID programs in Palau ($2M), Vanuatu ($2M), Solomon Islands ($1M) and Fiji ($1M). [a-cgd-pacific, disputed by a-lowy-pacific]
- Lowy reports China had 'so far' not rushed to fill the Pacific gap; China, New Zealand and Japan each contribute roughly $250M a year (no trend given). [a-lowy-nofill, one source, not yet confirmed]
- The Lowy Institute says roughly 80% of US aid to the Pacific Islands goes to the Federated States of Micronesia, Palau and the Marshall Islands through Compacts of Free Association, run mostly by the Department of the Interior rather than USAID, so they are largely insulated from Washington's broader funding cuts. Leaving those three out, the US ranks only ninth among aid donors to the Pacific, giving about 1.4% of the region's aid, roughly $42 million a year. [a-lowy-pacific, disputed by a-cgd-pacific]
- US aid to the Pacific excluding COFA states is about US$42 million a year (1.4% of regional assistance); the authors say China has not filled the gap so far, though Chinese aid is expanding into humanitarian relief and education. [d-006, one source, not yet confirmed]

## Sources

- a-aus-119m: Australia redirects foreign aid to Pacific and Southeast Asia after US cuts (SBS News). https://www.sbs.com.au/news/article/budget-redirects-foreign-aid-to-pacific-islands-and-southeast-asia-after-trump-aid-cuts/nneoqzs8t
- a-cgd-pacific: USAID Cuts: New Estimates at the Country Level (Center for Global Development (Sandefur, Kenny)). https://www.cgdev.org/blog/usaid-cuts-new-estimates-country-level
- a-lowy-nofill: The Pacific will endure US aid cuts but China wins narrative advantage (Lowy Institute (Dayant, Duke)). https://www.lowyinstitute.org/publications/pacific-will-endure-us-aid-cuts-china-wins-narrative-advantage
- a-lowy-pacific: The Pacific will endure US aid cuts but China wins narrative advantage (Lowy Institute (Dayant, Duke)). https://www.lowyinstitute.org/publications/pacific-will-endure-us-aid-cuts-china-wins-narrative-advantage
- b-045: The State Department Does Foreign Aid Better (German Marshall Fund). https://www.gmfus.org/download/article/24191
- c-049: Trump's Disaster Aid Rebound (Council on Foreign Relations). https://www.cfr.org/expert-brief/trumps-disaster-aid-rebound
- d-001: China now favours frequent small grants as big project lending subsides (2026 Pacific Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-pacific-aid-map-report/china-now-favours-frequent-small-grants-as-big-project-lending-subsides
- d-002: 2026 Pacific Aid Map: Australia expands Pacific aid lead as China shifts strategy (Lowy Institute). https://www.lowyinstitute.org/newsroom/2026-pacific-aid-map-australia-expands-pacific-aid-lead-as-china-shifts-strategy
- d-004: 2026 Pacific Aid Map: Australia expands Pacific aid lead as China shifts strategy (Lowy Institute). https://www.lowyinstitute.org/newsroom/2026-pacific-aid-map-australia-expands-pacific-aid-lead-as-china-shifts-strategy
- d-005: Lowy Institute Pacific Aid Map Key Findings Report 2026 (Lowy Institute). https://pacificaidmap.lowyinstitute.org/downloads/Lowy-Institute-Pacific-Aid-Map-Key-Findings-Report-2026.pdf
- d-006: The Pacific will endure US aid cuts but China wins narrative advantage (Lowy Institute (Dayant, Duke)). https://www.lowyinstitute.org/publications/pacific-will-endure-us-aid-cuts-china-wins-narrative-advantage
- d-007: China now favours frequent small grants as big project lending subsides (2026 Pacific Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-pacific-aid-map-report/china-now-favours-frequent-small-grants-as-big-project-lending-subsides
- d-009: China's Pacific aid: rebounding and recalibrated (Lowy Institute, The Interpreter). https://lowyinstitute.org/the-interpreter/china-s-pacific-aid-rebounding-recalibrated
- d-017: Lowy Institute Southeast Asia Aid Map 2025 Key Findings Report (Lowy Institute). https://seamap.lowyinstitute.org/assets/downloads/Lowy%20Institute%20Southeast%20Asia%20Aid%20Map%20-%202025%20Key%20Findings%20Report.pdf
- e-026: US suspends aid to Fiji (VOA) (Voice of America). https://www.voanews.com/a/a-13-2006-12-20-voa1/326651.html
- e-027: Fiji: Background and Issues for Congress (IF12831) (Congressional Research Service (via EveryCRSReport)). https://www.everycrsreport.com/files/2026-11-23_IF12831_61922bec0489d870b443c981e4046e9343aba2e0.html
- e-028: Determination and Certification Regarding Assistance to Fiji (Public Notice 8955) (Federal Register (via Justia mirror)). https://regulations.justia.com/regulations/fedreg/2014/11/25/2014-27933.html
- e-029: U.S. rescinds ban on military sales to Fiji (PBS NewsHour / Associated Press). https://www.pbs.org/newshour/world/u-s-rescinds-ban-military-sales-fiji
- f-011: Peace Corps Volunteers return to Fiji after 2 years (Fijivillage). https://ww3.fijivillage.com/news/Peace-Corps-Volunteers-return-to-Fiji-after-2-years-x5r84f
- f-015: MCC Board affirms foreign assistance model (press release) (Millennium Challenge Corporation). https://www.mcc.gov/news-and-events/release/release-082225-board-affirms-foreign-assistance/
- f-016: Press release: Fiji compact development (Millennium Challenge Corporation). https://www.mcc.gov/news-and-events/release/release-022627-fiji-compact-development/

