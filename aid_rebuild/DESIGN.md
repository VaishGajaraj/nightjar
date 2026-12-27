# Choosing the ontology's organising axis

19 December 2026. The question: how should research on restarting US aid where it was
removed be organised so that it stays useful as the evidence grows? Four shapes were
compared against three real cut-and-return cases before anything was built.

## The shapes

| Shape | Unit | Good at | Bad at |
|---|---|---|---|
| By issue or sector | A sector (health, demining, food) using the DAC, IATI or US framework codes | Totals, crosswalks to donor data, "which sectors lost most" | The decision to return is made per country, gated by consent and law. A sector row cannot hold "funds only through international organizations" or "return tied to normalization". |
| By place | A country dossier | Matches how returns are decided (country team, ambassador, host agreement) | Lessons, doctrine and global systems (famine early warning, disaster teams, surveys) get copied into every country or left out. Two countries cannot be compared without reading both dossiers. |
| By program or capability | A program, mechanism or enabling capability (staff, partners, data, consent) | Captures what is hard to rebuild and maps straight onto doctrine and inspector-general lessons | Programs die with their award, so the history of a place gets cut into pieces. |
| **Hybrid: the channel** | **One way US aid reached one place**: place x sector x mechanism x partner, with a status and a dated history | Each axis becomes a facet, so every question above is one query | Needs a hand-built record per channel, each tied to evidence |

## Tested against real cases

**Burma, 1988 to 2012** (claim `a-mmr-2012`, rechecked at the source).
Aid was halted in 1988. Limited health work through NGOs was run from the Bangkok
regional mission from 2003, and the mission was re-established in April 2012 with about
$600K, 5-7 US direct hires, and money only through US and international organizations.
- By sector, this splits into a health row and a governance row, and the two facts that
  decided the return (the diplomatic opening and the channel restriction) have nowhere to go.
- By place, it fits well, but the lesson it shares with Vietnam and Ecuador (start with
  one narrow channel) must be repeated in each dossier.
- As a channel (`mmr:mission-2012`) it is one record with three dated changes, a partner
  kind, the capabilities it needed (consent, presence, partners) and one case linking them.

**Vietnam, 1991 to 2000** (`a-vnm-return`, rechecked).
$1M for prosthetics in 1991, the embargo lifted in 1994, an embassy in 1995, a USAID
office in November 2000.
- By capability, the first channel (a humanitarian grant) and the later office are two
  unrelated programs. As a channel they are one history, and the case record says what
  came first.

**Cambodia demining, 2025** (`a-khm-freeze`, `a-khm-waiver`, `a-chn-khm`).
Frozen in January, a $6.36M waiver let scheduled aid continue, China announced $4.4M in
the gap, and a new $675,000 US grant followed in September.
- By sector or place this is fine. The hybrid adds what neither does on its own: the
  rival's pledge is a change on the same channel, with its own actor and kind
  (`gap_pledged`, not `gap_delivered`), so a query for "who filled the gap" can tell a
  pledge from money that arrived.

**Myanmar earthquake, 2025** tested whether capabilities need their own type. No full US
disaster team was there ten days after the quake. The gap was not a missing program but a missing capability
(`disaster_response`), which doctrine (JP 3-29) assumes a civilian agency supplies. Only
the capability axis records that; so capabilities are kept as their own type and linked
from channels and lessons.

## The choice

The hybrid. The channel is the unit; place, sector (ForeignAssistance.gov's nine US
categories, which it cross-walks to DAC codes) and capability are facets. Since round 2,
most channels are **measured**: one per country and US category, with obligations and a
status computed from ForeignAssistance.gov's own data, so the hand-built channels carry
the history and conditions that numbers cannot.
Cases tie channels into whole stories. Lessons tie to capabilities, so a place's dossier
pulls the lessons that bear on what its channels need. Every channel, change and lesson
must link to at least one sourced claim, and the schema refuses one that does not.

The sector facet is deliberately coarse. US account names changed in FY2026 (new
National Security Investment Programs and International Humanitarian Assistance
accounts) and the UN cluster system is being cut from 11 to 8, so finer codes would need
dated crosswalks. That is a next step, not a reason to wait.

## How it fits the existing ontology

It extends `ontology/` (hontology) instead of starting a second graph. New object types:
Claim, Capability, Channel, AidChange, Case, Lesson. Reused: Source (with new kinds:
news, advocacy, analysis, doctrine, law, history) and Area (with region and global
levels). The tier rule mirrors the repository's rule for findings, "a passing rerun and
a cited source": for an outside claim the rerun is a second reader reopening the source.

- A claim is **standard** when it was read in the primary page and a recheck passed,
  **lower** with one of the two, **unchecked** with neither.
- A lesson is **standard** when its claims come from two or more sources and at least
  one is standard, and **lower** when at least one is lower or better. Contesting claims and
  disputed figures are listed beside the tier, never averaged away.
