# Khthon and active open-source investigation work (2025-2026)

All pages below were opened in this session on 2026-12-17 (WebFetch), unless marked otherwise.
Where a WebFetch summary gave a number, it is reported "as read from the page".

## Khthon's work

Khthon describes itself as "An OSINT and SATINT-based humanitarian NGO locating, analysing, and
reporting mass graves and war crimes in hidden conflicts around the world." (home page). It was formed
in 2022. Sam McKnight is listed as Founder & Director, and the effort has "over 100 contributors"
(about page). The pages read give no registration country or funders. Donations pay for
"infrastructure, data access costs, and field verification work". Open roles include Imagery
Analyst, GIS Specialist and Software / ML Engineer. Khthon has a sister initiative, KALOS (survivor
rehabilitation, Syria).

Methods (methodology page): the primary source for site detail is commercial imagery. That means
Maxar WorldView-2/-3 and GeoEye-1 at 30-50 cm, plus Planet PlanetScope and SkySat. Free Sentinel-1,
Sentinel-2, MODIS and Landsat are used for change detection and baselines. Other inputs are
OpenAerialMap, historical Google Earth/Bing, social media, Wayback, court records and testimony.
Detection uses soil disturbance and NDVI, "SAR coherence analysis" for subsurface disturbance, and
trench geometry. Screening runs at 30-day intervals and active monitoring is daily.

Khthon is building an ML screener, the "Mass Grave Detector" (MGD). It uses a ResNet-152 trained on
FMoW, random forests on Khthon's internal grave data, and CNN change features. The page calls it "a
screening and prioritisation tool, not a determination system". It states: "We do not use synthetic
or simulated data as a substitute for real labelled examples." Khthon plans to publish precision,
recall and F1. Its verification rules are: two independent sources, siloed analysis, at least one
non-AI corroborating stream for any MGD output, and external review. Its confidence levels are
Confirmed, Probable, Possible and Unverified. Its evidence chain uses SHA-256 hashes and UTC
timestamps. The page does not mention the Berkeley Protocol.

| Date (pub.) | Title | Topic | Sensors / data (as stated) | Method (as stated) | Link opened |
|---|---|---|---|---|---|
| 13 Dec 2026 | Suakin: How a Livestock Quarantine Became Sudan's Viral Mass Grave (Substack, "Conflict in Focus") | Debunk of viral Nov 2025 "trucks of bodies" claim, Red Sea State, Sudan | Google Earth image 8 Apr 2025; Google Maps labels; 1984 AfDB quarantine spec | Geolocation, feature matching against a quarantine-facility checklist, claim-spread review. Finding: "The dark masses that viral captions identified as bodies are, on closer inspection, herds." | https://projectkhthon.substack.com/p/suakin-how-a-livestock-quarantine |
| Oct 2026 (report page); "APR 2026" on Sudan index | Unidentified Grave Sites in Mellit | Suspected unmarked graves, North Darfur, Oct 2013-Mar 2014 | "satellite imagery" (no provider stated on page) | Time series of a growing burial ground; language provisional ("possible", "suspected") | https://khthon.org/reports/mellit |
| 26 Sep 2026 (page metadata); 28 Apr 2026 on Afghanistan index | Jabul Saraj Grave Investigation (ongoing) | Reported burial of about 300 young people, Parwan, Sept 2021 | Not stated on page; witness accounts; quarry pits filled 2019-2021 | "Khthon has narrowed the reported site to two areas of interest." | https://khthon.org/reports/jabul-saraj |
| 14 Sep (year not shown; listed Sep 2026 on home) | The Lives of Others: Georgia's Democratic Unraveling ("Letters from the Ground") | Democratic backsliding, Georgia | Field writing | Not a remote-sensing piece | https://projectkhthon.substack.com/archive |
| 19 Jul 2026 | Inside Sozang: Collective Punishment in Myanmar's Chin State | Field report, Chin State | Testimony; site "pending confirmation" | "Testimony First, Imagery Second" (Myanmar page) | https://projectkhthon.substack.com/archive ; https://khthon.org/research/myanmar |
| 16 Jul 2026 | Rubaya Coltan Nexus: M23 Resource Extraction and the Rwandan Supply Chain | Mine control, North Kivu | No sensors named on page; cites UN Group of Experts | Not described on page | https://khthon.org/research/democratic-republic-of-the-congo/rubaya-coltan-nexus-m23-resource-extraction-and-the-rwandan-supply-chain/ |
| 16 Jul 2026 | Unburied: The Rubona Hill and Birambizo Pattern | Body-disposal pattern, Rutshuru, DRC, 1996-present | Page-level: SATINT/SOCMINT/HUMINT | "time-series analysis to detect when new trenches are cut and expanded" (DRC page) | https://khthon.org/research/democratic-republic-of-the-congo |
| 12 Jun 2026 | Zapopan Mass Graves / CJNG | Three grave sites, Jalisco | Ground footage, street photos, Jalisco power-line data | Photo/video geolocation; "Khthon geolocated all three sites, whose exact locations had not been disclosed" | https://khthon.org/research/mexico |
| 4 May 2026 | Sheberghan: Monitoring Evidence of Potential Mass Graves | Near Dasht-i-Leili, Jowzjan | Satellite imagery | Anomaly monitoring; trenches dug and filled in 2022 | https://khthon.org/research/afghanistan |
| Feb 2026 | Mass Grave La Calera, Irapuato | Concealed grave, Guanajuato | Satellite imagery (unspecified) | Structural matching on historical and current imagery | https://khthon.org/research/mexico |
| Jan 2026 | Sudan Cultural Genocide, Part 2 | Heritage sites, Khartoum, Omdurman, El Fasher | Not stated | Not stated | https://khthon.org/research/sudan |
| 15-20 Dec 2025 | DRC set: Kishishe, Siege of Goma (camp growth), Djugu, Ndosho hospital, Bukombo (two), etc. | M23 and militia violence, North Kivu and Ituri | Page-level SATINT/SOCMINT/HUMINT | Trench time series; "Straight-line cuts near military posts or mining concessions suggest machine-dug pits visible through canopy gaps." | https://khthon.org/research/democratic-republic-of-the-congo |
| 15 Dec 2025 | Zamzam and Abu Shouk Refugee Camp Massacres | Cemetery growth after attacks, El Fasher, Apr 2024-Apr 2025 | "Satellite imagery shows cemeteries around both camps expanding by hundreds of new burial mounds." | Cemetery-expansion monitoring (report page itself returned client error) | https://khthon.org/research/sudan |
| Nov 2025 / 6 Oct 2025 | Forced Recruitment: Rancho La Vega; Extermination Camp: Rancho Izaguirre | CJNG compounds, Jalisco | Multi-date satellite imagery, drone and street imagery | Structural matching; "time-series smoke and burn detection" | https://khthon.org/research/mexico |
| TBC (pending) | Satellite Analysis: FIRMS NASA Fire Maps and Village Burnings | How reliably FIRMS caught reported burnings, Darfur, Khartoum and Gezira, May-Jun 2024 | NASA FIRMS against seven reported attacks | Per index: FIRMS "picks up fires at five locations but misses or lags others" (report page returned client error) | https://khthon.org/research/sudan |
| TBC | Misteriha attack (Feb 2026); Bara and Umm Sayalla front-line analysis (Jul 2026) | North Darfur and North Kordofan | Sudan Doctors Network casualty figures; otherwise not stated | Conflict analysis | https://khthon.org/research/sudan |
| 26 Jul 2025 (bulk) | Ukraine set (Bucha, Izium, Manhush, Kherson, Bakhmut, Chechnya comparative) | Graves tied to occupation | Maxar and Planet mentioned in narrative | Time series; "mechanized excavation consistent with the Russian burial signature" | https://khthon.org/research/ukraine |
| 26 Jul 2025 (bulk) | Mali set (Moura, Ogossagou, Gao/JNIM, Sobane Da, Dioura, Timbuktu) | Massacre and burial sites 2012-2023 | Map mode "SAR / SOCMINT" | Pre/post imagery for fresh pits plus witness triangulation | https://khthon.org/research/mali |
| 26 Jul 2025 (bulk) | Syria set (Saydnaya, Raqqa, Deir ez-Zor, Damascus, Aleppo, Homs) | Detention and battlefield burials 2011-2020 | Page-level SATINT/SOCMINT/HUMINT | "time-series satellite analysis" fused with SOCMINT/HUMINT | https://khthon.org/research/syria |
| Pending | Myanmar: Inn Din, Kani, Let Yet Kone | Massacre graves 2017-2022 | SAR / HUMINT (map mode) | Testimony first; shallow graves "are rapidly reclaimed by vegetation" | https://khthon.org/research/myanmar |
| Ongoing | Haiti country overview | Gang massacres, concealed bodies | SOCMINT, HUMINT; imagery for terrain | "Our methodology depends heavily on SOCMINT and HUMINT." | https://khthon.org/research/haiti |

Country index (https://khthon.org/research): Colombia, El Salvador, Guatemala, Haiti, Mexico, United
States (Hart Island), Myanmar, Pakistan, Ireland, Russia, Ukraine, Afghanistan, Iraq, Libya, Syria,
Ethiopia, Mali, Nigeria, Sudan, DR Congo, Kenya and Egypt. One further country page was not opened
(excluded topic).

What this means for us: Khthon is site-first. It works from a reported grave or atrocity, uses
commercial sub-metre imagery plus testimony, and produces a case file. It does not publish detection
rates, coverage denominators or null results yet. The exceptions are a pending seven-attack FIRMS
check and a promised MGD precision/recall. Its 2026 work adds debunking (Suakin), Mexico cartel
graves (geolocation from ground footage) and DRC resource conflict.

## Reading list

### Sudan: confirmed-harm sets and free-data indicators used by peers
- **Yale Humanitarian Research Lab with NASA Harvest (2026). Special Report: Rapid Support Forces intentionally targeted agricultural communities to starve people in El-Fasher.** Yale School of Public Health, 10 Mar 2026. https://ysph.yale.edu/hrl/news-article/hrl-report-rsf-intentionally-targeted-agricultural-communities-el-fasher/ (opened 2026-12-17; page)
  - Found: As read from the page, 41 agricultural communities were depopulated or razed, and at least 28 were depopulated after arson between 31 Mar and 12 Jun 2024. Ten were razed more than once. (Checked against the report PDF 17 Dec: it says all 41 were razed in that window and 28 show no pattern of life afterwards.) Quote: "The Yale HRL remotely monitored communities around El-Fasher for months following RSF attacks." Providers and resolution are not named on the page.
  - Bears on us: context and method to reuse. This is very likely the published source of the 41-village North Darfur set that sudan_radar tested (Sentinel-1 AUC 0.21). Our null result is a statement about free radar against this exact Yale set. Yale's "no planting activity" finding also bears on planted_area.
  - Label: confirmed (that the report exists and gives these counts); likely (that it is our set's source; check the repo's citation).
- **Yale HRL (2026), reported by Dabanga/AllAfrica. El Fasher one year after the RSF takeover.** AllAfrica, 29 Oct 2026. https://allafrica.com/stories/202610300072.html (opened 2026-12-17; page, secondary report)
  - Found: Yale used Copernicus Sentinel-2 NDVI for Jan-Mar 2026 against a 2019-2023 average. As read: vegetation rose 9.02% citywide, read as a sign daily life had stopped. Eight of nine markets were inactive, none of 19 health facilities was operating normally, and a 75 km trench and berm surrounded the city. Quote: "The siege lasted about 20 months."
  - Bears on us: opens a gap. A peer is using free Sentinel-2 NDVI rise as an abandonment indicator. Nobody has published a rainfall-controlled or placebo test of that indicator. climate_extremism already holds PERSIANN/CHIRPS/CMORPH for such a test (Direction 4).
  - Label: likely (secondary report of the Yale document)
- **Yale HRL (2025), reported by Al Jazeera. RSF body disposal in El-Fasher, 26 Oct-28 Nov 2025.** Al Jazeera, 16 Dec 2025. https://www.aljazeera.com/news/2025/12/16/yale-report-unveils-rsf-attempt-to-cover-up-sudan-atrocities-mass-burials (opened 2026-12-17; page, secondary report)
  - Found: As read, 72% of observed clusters of objects consistent with remains had shrunk by 28 Nov and 38% were no longer visible. The report also found "at least 20 instances of burning objects and 8 instances of disturbed earth". Imagery providers are not named in the article.
  - Bears on us: context. Disposal is a fast process (weeks), so revisit frequency matters, and Direction 2's denominator applies.
  - Label: likely
- **Centre for Information Resilience, Sudan Witness (2026). "No supplies will ever reach you": How siege and starvation became methods of war in Sudan.** 10 Dec 2026. https://www.info-res.org/sudan-witness/articles/siege-and-starvation-in-sudan/ (opened 2026-12-17; page)
  - Found: As read, CIR documented 94 attacks on critical infrastructure in El Fasher during the siege and 27 RSF drone strikes on infrastructure in El Obeid. It used Vantor, Planet and Google Earth/Airbus imagery plus geolocated video. Quote: "Both parties are implicated."
  - Bears on us: context and opens a gap. CIR relies on commercial imagery. Which of these infrastructure events free 10 m optical data could also have shown is unmeasured.
  - Label: confirmed
- **Sudan Witness article index (CIR).** https://www.info-res.org/sudan-witness/articles/ (opened 2026-12-17; page)
  - Found: 2025-26 items include Kordofan RSF activity (4 Feb 2026), the North Kordofan front and El Obeid drone strikes (15 Oct 2026), and an RSF camp in Libya (31 Jul 2025). Sudan Witness runs a Fire map with its own methodology page. That page's body did not load for me, so how its fire records are built is unread.
  - Bears on us: method to reuse. A Sudan Witness fire-damage record is a second confirmed set for the fire-satellite test, if its methodology shows it was not built from FIRMS alone.
  - Label: confirmed
- **Hu, J. (2026). Beyond the Visible Spectrum: Radar, Optical and Night-Light Satellite Monitoring of Wartime Khartoum.** Purdue Polytechnic Graduate Student Symposium (poster), DOI 10.5703/1288284318753. https://docs.lib.purdue.edu/purduepolygradsymposium/2026fall/presentations/1 (opened 2026-12-17; abstract)
  - Found: "Radar was limited by a gap of more than two years in image coverage". Night-time lights (VIIRS) were the only source passing a placebo-tested signal standard: "city-wide brightness fell by about two-thirds and stayed low for more than two years". Two event datasets "agreed on timing but differed widely in volume".
  - Bears on us: confirms gapwatch's Khartoum finding (zero free Sentinel-1 images in 2023-24) independently. It also uses the same pre-registration style as ours (own-variability baseline, placebo). Our Khartoum observation is therefore not new on its own. What is likely new is our global, per-country denominator.
  - Label: confirmed (abstract)
- **(Authors not shown on the page as read) (2025). Unsupervised VAE change detection of fire-affected areas in Sudan from Planet 3 m imagery.** arXiv 2512.07925. https://arxiv.org/abs/2512.07925 (opened 2026-12-17; abstract)
  - Found: Burn scars "can be detected within approximately 24 to 30 hours under favorable observational conditions". The VAE beat CVA and IR-MAD on recall and F1 across five Sudanese cases. 8-band inputs "yield only marginal performance gains".
  - Bears on us: method to reuse and context. It is a commercial-imagery burn detector. Our VIIRS result (56-57% of 55 villages within 1 km) is the free-data counterpart. A head-to-head is not possible here (Planet is not free).
  - Label: confirmed (abstract)
- **Conflict Ecology (Van Den Hoek), interviewed by MERIP (2026). Mapping Destruction.** MERIP, Feb 2026. https://merip.org/2026/02/mapping-destruction-a-conversation-with-jamon-van-den-hoek-of-conflict-ecology/ (opened 2026-12-17; page; only the Sudan and method parts used)
  - Found: When the lab turned to Khartoum, it found almost no pre-war imagery from its usual free source and fell back on commercial radar. Quote: "These restrictions limit not just academics like us but actual real-time humanitarian decision-making." Damage percentages depend on the reference building count.
  - Bears on us: confirms gapwatch qualitatively and supports a denominator audit (reference footprints change damage shares).
  - Label: confirmed

### Fire records and verification circularity (other theatres)
- **Khthon. Sudan research index.** https://khthon.org/research/sudan (opened 2026-12-23; page. First read 17 December for the table above, but not logged as an entry until this day)
  - Found: a fire-mapping study of May and June 2024, still listed without a date, checks seven reported attacks against NASA's fire record. Quote: "FIRMS picks up fires at five locations but misses or lags others". The study's own page did not open on 17 December.
  - Bears on us: context. A peer counts what the fire record caught among reported attacks; it shows no comparison places, which our Sudan fire test has.
  - Label: confirmed (that the index says this)
- **CIR Myanmar Witness (2023). Villages burn in Sagaing.** 29 May 2023. https://www.info-res.org/myanmar-witness/reports/villages-burn-in-sagaing/ (opened 2026-12-17; page; older, kept for method)
  - Found: Of 8 reported burnings, 6 were verified to some degree. "Fires in Inn Sa and Ta Pa Yin Kwe villages were verified using FIRMS, Sentinel and UGC." One village was verified by FIRMS plus Sentinel only.
  - Bears on us: confirms the circularity caveat on our VIIRS result. Peer "confirmed burned" sets are partly built with FIRMS, so FIRMS detection rates on them are inflated (Direction 1).
  - Label: confirmed
- **CIR Myanmar Witness (2025). How four years of war reduced Myanmar cities and towns to rubble.** 31 Mar 2025. https://www.info-res.org/articles/how-four-years-of-war-reduced-myanmar-cities-and-towns-to-rubble/ (opened 2026-12-17; page)
  - Found: CIR used Planet, Google Earth/Airbus, Sentinel-2 and NASA FIRMS, and mapped nine towns. As read, it cites Data for Myanmar: over 95,400 homes destroyed by arson May 2021-June 2024, more than 70% in Sagaing. Radar is not mentioned.
  - Bears on us: opens a gap. A large non-Sudan arson record exists, a candidate confirmed set for testing fire satellites outside Sudan. Its independence from FIRMS needs checking.
  - Label: confirmed (that CIR reports these figures)

### Tools and capability benchmarks (Bellingcat 2026)
- **Postma, F. and Ramalho, M. (2026). Can LLMs Supercharge Geolocations? Our Tests Show Big Improvements But Humans Remain Key.** Bellingcat, 22 Oct 2026. https://www.bellingcat.com/resources/2026/10/22/can-llms-supercharge-geolocations-our-tests-show-big-improvements-but-humans-remain-key/ (opened 2026-12-17; full text)
  - Found: The test used 52 unpublished, landmark-free photos. As read, several models put at least 10 of 52 within 1 km, and the top performers put over 50% within 25 km. Quote: "Invariably, even the best models, with the best tools, can confidently claim a wrong position."
  - Bears on us: we are behind on capability. Our geolocate result (open CLIP 4.5% within 10 candidate sites, on 527 Ukraine conflict items) measures something different, an open-model clue reader with an Overture search, on real conflict footage. It is not competitive with frontier LLM geolocation. Our distinct value is the published denominator and the open-only constraint, not accuracy.
  - Label: confirmed
- **Williams, L. (2026). Using Bellingcat's New Open Source Tool to Explore Historical and Spatial Flight Data (Turnstone).** Bellingcat, 5 Mar 2026. https://www.bellingcat.com/resources/2026/03/05/turnstone-flight-tracking-tool/ (opened 2026-12-17; full text)
  - Found: Turnstone aggregates adsb.lol history (code: github.com/bellingcat/adsb-history). Limits: "ADS-B data is also limited by where ground antennas are available to receive radio signals from aircraft" (quote corrected 23 Dec), MLAT jumps, and military aircraft may not transmit. GPS jamming is not discussed.
  - Bears on us: overlap on data source (adsb.lol, as adsb_ledger uses). Distinct: our ledger measures where that archive can judge GPS interference at all (7-15% of crisis-country flown land vs 84-93% in Europe). Turnstone is an exploration tool, not a coverage audit.
  - Label: confirmed
- **Godin, J. (2026). When Satellite Imagery Goes Dark: New Tool Shows Damage in Iran and the Gulf.** Bellingcat, 7 Apr 2026. https://www.bellingcat.com/resources/2026/04/07/tool-damage-assessment-destruction-sentinel-satellite-imagery-iran-us-gulf/ (opened 2026-12-17; full text; only the tool method used here)
  - Found: The tool runs Ballinger's Pixel-Wise T-Test on Sentinel-1. As read, it reports building-level AUC 0.87 against over two million UN-labelled footprints in 30 cities. Data update "one or two times a week"; "it's not meant to be a representation of real-time damage to buildings." The article does not discuss missing acquisitions.
  - Bears on us: opens a gap. PWTT and similar free-radar damage tools assume Sentinel-1 acquisitions exist. Gapwatch shows where they did not (Sudan 2022-25). No damage tool we read reports its own coverage denominator.
  - Label: confirmed
- **Dietrich, O., Peters, T., Sainte Fare Garnot, V., Sticher, V., Ton-That Whelan, T., Schindler, K., Wegner, J. D. (2024/2025). An Open-Source Tool for Mapping War Destruction at Scale in Ukraine using Sentinel-1 Time Series.** arXiv 2406.02506v3. https://arxiv.org/abs/2406.02506 (opened 2026-12-17; abstract)
  - Found: An ML model on Sentinel-1 time series gives building-level damage estimates on Google Earth Engine. Quote: "To allow large-scale inference and ensure accessibility, we tie our method to run on Google Earth Engine." No accuracy numbers in the abstract.
  - Bears on us: method to reuse and context. It works in Ukraine because Ukraine was well covered (Kyiv 243 images in our count). Transfer to Sudan is limited by the gap.
  - Label: confirmed (abstract)
- **Ramalho, M. and Waters, N. (2026). How to Use AI to Help Find Civilian Harm.** Bellingcat, 25 Jun 2026. https://www.bellingcat.com/resources/2026/06/25/how-to-use-ai-to-help-find-civilian-harm-conflict-report-monitor-war-machine-learning-telegram/ (opened 2026-12-17; full text)
  - Found: XGBoost on 5,848 verified civilian-harm Telegram posts versus 48,545 negatives (Ukraine). Quote: "We recognise this model has much room for improvement and is a work in progress." Precision/recall are only in images.
  - Bears on us: context. A verified-harm set built from social media. It is not satellite work, but a possible confirmed set for testing free-sensor detection in Ukraine.
  - Label: confirmed
- **Bellingcat and Jeune Afrique (2026). Malian drone strikes and civilian deaths.** Bellingcat, 16 Sep 2026. https://www.bellingcat.com/news/2026/09/16/drone-strike-civilians-killed-aes-sahel-mali-russia-africa-corps-guilt-by-location-jeune-afrique/ (opened 2026-12-17; full text)
  - Found: More than a dozen strikes geolocated (Mar 2024-Jul 2025), checked with Google Earth and Vantor. Quote: "Yet many reported strikes have never been independently investigated."
  - Bears on us: context. The set is too small for a detection-rate test, but strikes "on vehicles or commercial activity" are unlikely to show in 375 m fire data. That would be a short pre-registered null if attempted.
  - Label: confirmed

### Commercial access restrictions (bears on access_ledger)
- **Zedek, D. (2026). Satellite companies restrict images (Iran war).** GIJN (from Storybench), 18 Mar 2026, editor's note 6 Apr. https://gijn.org/stories/satellite-companies-restrict-images-iran-war/ (opened 2026-12-17; page)
  - Found: Planet first held archive images two weeks, then withheld Middle East imagery indefinitely. Vantor "may apply enhanced access controls during geopolitical conflict". Quote: "The new policy amounts to a total block."
  - Bears on us: confirms access_ledger entries (Iran/Gulf 2026).
  - Label: confirmed
- **Pasternack, A. (2026). Blind Spots.** Columbia Journalism Review, 11 May 2026. https://www.cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php (opened 2026-12-17; page)
  - Found: The Planet hold went from 4 days (6 Mar) to 14 days (11 Mar) to indefinite (4 Apr). Investigators turned to Sentinel-1, -2 and -3, Meteosat, Worldview and Airbus resellers. Quote: "Open-source work is used to having to dip and weave around changes in access and changes in technology".
  - Bears on us: confirms and adds dated restriction steps for access_ledger. It also shows peers fell back on exactly the free archives gapwatch audits.
  - Label: confirmed

### Shadow fleets, maritime dark activity, GNSS interference
- **Brunila, M. (2026). "Flags of Deceit": Re-Flagging Trends among Sanctioned Ships in the Russian Shadow Fleet.** AGILE: GIScience Series 7, 2026 (peer reviewed). https://agile-giss.copernicus.org/articles/7/21/2026/agile-giss-7-21-2026.pdf (opened 2026-12-17; full text)
  - Found: Uses OpenSanctions maritime data (797 ships, snapshot 9 Feb 2026). Russia, Oman, Cameroon, Sierra Leone and Antigua are "sinks". Sanctioned ships average about 20.6 years old. Quote: "Often, these ships are not only older, but also using fraudulent identifying numbers." AIS was not used.
  - Bears on us: opens a gap. Nobody in this read links sanctioned-fleet lists to whether free radar actually imaged the routes (Direction 3).
  - Label: confirmed
- **KSE Institute (2026). Russian Shadow Fleet Tracker, July 2026.** https://sanctions.kse.ua/wp-content/uploads/2026/08/KSE_Russian_Shadow_Fleet_Tracker_Jul26.pdf (opened 2026-12-17; full text)
  - Found: As read, 325 tankers carried Russian oil in June 2026, 176 of them shadow fleet. Baltic ports shipped 2.4 mb/d with 118 tankers. Quote: "Tankers older than 15 years accounted for 94% of the shadow fleet." Data from Kpler; AIS gaps are not discussed.
  - Bears on us: context (scale of the Baltic flow for a coverage denominator).
  - Label: confirmed
- **SkyTruth (2025). New in Cerulean: Tracking Oil Pollution from Sanctioned Tankers.** 6 Oct 2025. https://skytruth.org/2025/10/new-in-cerulean-tracking-oil-pollution-from-sanctioned-tankers/ (opened 2026-12-17; page)
  - Found: Cerulean (Sentinel-1 slick detection) now tags vessels on TankerTrackers' blacklist. Quote: "To date, SkyTruth has identified over 30 sanctioned vessels associated with likely oil slicks worldwide."
  - Bears on us: method to reuse. Slick detections are only possible where Sentinel-1 imaged, so the count needs a coverage denominator.
  - Label: confirmed
- **ESA (2024), on Paolo, F., Kroodsma, D., Raynor, J. et al. Nature, DOI s41586-023-06825-8.** Sentinel-1 and AI reveal 75% of fishing vessels not tracked. https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Sentinel-1_and_AI_reveal_75_of_fishing_vessels_not_tracked (opened 2026-12-17; agency page; paper not read)
  - Found: Five years of Sentinel-1 (2017-2021) over coastal waters. Roughly three-quarters of industrial fishing vessels were not publicly tracked, and more than a quarter of transport and energy vessel activity was missing.
  - Bears on us: context. This is the classic free-radar dark-vessel result, limited to where Sentinel-1 imaged. The 2017-2021 window predates the Sentinel-1B failure, so the 2022-25 gap would have hit any rerun.
  - Label: likely (agency summary of a paper not opened)
- **EASA (2026). EASA updates Safety Information Bulletin on GNSS interference (SIB 2022-02R4).** 3 Jul 2026. https://www.easa.europa.eu/en/newsroom-and-events/news/easa-updates-safety-information-bulletin-gnss-interference (opened 2026-12-17; page)
  - Found: R4 adds pilot-ATC phraseology and training requirements. Affected regions are on a separate page "updated weekly". Quote: "The update follows analysis of recent jamming and spoofing related occurrences".
  - Bears on us: method to reuse. The weekly EASA region list is the reference adsb_ledger already ranks against. Archiving it weekly gives a dated reference series.
  - Label: confirmed
- **Spire (2025). GNSS interference report: Russia 2024/2025, Part 1: Kaliningrad and the Baltic Sea.** 27 Jun 2025. https://spire.com/blog/space-reconnaissance/gnss-interference-report-russia/ (opened 2026-12-17; page; commercial blog)
  - Found: Satellite ADS-B NIC/NACp percentiles (q05 vs q10) by hexagon over about 300 aircraft (14 Oct 2024). As read, 3 of 53 aircraft lost GNSS in the core zone. Argues that open maps show only full blackouts.
  - Bears on us: context and method. Percentile (tail) metrics instead of means could sharpen our low-NIC measure. Its emitter-localisation aim is outside our safety rules and is not pursued.
  - Label: likely (commercial, small sample)

### Coverage and data releases (2026)
- **ESA / Copernicus Data Space (2026). S1C/D final orbital configuration achieved.** 24 Jun 2026. https://dataspace.copernicus.eu/node/4010 (opened 2026-12-17; agency notice)
  - Found: As read, Sentinel-1C and -1D now fly the constellation and the "nominal six-day interferometric repeat cycle" is restored. Sentinel-1A operations ended 29 June, and the full observation scenario holds with "no reduction during eclipse seasons". Nothing is said about geographic coverage.
  - Bears on us: opens a gap. Gapwatch should re-run from 2026 Q3 to test whether Africa's land-imaging coverage came back to pre-2021 levels or stays below Europe (Direction 5).
  - Label: confirmed
- **NASA Earthdata (2026). NISAR L-Band Data Now Publicly Available.** 21 Jul 2026. https://www.earthdata.nasa.gov/data/alerts-outages/nisar-l-band-data-now-publicly-available (opened 2026-12-17; agency notice)
  - Found: Calibrated L-band products for acquisitions on or after 17 Jun 2026 are public via ASF. "The full science record is expected to be available by the end of 2026."
  - Bears on us: confirms gapwatch's NISAR coverage line and opens L-band tests on the Yale 41-village set once the earlier record lands.
  - Label: confirmed
- **Vantor (n.d., read 2026). Open Data Program.** https://vantor.com/company/open-data-program/ (opened 2026-12-17; page)
  - Found: Activates only for sudden-onset major disasters with FirstLook activated. Imagery is released under "a Creative Commons BY-NC 4.0 license".
  - Bears on us: context. Conflicts are not triggers, so the free sub-metre route does not reach the wars gapwatch tracks.
  - Label: confirmed

### Other active theatres
- **BINUH Human Rights Service (2026). Flash Report: Intensification of Gang Violence in the Plaine du Cul-de-Sac Area and Cité Soleil (March-July 2026).** UN, Aug 2026. https://binuh.unmissions.org/sites/default/files/2026-08/Flash%20Report%20-%20Intensification%20of%20Gang%20Violence%20in%20the%20Plaine%20du%20Cul-de-Sac%20Area%20and%20Cit%C3%A9%20Soleil%20%28March%20-%20July%202026%29_1.pdf (opened 2026-12-17; full text)
  - Found: As read, 613 killed, 375 injured and over 18,000 displaced, 6 Mar-31 Jul 2026. Satellite imagery is not discussed. Explosive drones were used. Quote: "these cases are likely to be underreported."
  - Bears on us: opens a gap. Haiti has commune-level confirmed counts but no satellite-coverage audit. Khthon's Haiti page relies on SOCMINT/HUMINT "In the absence of ground access".
  - Label: confirmed
- **Al Jazeera (Faisal Ali), with Airwars data (2026). The human cost of surging US air strikes in Somalia.** 20 Oct 2026. https://www.aljazeera.com/news/2026/10/20/us-air-strikes-surge-in-somalia-as-families-seek-answers (opened 2026-12-17; page)
  - Found: As read, AFRICOM lists 84 strikes through Sep 2026 and New America counts 88. Airwars documented at least 216 civilians killed or wounded in US strikes in Somalia, 2007 to May 2025. Airwars notes some announced strikes had no local reporting.
  - Bears on us: context. Two strike ledgers disagree slightly, the same pattern as our UCDP and event-dataset comparisons.
  - Label: confirmed
- **CIR South Sudan (2026). Deadly clashes over gold in South Sudan: 16 killed at Lopua was not a one-off, investigators find.** 17 Dec 2026. https://www.info-res.org/south-sudan/articles/deadly-clashes-over-gold-in-south-sudan/ (opened 2026-12-17; page)
  - Found: Planet imagery shows mining expanding on both river banks at Nakeke since Aug 2025. As read, "The national mining cadastre portal was decommissioned on 30 December 2025". Quote: "Despite these conflicts, continued mining activity is likely."
  - Bears on us: opens a gap and a data-loss event. A public licence record vanished, which is an access_ledger-type entry for non-imagery data. South Sudan was radar-dark in gapwatch 2022Q1-2025Q1.
  - Label: confirmed
- **Forensic Architecture with Sinai Foundation for Human Rights (2025). North Sinai suspected mass grave analysis.** Goldsmiths news, 23 Sep 2025. https://www.gold.ac.uk/news/2025/forensic-architecture-north-sinai-analysis-/ (opened 2026-12-17; page; subject is Egypt's 2013-2019 campaign)
  - Found: FA documented 36 skulls at one suspected site using satellite imagery and SFHR field documentation, including tyre tracks in pits. Quote: "Working with satellite imagery and documentation gathered during field research by SFHR".
  - Bears on us: context (the grave-forensics genre Khthon works in).
  - Label: confirmed

## Active now (2025-2026)

- **Khthon:** It is publishing debunks (Suakin, Dec 2026), building MGD with planned precision/recall, and has a pending FIRMS reliability check on 7 attacks. Its 2026 caseload covers Mexico cartel graves, DRC resource conflict and Afghanistan grave monitoring. Distinct for us: Khthon tests whether FIRMS saw 7 events. We already tested 55 confirmed villages with controls, and could publish the circularity-controlled version (Direction 1). We could also offer, as a public method, a free-imagery availability score for any claim date. That would help debunks like Suakin by saying when a free image existed (Direction 2).
- **Yale HRL:** It has moved from burn detection to depopulation indicators (Sentinel-2 NDVI rise, market inactivity, trench length). Distinct for us: an independent, rainfall-controlled audit of the NDVI-abandonment indicator (Direction 4).
- **CIR (Sudan, Myanmar, and a new South Sudan project):** Commercial imagery plus video. Siege and starvation framing (Dec 2026); gold-mining violence (Dec 2026). Distinct for us: measuring what free data could have independently corroborated.
- **Bellingcat:** Turnstone (adsb.lol), free-radar damage tool (PWTT), LLM geolocation benchmark, AI triage of Telegram harm, Sahel drone strikes. Distinct for us: each tool assumes data exist. We publish where they do not (coverage denominators) and pre-registered nulls.
- **Conflict Ecology and Purdue (Hu 2026):** Both independently hit the Khartoum radar gap. Our global ledger generalises it; we should cite both as independent confirmation.
- **Shadow fleet (KSE, SkyTruth Cerulean, Brunila 2026):** Sanctions lists and slick tagging are active. Nobody read reports Sentinel-1 look counts along shadow-fleet routes before and after the 2022-25 gap and the June 2026 restoration (Direction 3).
- **GNSS (EASA R4 Jul 2026; Spire):** Weekly EASA region lists are a reference series. Percentile metrics are a method to borrow.
- **Data events:** Sentinel-1 6-day repeat restored 24 Jun 2026. NISAR public from 20 Jul 2026, full record expected by end-2026. Planet and Vantor Middle East holds (Mar-Apr 2026). South Sudan mining cadastre taken offline 30 Dec 2025.

## Where we could be distinct

| Peer focus (as read) | What our tools measure | Overlap / are we behind? |
|---|---|---|
| Khthon: site-first grave case files from commercial sub-metre imagery and testimony; MGD screener (metrics promised) | Coverage denominators: how often free radar/optical/flight data existed per country-quarter (gapwatch, adsb_ledger) | No overlap in product. Khthon's MGD is a detector; we could act as an independent evaluator of free-data detectability, not a competitor |
| Khthon: FIRMS vs 7 reported attacks (pending, "picks up fires at five locations") | VIIRS 375 m: 31 of 55 Yale-confirmed burned villages within 1 km vs 10-12% of controls; MODIS 5 of 55 | Overlap. Ours is larger, has controls, and states the circularity caveat. Theirs is unpublished, so no direct comparison yet |
| Yale HRL: 41 razed agricultural communities; NDVI abandonment; body-disposal tracking (commercial VHR) | Detection rates against confirmed sets (Sentinel-1 AUC 0.21 on the same 41) | We depend on their set. Our null is a free-sensor audit of it, not a rival finding |
| Yale HRL: Sentinel-2 NDVI rise as "life stopped" signal | Pre-registered placebo tests; rainfall-record dependence (climate_extremism) | Gap: nobody has tested NDVI-abandonment against rainfall and placebo years (Direction 4) |
| CIR Sudan/Myanmar Witness: verified incident maps using Planet/Vantor plus FIRMS plus video | Circularity-aware detection rates; free-data corroboration share | Gap: FIRMS-built confirmations inflate FIRMS scores (Direction 1) |
| Bellingcat PWTT/damage tools on Sentinel-1 | Whether the Sentinel-1 acquisitions exist at all (Sudan 2022-25 dark) | Complementary. A coverage flag would make such tools honest about blind areas |
| Bellingcat LLM geolocation (frontier models, >50% within 25 km on 52 photos) | Open-only geolocate (CLIP 4.5% within 10 sites on 527 conflict items) | We are clearly behind on accuracy. Our niche is the open-only, reproducible benchmark on real conflict footage |
| Bellingcat Turnstone (adsb.lol explorer) | adsb_ledger: where GPS interference is judgeable (7-15% crisis vs 84-93% Europe); pre-registered "jamming hides aircraft" null | Same archive, different question. Ours is a coverage audit |
| Conflict Ecology / Purdue: Khartoum radar gap | gapwatch: 28% of 139 countries' land dark 2022-25, Copernicus countries 0% | Not new for Khartoum. Likely new at global scale with population and conflict-death weighting |
| Shadow-fleet trackers (KSE, Cerulean, OpenSanctions) | Not yet measured | Gap (Direction 3) |
| Planet/Vantor access holds (CJR, GIJN) | access_ledger: free archives did not drop when commercial access was cut | Confirms and extends; we add the free-side counterfactual |

## Open calls, collaborations, datasets (2025-2026) that fit our tools

- **NISAR L-band public data** (from 20 Jul 2026; full record by end-2026), NASA Earthdata / ASF. Fits sudan_radar (L-band retest of the Yale 41) and gapwatch. ASF host blocked from this machine (see log). The owner's NASA Earthdata login is still pending.
- **Sentinel-1 restored 6-day repeat** (24 Jun 2026). Fits a gapwatch re-run from 2026 Q3. Planetary Computer STAC reachable (200).
- **Khthon open roles and partnering:** Software/ML Engineer and GIS Specialist roles are listed "Open", with a partner page (https://khthon.org/partner). Khthon also promises to publish MGD precision/recall. A collaboration offer could be an independent free-data detectability evaluation.
- **Bellingcat open code:** Turnstone (github.com/bellingcat/adsb-history), the PWTT damage tool, and the civilian-harm XGBoost notebook. These are reusable baselines. The tech-fellowship page found is the 2022 call (closed), so no open 2026 fellowship call was confirmed.
- **Yale HRL published confirmed sets** (41 communities, Mar 2026; El Fasher facilities, Oct 2026). These are the confirmed sets behind our detection tests.
- **EASA weekly GNSS-affected-regions page** (SIB 2022-02R4, Jul 2026). A dated reference series for adsb_ledger.
- **Vantor Open Data Program** (CC BY-NC, disasters only). Not usable for conflict.
- **OpenSanctions maritime dataset; SkyTruth Cerulean API; Global Fishing Watch API.** They fit Direction 3, but all three hosts are blocked from this machine.
- **Data loss to log:** South Sudan national mining cadastre portal decommissioned 30 Dec 2025 (CIR). This is an access_ledger entry for non-imagery data.

## Where our results sit against this literature

- The Khartoum free-radar gap is already known. Purdue (Hu 2026) found "a gap of more than two years in image coverage", and Conflict Ecology (MERIP 2026) found almost no pre-war free imagery and used commercial radar. Gapwatch confirms this independently and generalises it. The per-country, people-weighted and conflict-death-weighted ledger is likely new (not found in my search).
- Our Sentinel-1 null on the 41 North Darfur villages sits on the Yale HRL set (Mar 2026 report: 41 communities razed 31 Mar-12 Jun 2024, 28 of them with no sign of life afterwards). It does not contradict Yale. It says free C-band radar does not reproduce what their very-high-resolution imagery showed.
- Our VIIRS hit rate (56-57% within 1 km) is the only controlled, published free-fire detection rate I found for Sudan. Khthon's equivalent check (7 attacks, about 5 caught) is unpublished. Myanmar Witness's Sagaing report confirms peers use FIRMS to verify burnings, so our "upper bound" caveat is well founded.
- Bellingcat's free-radar damage tool reports AUC 0.87 against UN footprints in 30 cities. Our 0.21 in Darfur villages is not a contradiction: different targets (mud-brick and thatch villages vs urban buildings) and a coverage-starved period. It does show free-radar damage skill does not transfer to rural Sahel burnings. Likely new: not found in my search.
- Our geolocate numbers (4.5% within 10 sites) are far below Bellingcat's Oct 2026 LLM results. The metrics differ, but we should state plainly that open-only geolocation is not competitive. Our value is a reproducible benchmark on real conflict footage.
- adsb_ledger's coverage asymmetry (Europe judgeable, Sudan not) is consistent with Turnstone's stated receiver-coverage limits. That 7-15% vs 84-93% is quantified is likely new (not found in my search).
- access_ledger's Iran/Gulf 2026 entries are confirmed by CJR and GIJN, which add dated steps (4-day, then 14-day, then indefinite from 4 Apr 2026). CJR shows peers fell back to Sentinel-1/-2/-3, which is consistent with our finding that free archives did not drop.
- Yale's El Fasher NDVI-rise indicator (+9.02%) has not been tested against rainfall or placebo years in anything I read. Our climate_extremism finding that results depend on the rainfall record suggests caution. This is a testable disagreement-in-waiting, not yet a disagreement.

## Candidate directions (new or deeper)

1. **Fire-record circularity audit across confirmed sets.**
   - Question: Does VIIRS/MODIS detection of confirmed burned villages fall when the confirmed set excludes villages whose confirmation used FIRMS?
   - Why it matters: Myanmar Witness and (likely) Sudan Witness verify burnings partly with FIRMS. Khthon is about to publish a FIRMS reliability check. Any FIRMS score on such sets is inflated.
   - Data: FIRMS archive (firms.modaps.eosdis.nasa.gov, proxy 403 at 2026-12-17T21:02:54Z, blocked here; the repo's existing VIIRS pull route must be reused, not a workaround); Yale HRL 41-community set (already in repo); Myanmar Witness reports that say per village whether FIRMS was used (www.info-res.org, proxy 403 at 21:02:57Z, blocked here, read via WebFetch only).
   - Test: H1, detection within 1 km is at least 15 points lower in the FIRMS-independent subset than in the FIRMS-used subset. Measure: hit rate with 95% CI. Control: matched unburned villages, as in sudan_radar. If the CIs overlap, report "no circularity effect detected".
   - Reuses: sudan_radar fire scoring, the confirmed-set loader. Safety: village footprints stay in git-ignored folders; output only aggregate rates.
   - Novelty: likely new; not found in my search.

2. **Time-to-first-free-look after reported events (verification latency ledger).**
   - Question: For each UCDP event (and each publicly debunked viral claim, e.g. Khthon Suakin), how many days passed before a free image existed? That means the first Sentinel-2 scene under 20% cloud, or any Sentinel-1 scene.
   - Why it matters: Khthon, Yale and CIR use commercial imagery partly because free imagery may not exist soon enough. Debunks need an image near the claim date.
   - Data: Planetary Computer STAC for Sentinel-1/-2 (planetarycomputer.microsoft.com, 200 at 2026-12-17T21:02:54Z); UCDP GED (ucdpapi.pcr.uu.se, 401 at 21:02:54Z: host reachable, API now needs a token, or use the downloadable yearly file already in repo).
   - Test: H1, median days-to-free-look for Sudan events 2022-25 is at least 3x that of Ukraine events, measured with a bootstrap CI. Control: the same calculation for 2019-21 (pre-Sentinel-1B failure). Threshold: ratio of at least 3 with a CI excluding 1.
   - Reuses: gapwatch STAC queries, conflict-exposure join. Safety: country/quarter aggregates only; no event coordinates published.
   - Novelty: likely new as a published latency ledger; not found in my search.

3. **Shadow-fleet radar denominator.**
   - Question: How many free Sentinel-1 looks per week fell on the main Baltic and Gulf of Finland tanker corridors per quarter, 2019-2026? Did the 2022-25 gap reduce them, and did June 2026 restore them?
   - Why it matters: Cerulean's "over 30 sanctioned vessels" with likely slicks, and any radar dark-vessel claim, is a numerator without a denominator. KSE reports 118 tankers via Baltic ports in June 2026.
   - Data: Planetary Computer Sentinel-1 STAC (200, as above); OpenSanctions maritime (data.opensanctions.org, proxy 403 at 21:02:55Z, blocked); Cerulean API (api.cerulean.skytruth.org, proxy 403 at 21:02:56Z, blocked); GFW API (gateway.api.globalfishingwatch.org, proxy 403 at 21:02:56Z, blocked). The corridor polygons would be drawn from public sea-area boundaries, not vessel tracks. The core measure (looks per corridor-week) needs only the reachable STAC.
   - Test: H1, looks per corridor-week in 2022Q1-2025Q1 are lower than in 2019-2021 by at least 25%. Control: open-Atlantic and North Sea corridors, where Copernicus priority should be stable. Pre-registered: the Baltic may show no drop, as Copernicus countries stayed at 0% dark in gapwatch.
   - Reuses: gapwatch per-polygon look counter. Safety: corridor aggregates only; no vessel identification or tracking of individuals.
   - Novelty: likely new; not found in my search.

4. **Does "vegetation rise = life stopped" survive rainfall and placebo checks?**
   - Question: Does Sentinel-2 NDVI rise over besieged towns (El Fasher, Kadugli, Dilling) exceed what rainfall and placebo years predict, against comparable unbesieged towns?
   - Why it matters: Yale HRL uses this indicator in a public October 2026 report (+9.02% citywide). It is cheap, free and likely to spread.
   - Data: Planetary Computer Sentinel-2 L2A (200, as above); CHIRPS (data.chc.ucsb.edu, 404 on the directory path at 21:02:56Z: host reachable, path to be corrected; already used by climate_extremism); PERSIANN/CMORPH as already held.
   - Test: H1, the NDVI anomaly in besieged towns minus the anomaly in matched controls exceeds the 95th percentile of the same difference in 2019-2022 placebo years, after regressing out the prior-season rainfall anomaly in each of the three rainfall records. Pass only if two of three records agree, given our dependence finding.
   - Reuses: climate_extremism rainfall loaders and block resampling; planted_area NDVI/VH tooling. Safety: town-level aggregates; no neighbourhood-level mapping of where people remain.
   - Novelty: likely new as an independent test; prior art is Yale HRL's use of the indicator.

5. **Post-restoration coverage audit (Sentinel-1C/D plus NISAR), pre-registered now.**
   - Question: After the 24 Jun 2026 restoration of the 6-day repeat, did land-imaging coverage of Sudan, Chad, South Sudan and southern Libya return to 2019-21 levels? Is any Copernicus/non-Copernicus asymmetry left in 2026 Q3-Q4?
   - Why it matters: Our dark-area conclusions are historical. Peers (Bellingcat PWTT) will assume coverage is now complete.
   - Data: Planetary Computer STAC (200); ASF search (api.daac.asf.alaska.edu, proxy 403 at 21:02:57Z, blocked here); NASA CMR for NISAR (cmr.earthdata.nasa.gov, proxy 403 at 21:02:57Z, blocked here).
   - Test: H1, dark share (fewer than 3 looks per quarter) for the four countries in 2026 Q3 is under 5%, the same as the 2021 level of 0.2% city-dweller exposure. Control: Copernicus countries. Threshold fixed before the run.
   - Reuses: gapwatch as is. Safety: aggregate. Novelty: likely new; an extension of our own work.

## Seen, not read
- Khthon, Satellite Analysis: FIRMS NASA Fire Maps and Village Burnings https://khthon.org/reports/sudan-fire-mapping (client error on fetch; only the Sudan index line was read)
- Khthon, Zamzam and Abu Shouk Refugee Camp Massacres https://khthon.org/reports/zamzam-abu-shouk (client error on fetch)
- Sudan Witness fire methodology https://sudanwitness.info-res.org/pages/fires-methodology (fetched, body empty)
- Yale HRL El Fasher reports PDF https://ysph.yale.edu/download-file/f2198498-1b4e-4e83-8abb-56055b36b73e/
- Springer GPS Solutions 2026 article https://link.springer.com/article/10.1007/s10291-026-02061-5 (client error)
- Sentinel-1D user data opening 17 Apr 2026 https://dataspace.copernicus.eu/node/3210
- Planet nonprofit programme https://planet.com/nonprofit
- Bellingcat Advanced Satellite Imagery Techniques webinar, Sep 2026 https://www.bellingcat.com/workshops/advanced-satellite-imagery-techniques-for-open-source-investigation-webinar-24-25-september-2026/
- Bellingcat December 2026 geolocation challenge https://www.bellingcat.com/resources/2026/12/01/the-december-daily-test-yourself-with-our-geolocation-challenge/
- Lighthouse Reports Annual Report June 2026 https://www.lighthousereports.com/wp-content/uploads/2026/06/Annual-Report-Lighthouse-June-2026WEB.pdf
- HRW, Mali: Grave Abuses Amid Renewed Fighting (Jun 2026) https://www.hrw.org/news/2026/06/29/mali-grave-abuses-amid-renewed-fighting
- Bellingcat, Shahed-type drones filmed during Mali village attacks (Jul 2026) https://www.bellingcat.com/news/2026/07/24/shahed-type-drones-filmed-during-attack-on-mali-villages/
- Berkeley News, Berkeley-trained refugees track rights violations in Sudan (Apr 2026) https://news.berkeley.edu/2026/04/29/as-sudan-conflict-rages-berkeley-trained-refugees-use-digital-tools-to-track-rights-violations/ (redirect not followed)
- ACLED, Russia's shadow fleet presents sustained hybrid war threat at sea https://acleddata.com/report/russias-shadow-fleet-presents-sustained-hybrid-war-threat-sea
- GI-TOC, Brokers and patrons: Haiti (Mar 2026) https://globalinitiative.net/wp-content/uploads/2026/03/Brokers-and-patrons-Unstitching-gangs-from-Haitis-political-fabric-GI-TOC-March-2026.pdf
- Global Fishing Watch, A Radar-Illuminated Ocean Reveals Dark Fleets (2022) https://globalfishingwatch.org/data/radar-illuminated-ocean/ (opened, 2022, used only as background; no claim above rests on it)

## Reachability log
| UTC time | URL | result |
|---|---|---|
| 2026-12-17T21:02:53Z | https://khthon.org/research | proxy 403 (blocked here; site read via WebFetch) |
| 2026-12-17T21:02:54Z | https://firms.modaps.eosdis.nasa.gov/api/ | proxy 403 (blocked) |
| 2026-12-17T21:02:54Z | https://planetarycomputer.microsoft.com/api/stac/v1 | 200 |
| 2026-12-17T21:02:54Z | https://ucdpapi.pcr.uu.se/api/gedevents/25.1?pagesize=1 | 401 (reachable; token required) |
| 2026-12-17T21:02:55Z | https://data.opensanctions.org/datasets/latest/maritime/index.json | proxy 403 (blocked) |
| 2026-12-17T21:02:56Z | https://api.cerulean.skytruth.org/ | proxy 403 (blocked) |
| 2026-12-17T21:02:56Z | https://gateway.api.globalfishingwatch.org/v3/ | proxy 403 (blocked) |
| 2026-12-17T21:02:56Z | https://data.chc.ucsb.edu/products/CHIRPS-2.0/ | 404 (host reachable; path wrong) |
| 2026-12-17T21:02:57Z | https://sudanwitness.info-res.org/ | proxy 403 (blocked) |
| 2026-12-17T21:02:57Z | https://catalogue.dataspace.copernicus.eu/stac | proxy 403 (blocked) |
| 2026-12-17T21:02:57Z | https://api.daac.asf.alaska.edu/services/search/param?platform=SENTINEL-1&maxResults=1&output=json | proxy 403 (blocked) |
| 2026-12-17T21:02:57Z | https://cmr.earthdata.nasa.gov/search/collections.json?keyword=NISAR | proxy 403 (blocked) |
| 2026-12-17T21:02:57Z | https://www.info-res.org/ | proxy 403 (blocked) |
| 2026-12-17T21:02:58Z | https://data.humdata.org/ | proxy 403 (blocked) |
