# Restart brief: Kiribati

The US used to pay for aid programs in Kiribati. Many were cut in 2025. This page shows what
public records say about restarting them. A program builds it from the data in this repo
(`python -m hontology brief`). It does not give advice. It applies two simple rules, explained below.

Years are US government budget years (2026 means October 2025 to September 2026). The 2026
numbers go to June at the latest, and less for some agencies. Dollar amounts from the US
spending database are adjusted to 2025 dollars. Amounts inside quoted sources are as the source gave them.

## How much US aid there was

New money the US agreed to spend each year: $3.3M on average in 2023-24, $0.0M in 2025 (-100%). This counts every agency except MCC (below). Source: ForeignAssistance.gov, `fa_ledger/obligations.csv`.

| Area of work | Per year, 2023-24 | 2025 | What happened |
|---|---:|---:|---|
| Economic development | $2.8M | $0.0M | stopped |
| Everything else (under $1M a year in 2023-24) | $0.6M | $0.0M | not rated |

Kept going means at least 75% of the money was left. Cut back means 10-75%. Stopped means under 10%.

MCC (the Millennium Challenge Corporation) signs large deals that run for years, so it is counted by money actually spent: $1.4M in 2024, $3.1M in 2025 (kept going).

## What the US still pays for in 2026

Each row is one type of program. A program that does several kinds of work is counted in each of its
rows, so the rows can't be added up.

| Agency | Area of work | Carried out by | Programs in 2026 | Same type in 2024 |
|---|---|---|---:|---:|
| Millennium Challenge Corporation | Economic Development | the US government itself | 2 | 3 |

Full table: `fa_ledger/live_channels.csv` (from ForeignAssistance.gov).

## Where a restart could begin

Two rules pick programs from the list above.

Rule 1: health or emergency-relief programs run by charities, the UN or religious groups. Past restarts began this way (lessons `narrow-first-channel`, `ngo-channels-are-the-bridge`).
- None found here.

Rule 2: programs of MCC and the Peace Corps (US volunteers). Across the Asia-Pacific these two paid out more in 2025 than in 2024. The State Department's number of programs held up too, but partly because it took over USAID programs under new labels, so State counts only under Rule 1 (`research/ledger.md`, case `nepal-mcc-2025`).
- Millennium Challenge Corporation: Economic Development (2 programs)

## Timeline

- 2023-09-25: MCC threshold program, Kiribati (jobs abroad): agreement (MCC and Kiribati). $29.1M to help workers take jobs abroad. [f-014]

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
- **start-small** (strong, 5 sources; disputed by b-045): Large, fast reconstruction spending in a live conflict fed waste and corruption; money cannot stand in for time. Start small and grow with absorptive capacity.
- **surge-corps-never-funded** (strong, 7 sources): Staff, not money, binds a rebuild. The standing civilian surge forces set up after 2004 were never fully staffed or funded, and rotations erased memory.
- **where-aid-sits-is-contested** (strong, 6 sources): Whether rebuilt aid should sit inside State or in its own agency is contested. Analysts who weigh the merger route warn it lasts only with a statute and protected specialist staff; the 1999 USIA merger is the cautionary case.

## Similar past cases

- In the region: Fiji: aid frozen after the 2006 coup, certified back in 2014. First step back: Certification after elections; arms-sales ban lifted seven months later.
- In the region: Fiji, Samoa and Tonga: all Peace Corps volunteers left in 2020 and came back in 2022-23. First step back: Volunteers back at each government's invitation, after the US promised their return at the Pacific Islands Forum in July 2022.
- Elsewhere: Bolivia: USAID expelled in 2013; diplomatic ties back in 2026. First step back: Ambassadors and drug-enforcement coordination (February 2026).
- Elsewhere: Burma: aid halted in 1988, mission re-established in 2012. First step back: Limited health programs through NGOs, run from the Bangkok regional mission from 2003.
- Elsewhere: Cambodia: aid suspended after the 1997 coup, government aid barred 1998-2007, curtailed again in 2018. First step back: Humanitarian aid within about a month; health, HIV and education through NGOs throughout the bar.

## Not settled

5 claims about this place or its region rest on one source or are disputed. The first few:
- Australia's March 2025 budget shifted A$119M toward the Pacific and Southeast Asia, explicitly to fill US gaps, including A$5M to sustain HIV programs in PNG, Fiji and the Philippines; the money was reallocated from multilateral funds, not new. [a-aus-119m, one source, not yet confirmed]
- Lowy reports China had 'so far' not rushed to fill the Pacific gap; China, New Zealand and Japan each contribute roughly $250M a year (no trend given). [a-lowy-nofill, one source, not yet confirmed]
- The Lowy Institute says roughly 80% of US aid to the Pacific Islands goes to the Federated States of Micronesia, Palau and the Marshall Islands through Compacts of Free Association, run mostly by the Department of the Interior rather than USAID, so they are largely insulated from Washington's broader funding cuts. Leaving those three out, the US ranks only ninth among aid donors to the Pacific, giving about 1.4% of the region's aid, roughly $42 million a year. [a-lowy-pacific, one source, not yet confirmed]
- US aid to the Pacific excluding COFA states is about US$42 million a year (1.4% of regional assistance); the authors say China has not filled the gap so far, though Chinese aid is expanding into humanitarian relief and education. [d-006, one source, not yet confirmed]
- Newsline Samoa reported that Vice President Kamala Harris told the Pacific Islands Forum in a virtual address on 12 July 2022 that the US would return Peace Corps volunteers to the region. At the time Samoa had no Peace Corps volunteers, and the local office kept a staff of three. [f-003, one source, not yet confirmed]

## Sources

- a-aus-119m: Australia redirects foreign aid to Pacific and Southeast Asia after US cuts (SBS News). https://www.sbs.com.au/news/article/budget-redirects-foreign-aid-to-pacific-islands-and-southeast-asia-after-trump-aid-cuts/nneoqzs8t
- a-lowy-nofill: The Pacific will endure US aid cuts but China wins narrative advantage (Lowy Institute (Dayant, Duke)). https://www.lowyinstitute.org/publications/pacific-will-endure-us-aid-cuts-china-wins-narrative-advantage
- a-lowy-pacific: The Pacific will endure US aid cuts but China wins narrative advantage (Lowy Institute (Dayant, Duke)). https://www.lowyinstitute.org/publications/pacific-will-endure-us-aid-cuts-china-wins-narrative-advantage
- b-045: The State Department Does Foreign Aid Better (German Marshall Fund). https://www.gmfus.org/download/article/24191
- c-049: Trump's Disaster Aid Rebound (Council on Foreign Relations). https://www.cfr.org/expert-brief/trumps-disaster-aid-rebound
- d-001: China now favours frequent small grants as big project lending subsides (2026 Pacific Aid Map Report) (Lowy Institute). https://www.lowyinstitute.org/publications/2026-pacific-aid-map-report/china-now-favours-frequent-small-grants-as-big-project-lending-subsides
- d-002: 2026 Pacific Aid Map: Australia expands Pacific aid lead as China shifts strategy (Lowy Institute). https://www.lowyinstitute.org/newsroom/2026-pacific-aid-map-australia-expands-pacific-aid-lead-as-china-shifts-strategy
- d-004: 2026 Pacific Aid Map: Australia expands Pacific aid lead as China shifts strategy (Lowy Institute). https://www.lowyinstitute.org/newsroom/2026-pacific-aid-map-australia-expands-pacific-aid-lead-as-china-shifts-strategy
- d-005: Lowy Institute Pacific Aid Map Key Findings Report 2026 (Lowy Institute). https://pacificaidmap.lowyinstitute.org/downloads/Lowy-Institute-Pacific-Aid-Map-Key-Findings-Report-2026.pdf
- d-006: The Pacific will endure US aid cuts but China wins narrative advantage (Lowy Institute (Dayant, Duke)). https://www.lowyinstitute.org/publications/pacific-will-endure-us-aid-cuts-china-wins-narrative-advantage
- d-009: China's Pacific aid: rebounding and recalibrated (Lowy Institute, The Interpreter). https://lowyinstitute.org/the-interpreter/china-s-pacific-aid-rebounding-recalibrated
- f-003: Peace Corps are coming back (Newsline Samoa). https://newslinesamoa.com/peace-corps-are-coming-back
- f-014: Kiribati Threshold Program (Millennium Challenge Corporation). https://www.mcc.gov/where-we-work/program/kiribati-threshold-program/

