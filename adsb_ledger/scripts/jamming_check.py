"""Exploratory, not pre-registered: does the low-NIC share point where EASA says jamming is?

    python jamming_check.py

EASA's Safety Information Bulletin 2022-02R4 (3 July 2026) says GNSS interference
"particularly affects ... the south and eastern Mediterranean, Black Sea, Middle East,
Baltic Sea, and Arctic area". It names regions, not countries. The country lists below
are this project's reading of those regions (coastal and bordering countries), chosen
before looking at the ranking, with one later correction: Natural Earth maps Northern
Cyprus as its own unit (CYN), which the first list left out of the Mediterranean; a review
caught it and it was added (see results/FINDINGS.md). Ranks countries by the share of direct ADS-B positions with
NIC below 7, airborne only and shared out by area, in measurable squares only, per year, for countries with at least 2,000
such positions in that year. Writes results/jamming_check.md.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MIN_POSITIONS = 2000
TOP = 15
REGIONS = {
    "Baltic Sea": "EST LVA LTU POL FIN SWE DNK DEU RUS",
    "Black Sea": "UKR ROU BGR TUR GEO RUS MDA",
    "south and eastern Mediterranean": "CYP CYN ISR LBN SYR EGY LBY TUR GRC MLT TUN DZA MAR PSE",
    "Middle East": "IRQ IRN JOR SAU KWT ARE QAT BHR OMN YEM SYR ISR LBN PSE",
    "Arctic": "NOR FIN SWE RUS ISL",
}
NAMED = {c for v in REGIONS.values() for c in v.split()}


def main() -> None:
    year = defaultdict(lambda: [0, 0])
    for r in csv.DictReader(open(HERE / "results/ledger.csv")):
        acc = year[(r["quarter"][:4], r["iso3"])]
        acc[0] += int(r["nic_n_measurable"])
        acc[1] += int(r["nic_low_measurable"])
    lines = ["# Low-NIC ranking against EASA's named regions (exploratory)", "",
             "Not pre-registered. See scripts/jamming_check.py for the region-to-country reading.", "",
             "This is not a ranking of who is jammed, and it names no source of jamming. A low NIC means a "
             "plane reported that its GPS position was less exact. Old or faulty equipment does that too. "
             "Neighbouring countries share map squares, so they are not separate evidence. Countries where "
             "little is heard are missing, so a country that is not listed is not cleared. No single country's "
             "figure has been checked against another source. The one thing taken from this table is the count "
             "of top-15 countries inside the regions that EASA, Europe's air safety agency, names in public.", ""]
    for y in sorted({k[0] for k in year}):
        ranked = sorted(((v[1] / v[0], iso, v[0]) for (yy, iso), v in year.items()
                         if yy == y and v[0] >= MIN_POSITIONS), reverse=True)
        if not ranked:
            continue
        base = sum(1 for _, iso, _ in ranked if iso in NAMED) / len(ranked)
        top = ranked[:TOP]
        hits = sum(1 for _, iso, _ in top if iso in NAMED)
        lines += [f"## {y}", "",
                  f"Countries with enough positions: {len(ranked)}; {base:.0%} of them sit in a named region.",
                  f"Top {len(top)} by low-NIC share: {hits} in a named region.", "",
                  "| Rank | Country | Low-NIC share | Positions | In a named region |", "|---|---|---|---|---|"]
        for i, (s, iso, n) in enumerate(top, 1):
            lines.append(f"| {i} | {iso} | {s:.3f} | {n:,} | {'yes' if iso in NAMED else 'no'} |")
        lines.append("")
    (HERE / "results/jamming_check.md").write_text("\n".join(lines))


if __name__ == "__main__":
    main()
