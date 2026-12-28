# Satellite coverage, tasking equity, and access to Earth observation

All links below were opened in this session (17 Dec 2026). Where a page was read through the WebFetch summariser rather than as raw text, numbers and quotes are "from the page as read" and labelled likely unless they are simple facts. The ESA High Level Operations Plan was downloaded as a PDF and read as raw text, so its quotes are exact.

## Reading list

### How ESA decides what Sentinel-1 images (the priority scheme)

- **ESA Copernicus Space Component Mission Management Team & EUMETSAT (P. Potin, F. Gascon, A. Stromme, C. Zehner et al.) (2021). Sentinel High Level Operations Plan (HLOP), Issue 3 Rev 1, COPE-S1OP-EOPG-PL-15-0020, 16 Dec 2021.** ESA/EUMETSAT agency document. https://Sentinels.copernicus.eu/documents/247904/685154/Sentinel+HLOP+-+Issue+3.1+-+16+Dec+2021.pdf (opened 2026-12-17; full text, PDF read as raw text)
  - Found: This is the written rule for who gets Sentinel radar time. It gives three priorities in descending order: "1 Copernicus service use", "2 National utilisation by Participating States", "3 Other" (international cooperation, science, everything else). For emergency tasking, Copernicus EMS and the Copernicus Security Services come before the baseline plan. On land coverage, the HLOP says "a full mapping of global land areas every 12 days ... has been reached, with a combined use of S1A and S1B", while "Europe EEA-39 is covered every 6 days in both ascending and descending passes". The European scheme was also extended to Ukraine (agriculture, with DG-JRC and DG-NEAR) and to Russia within 200 km of the Finnish border "upon request from Finland". It is dated one week before Sentinel-1B failed.
  - Bears on us: context, and a likely explanation: this is the published mechanism behind gapwatch's pattern. Global 12-day land mapping was written as a two-satellite product. With one satellite, something had to give, and the written priority order puts Copernicus services and participating states first. It does not by itself show which areas were dropped in 2022–25. The Ukraine and Finland-border extensions are documented cases of national requests reshaping coverage outside the EU.
  - Label: confirmed (document text; the land-mapping, Ukraine and Finland passages were rechecked against the PDF's own text on 2026-12-17, section on Sentinel-1 observation scenario)

- **Potin, P. (ESA) (2022). Sentinel-1 mission status (Living Planet Symposium 2022 presentation, 25 May 2022, Bangkok session).** ESA LPS 2022 slides. https://earth.esa.int/living-planet-symposium-2022-presentations/25.05.Wednesday/Bangkok/1330-1510/01_Potin.pdf (opened 2026-12-17; slides, read via summariser)
  - Found: Explains how the Sentinel-1A-only plan was adjusted after the 1B failure. Changes followed "various needs expressed by key users / communities (incl. Copernicus Services)" and requests to the Copernicus helpdesk. Additions went to tectonic and volcanic areas (Africa, Argentina, Bolivia, Colombia, Peru, Mongolia and others), Antarctic ice, and small targets. "At least one acquisition every 12 days is ensured for all of the priority volcanoes." The adjustments "are being performed outside Europe and European waters", because "in Europe all potential Sentinel-1A passes are already part of the standard plan". Sentinel-1A "was already operated close to its max. capacity". The slides do not list what was dropped.
  - Bears on us: confirms and partly tensions. It confirms why every Copernicus country stayed at 0% dark: Europe already took every 1A pass. It is in tension with our result that "faults [were] not prioritised over cities": ESA says it added tectonic coverage outside Europe. The two may both hold (added coverage at named priority volcanoes and faults, while broad fault belts stayed below 3 looks a quarter), but we should test it against ESA's own plan files (see Direction 1).
  - Label: likely (slides read through a summariser; quotes as returned)

- **ESA / Copernicus SentiWiki (2026). S1 Mission page.** ESA documentation. https://sentiwiki.copernicus.eu/web/s1-mission (opened 2026-12-17; page)
  - Found: The plan aims at "the observation requirements of the Copernicus services and of ESA/EU member states", and other users are served "on a best effort basis and with lower priority". From September 2022 to April 2025, "the Sentinel-1A observation scenario was adjusted to mitigate the data gap". Sentinel-1C has been fully operational since early May 2025, Sentinel-1D since 17 April 2026, and Sentinel-1A was due to end in late June 2026.
  - Bears on us: confirms gapwatch's dates: the dark period is bounded by Sep 2022 to Apr 2025 in ESA's own account, which matches our 2022Q1–2025Q1 dark window. Our 2022Q1 start reflects the 1B failure itself (Dec 2021).
  - Label: confirmed

- **ESA Sentinel Online (n.d., current). Sentinel-1 Observation Scenario.** https://sentinels.copernicus.eu/copernicus/sentinel-1/observation-scenario (opened 2026-12-17; page)
  - Found: The plan requires "solving, a priori, the potential conflict among users". The page shows the 1A-only plan from September 2022 alongside the earlier two-satellite maps. It gives no per-country statistics.
  - Bears on us: context. ESA publishes maps, not a ledger.
  - Label: confirmed

### Restored coverage: Sentinel-1C, 1D and the 2026 handover

- **Copernicus Data Space Ecosystem (2026). Sentinel-1 orbital reconfiguration dates (notice).** https://dataspace.copernicus.eu/node/3949 (opened 2026-12-17; page)
  - Found: An interim three-satellite phase began 17 Apr 2026. Sentinel-1C was manoeuvred 9–23 June 2026, with its operations "temporarily suspended". On 24 June, 1D took over 1A's scenario, and 1A operations ended 29 June 2026. The target is a 6-day revisit between 1C and 1D. The new configuration shifts the 6-day pattern by one day compared with 1A/1B.
  - Bears on us: opens a gap. Our 2026 Jan–Sep "~0 dark" result spans the 1C pause and the 1A shutdown. gapwatch should flag 2026Q2–Q3 as a transition period and check whether the June 9–23 pause shows up as a dip anywhere.
  - Label: confirmed

- **ESA (2025). Sentinel-1D reaches orbit on Ariane 6 (news release, 4 Nov 2025).** https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1D_reaches_orbit_on_Ariane_6 (opened 2026-12-17; page)
  - Found: Launched 4 Nov 2025. 1C and 1D will fly "180° apart, to optimise global coverage and data delivery", and 1D replaces 1A. The release does not mention a coverage gap.
  - Bears on us: context. ESA's public messaging does not quantify the 2022–25 gap, which leaves room for our ledger.
  - Label: confirmed

- **[Piyush Agram, inferred from site links] (2025, 6 Jul). Sentinel-1C observation scenario (blog post).** https://piyushrpt.github.io/homepage/posts/2025/s1-s1c (opened 2026-12-17; page)
  - Found: Maps Sentinel-1C footprints that were "previously unimaged" using all S1C SLCs at ASF. It reports added ascending passes over Alaska and eastern Canada, Russia near the European and Kazakh borders imaged on both passes, more coverage at the Sahara edges, and "Data gaps over DRC in previous observation scenarios have now been plugged." No statistics are given.
  - Bears on us: confirms qualitatively that the 1C scenario filled gaps in Russia, the Sahara margins and the DRC. This is the closest prior art to gapwatch's "who came back" view, but it is qualitative and covers one moment.
  - Label: likely (author not named on the page itself; no numbers)

- **Copernicus Data Space Ecosystem (2025). Update of Sentinel-1C early dataset with 1-day repeat configuration demonstration data.** https://dataspace.copernicus.eu/node/2578 (opened 2026-12-17; page)
  - Found: S1C products from 1 Jan to 10 Mar 2025 include "interferometric samples over Europe, Africa and Greenland in 1-day repeat configuration".
  - Bears on us: context. Africa received 1-day-repeat commissioning data in early 2025. This may raise the 2025Q1 look count for some African squares even though it was not the operational scenario. gapwatch should note that commissioning data can inflate 2025Q1.
  - Label: confirmed

### Measured consequences of the one-satellite years (2022–2025)

- **Wagner, W. et al. (2025). The fully-automatic Sentinel-1 Global Flood Monitoring service: Scientific challenges and future directions.** Remote Sensing of Environment 333 (2026) 115108 (online 4 Nov 2025). https://elib.dlr.de/218412/1/1-s2.0-S0034425725005127-main.pdf (opened 2026-12-17; full text, first ~100k characters read via summariser)
  - Found: Covers 2022–2024, when "only Sentinel-1A was operational". Revisit varies by region: Europe 1–3 days, priority regions 4–6, "Most other land areas are observed every 6 to 12 days", with Africa and islands sometimes longer. Of 104 test floods, 73 were detected. "For 10 events (9.6%) no Sentinel-1 data were acquired" (Asia 3, North America 3, South America 2, Oceania 2, Europe 0, Africa 0). Europe detected 19 of 20 events and Africa 13 of 20. Misses were small or medium floods.
  - Bears on us: confirms the Europe-first pattern with an independent outcome measure (floods missed). It partly differs from us on Africa: their 20 African floods had zero no-data cases, while we find Sudan, Chad and southern Libya dark. Their event sample was probably not drawn from Sahel and Sahara conflict areas, so the two results are not directly comparable. A flood-observability test at scale could settle it (Direction 2).
  - Label: likely (numbers from page as read)

- **Jung, Y. (2026). Watching Trade from Space: Measuring Maritime Trade Using Satellite Imagery.** arXiv:2604.15444 (v2, Sept 2026), econ.GN. https://arxiv.org/pdf/2604.15444 (opened 2026-12-17; full text via summariser)
  - Found: "Sentinel-1B failed in December 2021, halving the revisit rate." The share of port-periods with a usable radar look fell for Russian ports from 0.867 overall to 0.675 after December 2021, while US and European port panels did not fall. "the loss concentrates in the Arctic, where seven of ten ports drop out."
  - Bears on us: confirms gapwatch's Russia result (about four fifths dark) from an independent panel and method (ports, not land squares). It is also a published case where the gap affected an economics study's power: the Russian panel lost coverage two months before the sanctions event it studies.
  - Label: likely (numbers from page as read)

- **Biggs, J. et al. (2026). Advances in volcano monitoring driven by the first decade of Sentinel-1 observations.** Remote Sensing of Environment 339, 115377. https://eprints.whiterose.ac.uk/id/eprint/240994/1/1-s2.0-S0034425726001471-main.pdf (opened 2026-12-17; full text, first ~100k characters via summariser)
  - Found: Sentinel-1B "stopped delivering radar data in December 2021". The planned 6-day revisit in Europe and 12 days elsewhere "has not always been practical". At Piton de la Fournaise, ascending passes switched to Stripmap mode after May 2022, a scenario "significantly less favourable" for displacement. The team filled in with ALOS-2. The paper does not quantify global loss.
  - Bears on us: context and method. A priority volcano kept 12-day sampling but in a degraded mode. That fits Potin's "priority volcanoes" promise and suggests that look counts alone (our gapwatch metric) can hide mode changes. gapwatch could record mode as well as count.
  - Label: likely

- **Agram, P. S., Calef, M. T., Olsen, K. M., Carlson, K., Arko, S. (Descartes Labs) (2024). Deformation monitoring with Sentinel-1 Wave mode data.** arXiv:2406.14789. https://arxiv.org/html/2406.14789v1 (opened 2026-12-17; full text via summariser)
  - Found: Wave-mode acquisitions by Sentinel-1A "declined after the Sentinel-1B outage in December 2021, possibly due to increased demand for coverage in IW mode". Since then, Wave-mode land coverage "is largely restricted to Eastern Australia." They show that Wave-mode vignettes can add InSAR temporal sampling.
  - Bears on us: method to reuse and a caveat. gapwatch counts IW only. Wave-mode vignettes are a small, mostly ocean source that our ledger ignores, and the paper says they barely touch land outside Australia, so leaving them out is unlikely to change our dark shares.
  - Label: likely

- **Stolle, F. (WRI) (2022, 2 Feb). Will a malfunctioning satellite spell trouble for forests?** Fern. https://www.fern.org/publications-insight/will-a-malfunctioning-satellite-spell-trouble-for-forests-2464/ (opened 2026-12-17; page)
  - Found: For RADD radar deforestation alerts, revisit in wet regions like the Congo Basin and Southeast Asia goes from six to 12 days. The author calls it "a problem, but not a disaster".
  - Bears on us: context. This early forecast assumed 12-day revisit everywhere. gapwatch shows that some places got far fewer than one look every 12 days (fewer than 3 a quarter). No follow-up measuring actual RADD alert delays in 2022–25 was found.
  - Label: confirmed (as an opinion piece)

### Open optical coverage and cloud-free availability (who gets clear looks)

- **Zhou, Q., Neigh, C., Ju, J., Dabney, P., Cook, B., Zhu, Z., Crawford, C. J., Gascon, F., Strobl, P., Sridhar, M. (2025). Towards seamless global 30-meter terrestrial monitoring: Evaluating 2022 cloud free coverage of harmonized Landsat and Sentinel-2 (HLS) V2.0.** IEEE Geoscience and Remote Sensing Letters. https://www.usgs.gov/publications/towards-seamless-global-30-meter-terrestrial-monitoring-evaluating-2022-cloud-free (opened 2026-12-17; abstract)
  - Found: In 2022, HLS gave a global mean of 69 and a median of 64 cloud-free observations. "The tropical regions have the lowest number of clear observations."
  - Bears on us: confirms our Sentinel-2 finding that cloudy tropical northern South America stays blind (Guyana up to 56%). Our per-country quarterly blind shares are finer than their global summary.
  - Label: confirmed (abstract)

- **Sudmanns, M., Tiede, D., Augustin, H., Lang, S. (2019/2020). Assessing global Sentinel-2 coverage dynamics and data availability for operational Earth observation (EO) applications using the EO-Compass.** International Journal of Digital Earth 13(7):768–784. https://pmc.ncbi.nlm.nih.gov/articles/PMC7455071 (opened 2026-12-17; full text via summariser)
  - Found: Covers 1.36 million Sentinel-2 scenes from 2017. "higher acquisition frequencies do not necessarily yield more cloud-free scenes". There are gaps in the Andes, Himalaya, and parts of tropical Africa and Indonesia, and "large parts of the world have very few cloud-free acquisitions". Scene cloud metadata overestimates cloud at high, bare altitudes.
  - Bears on us: method to reuse and a caveat. This is prior art for an acquisition-plus-cloud ledger, for one year and globally rather than per country per quarter. Its cloud-metadata bias warning applies to our Sentinel-2 blind counts if we use scene-level cloud percentages over the Sahara and Tibet.
  - Label: likely

- **Lewińska, K. E., Ernst, S., Frantz, D., Leser, U., Hostert, P. (2024). Global overview of usable Landsat and Sentinel-2 data for 1982–2023.** Data in Brief 57, 111054. https://doaj.org/article/0c82374d8efa4abfa909e24b37e538e3 (opened 2026-12-17; abstract)
  - Found: A daily, pixel-level dataset of usable (cloud-, snow- and shade-free) Landsat and Sentinel-2 observations on a 0.18° grid, 1982–2023, hosted on Dryad.
  - Bears on us: method to reuse and prior art. This is the closest published optical "coverage ledger". It is a sample grid, not per country, has no radar, and ends in 2023. It could cross-check our Sentinel-2 blind shares, but Dryad is blocked here (see log).
  - Label: confirmed (abstract)

- **Roy, D. P., Ju, J., Mbow, C., Frost, P., Loveland, T. (2010). Accessing free Landsat data via the Internet: Africa's challenge.** Remote Sensing Letters 1(2):111–117. https://pubs.usgs.gov/publication/70208550 (opened 2026-12-17; abstract)
  - Found: Measures how much of the US Landsat archive covers Africa, discusses missing data, and "highlights the current bandwidth constraints on users accessing free Landsat data over the Internet from Africa."
  - Bears on us: context, a classic. Archive gaps over Africa are an old, known pattern. Ours is the radar equivalent for 2022–25.
  - Label: confirmed (abstract)

- **Wulder, M. A. et al. (2016). The global Landsat archive: Status, consolidation, and direction.** Remote Sensing of Environment, doi:10.1016/j.rse.2015.11.032. https://www.usgs.gov/publications/global-landsat-archive-status-consolidation-and-direction (opened 2026-12-17; abstract)
  - Found: Before consolidation, more Landsat data was held outside the USGS archive than inside it. The Landsat Global Archive Consolidation added about 3.2 million images, and "there are regions of the globe that now have markedly improved Landsat data coverage."
  - Bears on us: context. Coverage gaps can come from where data were downlinked and kept, not only from what was imaged. We checked two archives (Planetary Computer and ASF) for exactly this reason.
  - Label: confirmed (abstract)

### Commercial imagery: who gets imaged and who gets cut off

- **Musienko, V., Jacquet, A., Weber, I., Koebe, T. (2025). Coverage Biases in High-Resolution Satellite Imagery.** ICWSM 2025 Workshop (DWMV); arXiv:2505.03842. https://arxiv.org/html/2505.03842v2 (opened 2026-12-17; full text via summariser)
  - Found: Uses archive metadata from Up42, Maxar and Planet STAC catalogues, 2017–2023, across 1,726 subnational regions. The Gini coefficient is 0.64. About half of images fall in the top 10% of regions by subnational HDI, and the bottom 40% get about 10%. "less developed, less populated places have less satellite images available". Descriptively, availability spiked over Khartoum in 2023 and along the Ukraine front line.
  - Bears on us: confirms that coverage inequity exists in commercial archives and offers a method to reuse (Gini by development index). It also sets up a contrast with our result: commercial imagery of Khartoum rose in 2023 while free Sentinel-1 took zero images of Khartoum in 2023–24. That means free and paid coverage can move in opposite directions over the same crisis. Their paper does not study Sentinel or Landsat.
  - Label: likely (numbers from page as read)

- **Al Jazeera (2026, 5 Apr). US satellite firm Planet Labs announces blackout on war on Iran images.** https://aljazeera.com/news/2026/4/5/us-satellite-firm-planet-labs-announces-blackout-on-war-on-iran-images (opened 2026-12-17; page)
  - Found: Planet moved from a 96-hour delay to 14 days, then to an indefinite withhold of Iran and wider Middle East conflict imagery, backdated to 9 March, after a US government request for an "indefinite withhold of imagery". Images are now released case by case ("managed distribution").
  - Bears on us: context for access_ledger (Iran/Gulf 2026 is already in it via Bloomberg and Al-Monitor). This adds the third escalation step and the backdating detail.
  - Label: confirmed (news report)

- **NOAA Office of Space Commerce, CRSRA (2023, 7 Aug). NOAA Eliminates Restrictive Operating Conditions From Commercial Remote Sensing Satellite Licenses.** https://space.commerce.gov/noaa-eliminates-restrictive-operating-conditions-from-commercial-remote-sensing-satellite-licenses/ (opened 2026-12-17; page)
  - Found: NOAA removed 39 temporary conditions. Global imaging restrictions for certain modes now cover less than 1% of Earth's surface. "a small number of temporary Tier 3 conditions were retained to protect national security", re-validated by the Secretary of Defense each year.
  - Bears on us: context for access_ledger. The formal license rules loosened in 2023, but the 2026 Iran withhold came by government request, not license condition. Restrictions moved from published conditions to less visible requests, which is harder to audit.
  - Label: confirmed

- **Mellor, H. (2025, Oct). Earth Observation Dependency and the Case for a New Global Norm.** Global Policy. https://www.globalpolicyjournal.com/sites/default/files/pdf/Mellor%20-%20Earth%20Observation%20Dependency%20and%20the%20Case%20for%20a%20New%20Global%20Norm.pdf (opened 2026-12-17; full text via summariser)
  - Found: Argues that climate-vulnerable states' dependence on EO controlled by a few powers is "structurally unjust" and proposes a norm of guaranteed emergency access. He reports that developing countries receive 0.4% of upstream EO revenue, citing a 2022 ESA-linked report, and that NASA's SERVIR programme was reportedly shut down in March 2025 after USAID cuts.
  - Bears on us: context. This is a normative argument without coverage measurement. Our ledger supplies the kind of evidence it lacks.
  - Label: likely (secondary figures as cited by the author)

### Rapid mapping and disaster-charter equity

- **Voigt, S. et al. (2016). Global trends in satellite-based emergency mapping.** Science, doi:10.1126/science.aad8728. https://www.usgs.gov/publications/global-trends-satellite-based-emergency-mapping (opened 2026-12-17; abstract)
  - Found: Analyses more than 1,000 satellite emergency-mapping incidents, 2000–2014. Mapping is "most intensively deployed in Asia and Europe" and "follows well the geographic, physical, and temporal distributions of global natural disasters."
  - Bears on us: context and a baseline claim to test. It covers natural disasters only. No equivalent for conflicts or slow-onset crises was found.
  - Label: confirmed (abstract)

- **International Charter Space and Major Disasters (2025, 12 Nov). Universal Access: Extending the Charter's Reach to Combat Disasters.** https://disasterscharter.org/news/universal-access-extending-the-charter-s-reach-to-combat-disasters (opened 2026-12-17; page)
  - Found: 1,002 activations, over 145 countries, and 2024 had the most (85). Since 2012, 56 countries have become Authorised Users via Universal Access. Sudan has activated 5 times. No regional breakdown is given.
  - Bears on us: context. Charter activations depend on a national authority asking, so countries in war or without a working disaster agency may be under-served. Testing that needs the activation list, which is blocked here (see log).
  - Label: confirmed (page)

- **Copernicus EMS Mapping (n.d., current). Statistics page.** https://mapping.emergency.copernicus.eu/stats/ (opened 2026-12-17; page, JavaScript content not loaded)
  - Found: "more than 1000" activations, "over 120 countries". No breakdown was visible.
  - Bears on us: context only. There is no published per-country equity analysis on the page.
  - Label: confirmed (headline only)

### Prior art: does anyone publish a per-country coverage ledger?

- **CEOS Systems Engineering Office (n.d., current). GFOI Country Coverage Reports.** https://ceos.org/ourwork/virtual-constellations/lsi/sdcg/country-reports (opened 2026-12-17; page)
  - Found: Per-country PDF and XLS reports of historical scene availability for over 70 forest countries: Landsat 5/7/8, Sentinel-1A/1B and Sentinel-2A, with scene lists and low-cloud subsets.
  - Bears on us: prior art exists. This is the nearest thing to our ledger: per country, from archives, including Sentinel-1. It differs from ours in that it covers forest countries only, holds scene lists rather than a "dark share" of land per quarter, has no 2022–25 gap analysis, and gives no people or conflict exposure. The page lists Sentinel-1B but no 1C/1D, which suggests it has not been updated for the new constellation (likely, not confirmed).
  - Label: confirmed (page)

- **Alaska Satellite Facility (n.d., current). Sentinel-1 Acquisition Maps.** https://asf.alaska.edu/daac/sentinel-1-acquisition-maps/ (opened 2026-12-17; page)
  - Found: Monthly acquisition maps and cumulative coverage heat maps of Sentinel-1 GRD/SLC since 2014, "updated monthly".
  - Bears on us: prior art exists for maps. They are pictures without per-country numbers. Our ledger adds country and quarter tables, a darkness threshold and exposure overlays.
  - Label: confirmed

- **ESA Sentinel Online (current). Sentinel-1 acquisition plans (KML), with archive.** https://sentinels.copernicus.eu/copernicus/sentinel-1/acquisition-plans (opened 2026-12-17; page)
  - Found: Roughly 20-day KML plans per satellite, plus an archive "dating back to April 2015". Sentinel-1B's section holds a single Jan–Feb 2022 file.
  - Bears on us: method to reuse. ESA's own intended coverage for every cycle of 2022–25 is public. We have only measured what was acquired. Comparing plan with archive can show whether dark areas were never planned (a priority choice) or planned and lost (see Direction 1).
  - Label: confirmed

### NISAR observation plan and release

- **ASF DAAC (2026). NISAR availability overview.** https://nisar-docs.asf.alaska.edu/availability-overview/ (opened 2026-12-17; page)
  - Found: L-band has been collected since Aug 2025 over "nearly all global landmasses". The releases ran: BETA on 27 Feb 2026 (Oct 2025–Jan 2026 subset), PROVISIONAL from 20 Jul 2026 (acquisitions from 17 Jun 2026), and VALIDATED from 6 Nov 2026 (acquisitions from 21 Oct 2026). There is a permanent data gap from 2026-07-27 to 2026-08-10. Reprocessing of pre-Oct 2026 data is planned for 2027.
  - Bears on us: opens a gap. Our "NISAR covered all 36 crisis countries in 2026Q3" result falls partly inside a known instrument gap (27 Jul–10 Aug) and uses PROVISIONAL products. Results should say which processing version they used, and should be re-run on the 2027 VALIDATED reprocessing.
  - Label: confirmed

- **Fielding, E. J., Jones, C., Cheng, C., Rosen, P. (JPL) (2026). NISAR Urgent Response Products for Natural Hazards and Disasters (FRINGE 2026 presentation).** https://fringe2026.esa.int/iframe-agenda/files/ID_499.pdf (opened 2026-12-17; slides via summariser)
  - Found: The baseline Reference Observation Plan comes first: "No changes will be implemented that would redirect NISAR away from baseline plan". Urgent-response products are triggered by PAGER Red/Orange earthquakes and similar events, with an L0 latency of about 2 hours. Only 33 people have login access to request them manually. The plan says "Rely on Sentinel-1 for Arctic".
  - Bears on us: context. NISAR's systematic plan is near-global, so equity questions shift from "imaged?" to "processed quickly, and for whom?". Urgent-response triggers are hazard-based (USGS PAGER). Conflicts are not a trigger.
  - Label: likely (slides via summariser)

### Context on wider data-continuity and dataset-bias concerns

- **Congressional Research Service (2025, updated 16 Jun). Landsat, What's Next? (Insight IN12281).** https://www.everycrsreport.com/reports/IN12281.html (opened 2026-12-17; page)
  - Found: The FY2026 request would restructure Landsat Next. NASA asks $70M for Sustainable Land Imaging and "no funding for Landsat Next". Landsat 9 has a five-year design life.
  - Bears on us: context and a developing concern. A US optical continuity gap would hit the same places that cloud already blinds, which is worth watching in the ledger.
  - Label: confirmed

- **Marsocci, V. et al. (2025). PANGAEA: A Global and Inclusive Benchmark for Geospatial Foundation Models.** arXiv:2412.04204v2. https://arxiv.org/html/2412.04204v2 (opened 2026-12-17; full text via summariser)
  - Found: Citing a survey of EO datasets, "Africa (5%), South America (4%), and Australia (1%) are significantly underrepresented", against Europe at 21% and North America at 18%.
  - Bears on us: context. Bias in labelled datasets compounds bias in acquisition. This is relevant if our tools use pretrained models (geolocate's CLIP).
  - Label: likely (figure cited second-hand)

## Where our results sit against this literature

- **Already known, qualitatively:** Europe came first in the one-satellite years. ESA said so itself in 2022: every 1A pass over Europe was already in the plan, and changes were made "outside Europe" (Potin 2022). The written priority order (HLOP 2021) puts Copernicus services and participating states first. Our "every Copernicus country stayed at 0% dark" is consistent with the documents, not a surprise.
- **Mechanism made explicit:** The HLOP says global 12-day land mapping was achieved "with a combined use of S1A and S1B". So losing 1B meant losing guaranteed global land mapping. Our ~28% of 139 countries' land / about a quarter of world land under 3 looks a quarter measures how large that loss was in practice.
- **Likely new (not found in my search):** a published number for the share of world land or of countries that lost Sentinel-1 coverage in 2022–25. Wagner et al. give regional revisit ranges and a 104-flood count. Jung gives port panels. Agram (blog) gives a qualitative map of what 1C filled. Nobody I found reports a country-by-quarter dark share, so there is no independent number to agree or disagree with ~28% / ~a quarter.
- **Independent agreement on Russia:** Jung (2026) finds Russian port coverage fell from 0.867 to 0.675 after Dec 2021, concentrated in the Arctic, while US and European panels did not fall. This agrees in direction with our "Russia ~4/5 dark". The methods differ (ports vs land squares), so the magnitudes are not comparable.
- **Possible disagreement on Africa (to check):** In Wagner et al., none of 20 African test floods lacked Sentinel-1 data, against 2–3 no-data cases in Asia, the Americas and Oceania. We find Sudan, Chad, southern Libya and South Sudan dark. Their African floods were likely outside these areas. Direction 2 would test this at scale rather than leaving it to sample choice.
- **Tension on faults:** ESA says it added tectonic and volcanic coverage outside Europe and guaranteed 12-day looks at priority volcanoes (Potin 2022). Biggs (2026) shows one priority volcano kept 12-day sampling in a degraded mode. Our "faults not prioritised over cities" may hold for broad fault belts but not for named priority targets. Comparing against ESA's plan KMLs would resolve this.
- **Contrast with commercial:** Musienko et al. (2025) report commercial very-high-resolution imagery of Khartoum spiked in 2023, while free Sentinel-1 took zero images of Khartoum in 2023–24 (our two-archive result). Free and paid coverage moved in opposite directions over the same crisis. Likely new as a paired measurement.
- **Optical blind spots known:** Tropical cloud blindness (Zhou et al. 2025; Sudmanns et al. 2019) is well established. Our Guyana/Venezuela/Colombia blind shares are consistent with it. What is new is our pairing with the radar gap: radar went dark in the Sahel, where optical was clear, while optical stayed blind in northern South America, where radar was mostly kept.
- **Prior art for ledgers exists but is narrower:** CEOS GFOI country reports (forest countries, scene lists, not updated for 1C/1D as far as the page shows), ASF monthly heat maps (no per-country numbers), and the Lewińska et al. 2024 optical usable-observation grid (to 2023, no radar). None joins coverage to people or to conflict deaths.
- **Restriction channels shifted:** NOAA removed most formal license conditions in 2023 (fewer than 1% of the surface restricted for some modes), but the 2026 Iran withhold came through a government request and backdated "managed distribution". access_ledger should record the channel of each restriction (license condition, request, voluntary), not only its area.

## Active now (2025–2026)

- **Constellation handover (ESA, Apr–Jun 2026):** 1D operational 17 Apr 2026, 1C paused 9–23 Jun, 1A ended 29 Jun 2026, and the 6-day pattern shifted by a day. Distinct niche for us: a public, per-country "handover ledger" checking whether any country lost looks during the switch. Nobody publishes this.
- **NISAR releases (ASF, Jul–Nov 2026; 2027 reprocessing):** PROVISIONAL and then VALIDATED products, a known 27 Jul–10 Aug 2026 gap, and urgent-response products limited to 33 requesters. Niche: an L-band coverage ledger by processing version, and a check of whether conflict areas ever trigger urgent-response products (they are hazard-triggered).
- **Flood-service evaluation (Wagner et al., RSE 2025/26):** the GFM team is publicly working on observability limits. Niche: an event-level "was there any look within N days" test for every flood in a public catalogue, split by region, extending their 104-event sample.
- **Commercial withholds (Planet, Mar–Apr 2026):** escalating delays, then an indefinite withhold. Niche: our access_ledger already tests whether free archives kept covering. Adding the restriction channel is new.
- **Coverage-inequity research in social computing (Musienko et al., ICWSM 2025):** commercial archive Gini by HDI. Niche: the same inequity metrics applied to free archives (Sentinel-1, Sentinel-2, NISAR) per quarter. They explicitly did not study Sentinel or Landsat.
- **US continuity politics (CRS 2025; Mellor 2025):** Landsat Next restructuring and SERVIR's reported shutdown. Niche: a "what if Landsat stops" scenario ledger built from real archive counts, showing which countries depend most on Landsat for clear looks.

## Candidate directions (new or deeper)

- **1. Plan versus archive: was the 2022–25 radar dark chosen or lost?**
  - Question: For each country-quarter in 2022Q1–2025Q1, how much of gapwatch's dark land was never in ESA's published acquisition plan, and how much was planned but missing from both archives?
  - Why it matters: It turns "Europe came first" from an inference into a measured decision. It also tests the fault-zone tension with ESA's own priority targets.
  - Data: ESA Sentinel-1 acquisition-plan KML archive back to April 2015 (https://sentinels.copernicus.eu/copernicus/sentinel-1/acquisition-plans, **200 at 2026-12-17T20:59Z**) and Microsoft Planetary Computer Sentinel-1 GRD STAC (https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-grd, **200 at 2026-12-17T20:59Z**). The ASF search API (api.daac.asf.alaska.edu) was **blocked here (proxy 403 at 2026-12-17T20:59Z)**, so the second archive needs a run where ASF is allowed.
  - Pre-registerable test:
    - H1: at least 80% of dark land-quarters outside Europe had fewer than 3 planned IW data-takes (that is, the darkness was planned).
    - Measure: planned looks per gapwatch square per quarter, minus archived looks.
    - Threshold: planned-but-missing below 20% of dark area supports H1.
    - Control: EU squares, where planned and archived looks should match within 5%.
    - Secondary: planned looks in USGS fault-zone squares versus city squares outside Europe, using the same test gapwatch used.
  - Reuses: gapwatch's grid, country assignment and darkness threshold.
  - Safety notes: aggregate counts only. Plan files are public and describe satellite swaths, not ground targets.
  - Novelty: likely new. ESA publishes maps and plans but no plan-versus-archive country ledger.

- **2. Flood observability at scale: which floods had any free radar look?**
  - Question: Across all floods in a public catalogue for 2021–2026, what share had at least one Sentinel-1 IW look within 3 and within 6 days of onset, by region and by quarter?
  - Why it matters: It replicates and extends Wagner et al.'s 104-event count (10 with no data) and checks their Africa result against our dark Sahel.
  - Data: GDACS flood event list (https://www.gdacs.org/gdacsapi/..., **timed out at 2026-12-17T21:00Z**, so it may only be slow) and the Planetary Computer Sentinel-1 STAC (200). ReliefWeb disasters API was **blocked here (proxy 403 at 2026-12-17T21:00Z)**.
  - Pre-registerable test:
    - H: the share of floods with no look within 6 days is at least 3 times higher in gapwatch-dark countries than in EU countries in 2022–24, and the ratio falls below 1.5 after 2025Q2.
    - Measure: event-level look or no-look within 3 and 6 days.
    - Control: the same events, counting optical Sentinel-2 looks (expected to be cloud-limited, not plan-limited).
    - Placebo: 2019–2021, when two satellites were operating.
  - Reuses: gapwatch's STAC query code, and the event-overlay pattern of the conflict-exposure analysis.
  - Safety notes: natural hazards, aggregate.
  - Novelty: partial prior art (Wagner et al. 2025, 104 events). The catalogue-wide, by-country version is likely new.

- **3. Free versus open-commercial: did open commercial releases go where free radar went dark?**
  - Question: When Maxar (open data programme) and Umbra (open SAR) released imagery for free, were the events in places that Sentinel-1 covered well or in its dark places?
  - Why it matters: It tests whether the free commercial "goodwill" layer compensates for the public-archive gap or duplicates it. It pairs with the Musienko-style finding for Khartoum.
  - Data: Maxar Open Data event catalogue (https://maxar-opendata.s3.amazonaws.com/events/catalog.json, **200 at 2026-12-17T21:01Z**), Umbra open data catalogue (https://umbra-open-data-catalog.s3.amazonaws.com/index.html, **200 at 2026-12-17T21:01Z**), and the gapwatch ledger.
  - Pre-registerable test:
    - H: the share of open-commercial event footprints that fall in gapwatch-dark squares is no greater than the dark share of all land (no compensation).
    - Measure: area-weighted share of footprints in dark versus covered squares, per quarter.
    - Threshold: a ratio above 1.5 counts as compensation.
    - Control: events in 2019–2021.
  - Reuses: gapwatch and the access_ledger schema.
  - Safety notes: catalogue footprints only; no image analysis of sensitive sites. Report aggregates, not event-level target lists in conflict zones.
  - Novelty: likely new. Musienko et al. studied paid archives, not open releases, and not against a free-archive gap.

- **4. Handover and version ledger for 2026: Sentinel-1 1A to 1D, and NISAR processing versions.**
  - Question: Did any country lose looks during the Sentinel-1 handover (17 Apr–29 Jun 2026, including the 1C pause on 9–23 Jun)? And do NISAR coverage shares change between PROVISIONAL and VALIDATED products, and across the 27 Jul–10 Aug 2026 gap?
  - Why it matters: Our 2026 "~0 dark" and "NISAR covered all 36 crisis countries" results sit on top of these events and need to be robust to them.
  - Data: Planetary Computer Sentinel-1 STAC (200). The NISAR route via CMR (cmr.earthdata.nasa.gov) was **blocked here (proxy 403 at 2026-12-17T21:00Z)**, and ASF was blocked too. It needs a run where the owner has allowed them; Earthdata login may be needed for downloads but not for searching metadata.
  - Pre-registerable test:
    - H: the dark share in 2026Q2 stays within 1 percentage point of 2026Q1 for every country.
    - Measure: per-country look counts by fortnight.
    - Control: the same fortnights in 2019.
    - For NISAR: coverage computed by product version should agree within 2%, or we report version-specific numbers.
  - Reuses: gapwatch's quarterly job, changed to fortnightly bins.
  - Safety notes: aggregate.
  - Novelty: likely new.

- **5. Rapid-mapping equity for conflict-affected disasters (blocked here; needs hosts allowed).**
  - Question: Among natural disasters of similar size, are countries in active conflict less likely to receive a Copernicus EMS or Charter activation?
  - Why it matters: It extends Voigt et al. (2016), who covered natural hazards and Asia/Europe concentration, to conflict-affected countries. Charter activations require a national authority to ask.
  - Data:
    - Copernicus EMS activations (https://mapping.emergency.copernicus.eu/activations/): **proxy 403 at 2026-12-17T20:59Z**.
    - Disasters Charter activations (https://disasterscharter.org/web/guest/activations): **proxy 403 at 2026-12-17T20:59Z**.
    - UCDP (allowed earlier by the owner) for conflict status.
    - GDACS for disaster size (timed out at 2026-12-17T21:00Z).
  - Pre-registerable test:
    - H: activation rate per GDACS orange or red event is at least 30% lower in countries with 25 or more UCDP deaths that year, controlling for event type and continent.
    - Placebo: the same countries in years with no conflict.
  - Reuses: the climate_extremism treated/control framing and the UCDP loaders.
  - Safety notes: aggregate.
  - Novelty: likely new for conflict status. Activation lists exist, but no equity test was found.

## Seen, not read

- ESA, Mission ends for Copernicus Sentinel-1B satellite https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Mission_ends_for_Copernicus_Sentinel-1B_satellite (no claim rests on it)
- Sentinel-1 Mission Status Reports 389–406 (Jan–May 2022) https://sentinels.copernicus.eu/documents/247904/4742744/Sentinel-1-Mission_Status_Report_402-Period-12-25_Apr_2022.pdf (no claim rests on it)
- Sentinel-1 mission status and evolution, S1 NG (LTC 2022) https://eo4society.esa.int/training_uploads/LTC2022/1_Monday/MissionStatus/Sentinel-1_mission_status_and_evolution-S1-NG.pdf (no claim rests on it)
- FRINGE 2026 abstract ID 537 https://fringe2026.esa.int/iframe-agenda/files/ID_537.pdf (fetch failed; no claim rests on it)
- Tarpanelli et al. (2022) on the share of European floods observable by Sentinel-1 (cited inside Wagner et al.; not opened)
- Global Flood Monitoring 2023 quality report https://civil-protection-knowledge-network.europa.eu/system/files/2024-12/global-flood-monitoring-annual-product-and-service-quality-assessment-report-2023.pdf (opened. It mentions an exclusion mask for areas with "low coverage (i.e. low revisit frequency)" but names no regions, so no claim rests on it.)
- Strozzi et al. (2026), NHESS 26:2579, L-band rock-slope InSAR https://nhess.copernicus.org/articles/26/2579/2026/nhess-26-2579-2026.pdf (opened; it does not discuss the 1B loss)
- Franch-Pardo et al. (2025), European Journal of Geography 16(2), Valencia floods https://eurogeojournal.eu/index.php/egj/article/download/897/445 (opened. It reports 146 European Charter activations; not used.)
- WUR RADD alert page https://www.wur.nl/en/research/products-services/radd-forest-disturbance-alert (no claim rests on it)
- CBS / Bloomberg / Spokesman coverage of 2026 Middle East imagery restrictions (Bloomberg graphic already cited in the repo; no new claim rests on the others)

## Reachability log

| UTC time | URL | result |
|---|---|---|
| 2026-12-17T20:59Z | https://api.daac.asf.alaska.edu/services/search/param?platform=SENTINEL-1&maxResults=1&output=json | blocked (proxy CONNECT 403) |
| 2026-12-17T20:59Z | https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-grd | 200 |
| 2026-12-17T20:59Z | https://mapping.emergency.copernicus.eu/activations/ | blocked (proxy CONNECT 403) |
| 2026-12-17T20:59Z | https://disasterscharter.org/web/guest/activations | blocked (proxy CONNECT 403) |
| 2026-12-17T20:59Z | https://sentinels.copernicus.eu/copernicus/sentinel-1/acquisition-plans | 200 |
| 2026-12-17T21:00Z | https://catalogue.dataspace.copernicus.eu/stac/collections/SENTINEL-1 | blocked (proxy CONNECT 403) |
| 2026-12-17T21:00Z | https://ceos.org/ourwork/virtual-constellations/lsi/sdcg/country-reports | blocked (proxy CONNECT 403) from curl (the page was readable via WebFetch) |
| 2026-12-17T21:00Z | https://cmr.earthdata.nasa.gov/search/collections.json?short_name=NISAR_L2_GCOV_BETA_V1 | blocked (proxy CONNECT 403) |
| 2026-12-17T21:00Z | https://datadryad.org/ | blocked (proxy CONNECT 403) |
| 2026-12-17T21:00Z | https://www.gdacs.org/gdacsapi/api/events/geteventlist/SEARCH?eventlist=FL | timeout (20 s, no bytes) |
| 2026-12-17T21:00Z | https://api.reliefweb.int/v1/disasters?appname=test&limit=1 | blocked (proxy CONNECT 403) |
| 2026-12-17T21:01Z | https://umbra-open-data-catalog.s3.amazonaws.com/index.html | 200 |
| 2026-12-17T21:01Z | https://maxar-opendata.s3.amazonaws.com/events/catalog.json | 200 |
| 2026-12-17T21:01Z | https://www.globalfloods.eu/ | blocked (proxy CONNECT 403) |
| 2026-12-17T20:59Z | https://Sentinels.copernicus.eu/documents/247904/685154/Sentinel+HLOP+-+Issue+3.1+-+16+Dec+2021.pdf | 200 (PDF downloaded) |
