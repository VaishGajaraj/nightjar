"""USAID's new obligations by country: the FY2023-24 average against FY2025.

    python aid_rebuild/fa_ledger/usaid_country.py

Reads partners.csv (ForeignAssistance.gov's complete activity file, cut down by
extract_complete.py) and writes usaid_country.csv: one row per country with USAID as the
managing agency. "PAC" sums Palau, Vanuatu, Solomon Islands and Fiji, whose programs are small.
This counts new promises of money, not ended awards.
"""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
GROUPS = {"PAC": ("PLW", "VUT", "SLB", "FJI")}


def build(rows) -> list[dict]:
    obl: dict[tuple[str, str], float] = defaultdict(float)
    for r in rows:
        if r["managing_agency"] == "USAID":
            obl[(r["country_code"], r["fiscal_year"])] += float(r["obligations"] or 0)
    codes = sorted({c for c, _ in obl})
    out = []
    for code in codes + sorted(GROUPS):
        members = GROUPS.get(code, (code,))
        y = {fy: sum(obl[(m, fy)] for m in members) for fy in ("2023", "2024", "2025")}
        base = (y["2023"] + y["2024"]) / 2
        if base <= 0:
            continue
        out.append({"country_code": code, "obl_2023": round(y["2023"]), "obl_2024": round(y["2024"]),
                    "obl_base": round(base), "obl_2025": round(y["2025"]),
                    "change": round(y["2025"] / base - 1, 6)})
    return out


def main() -> None:
    with (HERE / "partners.csv").open(encoding="utf-8") as fh:
        rows = build(csv.DictReader(fh))
    with (HERE / "usaid_country.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
