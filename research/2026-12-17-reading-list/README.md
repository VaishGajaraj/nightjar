# Reading list, 17 December 2026

An annotated list of 212 papers, agency documents, datasets and open tools, in seven areas,
each opened on 17 December 2026 and read for what it says, how it bears on our results, and
whether it confirms them, contradicts them or opens a gap. The write-up that places our
findings against this list is `../2026-12-17-findings-in-context.md`. The ranked directions
that came out of it are in `ROADMAP.md`, under "Next directions from the literature".

| File | Area | Entries |
|---|---|---|
| `damage-remote-sensing.md` | Radar and optical detection of conflict damage and village burning; fire products' omission | 27 |
| `coverage-equity.md` | How ESA decides what Sentinel-1 images; the one-satellite years; cloud; commercial access; NISAR | 32 |
| `gnss-adsb.md` | GPS interference from open flight data, radio occultation, AIS; agency counts 2024-2026 | 29 |
| `osint-verification.md` | Verification standards, photo geolocation and chronolocation, map completeness, recycled footage | 34 |
| `climate-conflict.md` | Rainfall products and their disagreement, the shrinking gauge network, conflict-event data | 32 |
| `famine-displacement.md` | IPC and FEWS NET, crop monitoring in war, cropland masks, displacement estimates | 27 |
| `khthon-and-active-work.md` | What Khthon publishes and is building, peer investigations 2025-2026, open calls | 31 |

## How each entry is written

Every entry gives the source, the address that was opened and the day, then three lines:

- **Found:** what the source itself says, with short quotes where the wording matters.
  `Found (as read):` means the number came from a page summary and was not checked against
  the full text.
- **Bears on us:** confirms, contradicts, context, method to reuse, or opens a gap.
- **Label:** confirmed (read in the source), likely (read in a summary, a secondary report
  or slides), or unverified.

Each file also has "Where our results sit", "Active now (2025-2026)", "Candidate
directions", "Seen, not read" (found but not opened, so not relied on) and a "Reachability
log" of every address tried from this machine.

`python tools/check_sources.py research/2026-12-17-reading-list/*.md` checks that every
entry has an address, an opened date, a Found line, a Bears line and one of the three
labels. With `--cited FILE` it also checks that every address in a write-up appears in a
reading list. CI runs both.

## Checks made after the first pass

Nine load-bearing sources were reopened at the source before the write-up used them:

- ESA's Sentinel High Level Operations Plan (Dec 2021): the priority order, and the passages
  on 12-day global land mapping "with a combined use of S1A and S1B", the Ukraine extension
  and the strip of Russia mapped "upon request from Finland". A page summary first reported
  these passages missing; the PDF's own text has them, so the entry stands. Page summaries
  are not trusted for absence.
- Wagner et al. (Remote Sensing of Environment, 2026): "For 10 events (9.6%) no Sentinel-1
  data were acquired", none of them in Africa or Europe.
- Su et al. (Nature, 2026): "only 13.4% of the global land surface meets the World
  Meteorological Organization requirements" for precipitation monitoring.
- Racek et al. (PNAS Nexus, 2025); Park, Lee and Son (arXiv 2026); Jung (arXiv 2026);
  Bertetti et al. (arXiv 2024); Khthon's Sudan page; and the Yale Humanitarian Research
  Lab's news page on the 41 North Darfur communities (see the correction in the write-up).

## What was left out, and why

- One research area is out of scope; sources centred on it were
  skipped and no direction here touches it.
- Hosts blocked from this machine (63 of 89 tried; 19 open, the rest flaky or unclear) are listed in `reachability.csv`, made
  by `python tools/reachability.py research/2026-12-17-reading-list/*.md --out
  research/2026-12-17-reading-list/reachability.csv`. No blocked host was reached by another
  route; where a page was read through the web reader instead of a script, the entry says so.
- No exact locations of graves, burned villages, receivers or emitters are given.
