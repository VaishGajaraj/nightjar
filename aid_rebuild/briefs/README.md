# Restart briefs

In 2025 the US cut most of its foreign aid. Each file here is one page about one country:
how much US aid it got before and after the cuts, which US programs are still paid for,
which of those could be a starting point if the US wanted to rebuild, what happened in
order, what other countries gave, lessons from past cases, and what is still unsure.

A program builds every page from the data in `aid_rebuild/`. It adds no numbers of its own.
The pages give no advice. They pick starting points with two fixed rules, written out in
`ontology/src/hontology/aidbrief.py`. Every claim has an id that leads to its source.

Countries: the six with the biggest cuts (Philippines, Bangladesh, Nepal, Burma, Sri Lanka,
Indonesia); Vietnam and Cambodia (war clean-up programs and past restarts); and six Pacific
countries: Samoa, Tonga and Fiji (Peace Corps came back in 2022-23), Solomon Islands (a
promised Peace Corps return stalled for years while its ties with China grew), Papua New
Guinea and Kiribati (US partners where China competes for influence); Thailand (a US treaty
ally; US-funded care in the Myanmar refugee camps on its border ended in July 2025) and
Laos (US-funded clearance of unexploded US bombs stopped in January 2025 and came back);
Timor-Leste (MCC ended a $420M deal in 2025 before a sewage plant for the capital was built)
Vanuatu (Peace Corps volunteers came back in July 2024, days after a US embassy opened); and
Mongolia (an MCC water deal told to wind down in April 2025 finished on schedule in March 2026);
the Maldives (US programs stopped in 2025, two years after the US opened an embassy there); and
Malaysia (US money for UNHCR's work with about 214,000 refugees fell by about two thirds).

To rebuild the pages after the data changes: `python -m hontology briefs aid_rebuild/briefs`.
A test fails if a page is out of date. For any other country: `python -m hontology brief PHL`.
