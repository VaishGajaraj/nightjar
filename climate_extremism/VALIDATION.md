# Validation log: climate_extremism

This log records each check of the climate study's numbers and sources. Each pass
downloads a sample of the data again from the original publishers and reruns it, re-reads
the cited sources, checks that no invented data sits outside test files, and records what
was fixed or taken back. Earlier passes are summarised in [../RETRO.md](../RETRO.md).

## 17 December 2026 (evening), after Amendment 3

Command, with sample years not used in the first pass:

    python scripts/validate.py --years 2014 2022 --chirps-year 2016 \
        --gauge-areas mali_north_centre euphrates_tigris

### Numbers rerun from the real sources: 21 of 21 checks pass

| Check | Result |
|---|---|
| PERSIANN-CDR and CMORPH-CDR, 2014 and 2022, downloaded again from NOAA's open buckets | 365 files each year, valid days identical, largest monthly-sum difference 0 mm |
| CHIRPS v3 2016, downloaded again from UCSB | missing cells identical, largest difference 0 mm |
| Georeferencing, one day each of PERSIANN, CMORPH (19 Jul 2016) and CHIRPS (Jul 2016), looked up by each file's own latitude and longitude | largest difference 0, 8.6e-07 and 1.3e-05 mm |
| UCDP GED 26.1 downloaded again | 39,122,522 bytes, SHA-256 identical, 417,968 rows |
| Events per treated area recounted with plain csv and shapely, not the project's reader | 1,869 / 597 / 302 / 3,028 / 8,251, all equal to the committed counts |
| GHCN-Daily gauge files refetched | central and northern Mali 2,854 station-days, Euphrates and Tigris 1,082, both equal |
| Every results table recomputed from the caches | area_years.csv, tests.json, events/area_seasons.csv and events/tests.json byte-identical, Amendment 3 included |

Short names in the table: PERSIANN-CDR, CMORPH-CDR and CHIRPS are the three satellite
rainfall records; NOAA is the US National Oceanic and Atmospheric Administration; UCSB is
the University of California, Santa Barbara; UCDP GED is the Uppsala Conflict Data
Program's Georeferenced Event Dataset; GHCN-Daily is NOAA's open archive of daily
rain-gauge readings. SHA-256 is a fingerprint of a file: identical means the file did not
change.

### Citations: 14 sources re-read, 4 fixed, 1 note added

Each source was opened on the publisher's page, its DOI (permanent link), PubMed, a
repository or an official data page. A search snippet did not count.

- **OK as cited (10):** Mach et al. 2019; Burke, Ferguson, Hsiang and Miguel 2024;
  Kelley et al. 2015; Pham-Duc et al. 2020; adelphi 2019; Weidmann 2016; Harari and La
  Ferrara 2018; Wikipedia's 2009 Boko Haram uprising page; the CFR (Council on Foreign
  Relations) al-Shabaab backgrounder; the CHIRPS v3 page. Two corrections built into the
  records are now marked confirmed: PERSIANN-CDR is adjusted to GPCP (Global
  Precipitation Climatology Project), and CMORPH-CDR is corrected with gauges by NOAA's
  CPC (Climate Prediction Center). That GPCP's gauge part is GPCC (Global Precipitation
  Climatology Centre) stays likely. UCDP's CC BY 4.0 licence is confirmed on its
  download page.
- **Fixed, overstated:** Adams et al. 2018 was said to find studies cluster in
  "English-speaking" places. The abstract says only "a few accessible regions", and the
  full text could not be read, so the words were dropped.
- **Fixed, misused:** Eck 2012 was cited as showing under-recording where reporters and
  phones are scarce. It actually compares UCDP GED with ACLED (Armed Conflict Location &
  Event Data Project) and how much both rely on the media. It is now cited for that.
- **Fixed, wording:** Selby et al. 2017 tests drought as a cause of the Syrian civil
  war's onset; the line now says so.
- **Note added, onset source:** the CTC Sentinel profile (Nsaibia and Weiss, 2018) dates
  Ansaroul Islam's first attack to 16 December 2016 and calls it the start of the
  northern Burkina Faso insurgency. The 2015 events it lists are the Tambao mine
  kidnapping (April) and an attack in the west by a predecessor group (October). So the
  pre-registered 2015 onset year for Liptako is weakly supported. The test was not
  changed. An unplanned recheck with onset 2016 gave the same part 1 results (H1 mean
  -0.0007, 95% -0.074 to +0.077, vs +0.0003 committed; H2 and H3 unchanged; none pass)
  and an identical Question 4. Question 5 does not use onset years.
- **Relabelled, no source:** "effects show up mostly where livelihoods depend on
  rain-fed farming and the state is weak" moved from likely to unverified. These have no
  source in the files and are marked unverified where they appear in the
  pre-registration note: Raqqa (Jan 2014), Mosul (Jun 2014), the 2005 to 2011 AQIM
  (al-Qaeda in the Islamic Maghreb) attacks in southern Mauritania, and "national
  services and GPCC hold more gauges than GHCN-Daily".

### Invented data: none outside tests

`tools/check_real_data.py` reports 0 problems. The only random number generators in
`climate_extremism/src`, `scripts` and `common/src` resample real data (bootstrap and
permutation, with fixed seeds so reruns match). The two new shared-code tests carry the
header that marks test-only data.

### Findings changed by this pass and the retest before it

- **Retired:** the Euphrates and Tigris dry-season link (Amendment 3). The study now
  reports no rain-fighting link that survives in any of the five areas.
- **Stands:** the first part's null result (the two satellite records did not drift apart
  after onset), Question 4's null result, Question 5 as written (the rainfall record
  chosen changes what a simple study finds), and the near-stop of open GHCN-Daily gauges
  in central Mali and along the Euphrates (counts refetched above).

## 26 December 2026: the chain of evidence

- Rain-gauge days in central and northern Mali counted again from NOAA's archive with
  separate code: 165.1 a season before 2012 and 37.8 after. Same.
- The five changes in D and their mean worked out again from `results/area_years.csv`: up in
  3 of 5, mean +0.0003. Same. The rainfall files themselves were not read again.
- **Wrong on the repository's front page:** "In Mali, most open rain gauges went silent in
  2012". Five of the six in the centre and north did. In the whole country it was 5 of 18.

## 23 December 2026: fresh re-review

Everything below was computed with new code that does not use this project's helpers,
except where it says so. Downloads were fresh, from the original publishers.

| Finding | What was redone | Verdict |
|---|---|---|
| H1: disagreement D did not rise after onset | All five changes, their mean (+0.0003) and the pass rule recomputed from `area_years.csv`. CMORPH rain anomalies for all four Sahel areas rebuilt from 3,416 daily files (June to September, 1998 to 2025): every area-season matches the table to its rounding (0.0005). PERSIANN was not rebuilt for all years: its reader matched an independent reader exactly on 25 random days, but its anomalies and D itself were not recomputed | holds; wording changed to say what size of change could have been missed |
| H1 interval (-0.073 to +0.078) | Reproduced (-0.075 to +0.079 with another seed). Too narrow because three pairs share a comparison area; drawing years once for all pairs gives -0.093 to +0.090 | verdict holds; wider interval added |
| H2 and H3 failed | Both recomputed from the table | holds |
| Gauge-days fell in central and northern Mali (165 to 38) | Every station in all eight areas refetched and recounted: all 222 area-seasons equal the table | holds; now says it rests on six stations, five of which went silent in 2012 |
| Gauge-days fell along the Euphrates and Tigris after the onset | Yearly counts read: the fall came in 2006, eight years before 2014 | corrected: not linked to the onset |
| Question 4: events not recorded worse in dry seasons | Event counts, P and S recomputed from a fresh UCDP GED 26.1 download: all equal. H4a had wrongly dropped two area-seasons with no source counts | verdict holds; H4a corrected from -0.0093 (p 0.80) to -0.0163 (p 0.92) |
| Question 5 and Amendment 3: no rain link survives | CMORPH slopes rebuilt from the daily files for Lake Chad, Mali and Liptako: equal to five decimals. PERSIANN, CHIRPS, Somalia and the Euphrates slopes were not rebuilt; pass marks were checked against the committed intervals | holds; "no link" reworded to "none found, large effects only ruled out" |
| Amendment 3 intervals | Whole years of CMORPH rain shuffled 396 to 724 times per Sahel area: 1.8 to 3.5% of the "95%" intervals excluded zero | cautious, so the null is not caused by intervals that are too narrow |
| GDELT follows UCDP in 3 of 5 areas | Correlations recomputed from `area_months.csv` (0.42, 0.28, 0.45, 0.01, 0.65), all UCDP months recounted, and GDELT for July 2014 and May 2022 downloaded again (122 files): all ten area-months equal | holds |
| GDELT shows no rain link | Count of intervals excluding zero (0 of 45) and pass marks checked from the committed file; the model was not rerun | holds as computed; wording softened |

Also checked:

- UCDP's codebook for version 26.1 says source counts are complete only from 2014. The
  Question 4 page now says so.
- Sources opened again: Mach et al. 2019 and Burke et al. 2024 (abstract pages only),
  Hsiang et al. 2013 (14% per standard deviation, confirmed), and the CTC Sentinel article
  on Ansaroul Islam (first attack December 2016, 2015 events as described). The others were
  not reopened.
- The shuffled-years p of 0.000 for PERSIANN (Amendment 2) was written before the code
  began counting the real order as one draw. Today's code would print 0.001. The
  committed file was left alone because rerunning it needs all 17 GB of rainfall.
- Natural Earth outlines come from the project's main branch, not a fixed version. Today's
  copy gives the same cells and the same event counts.
