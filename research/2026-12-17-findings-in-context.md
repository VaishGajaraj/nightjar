# Our findings against the published work (17 December 2026)

This note sets each of the repository's results beside what others have published, and
says plainly which parts are already known, which look new, and where we disagree. The
sources are the 212 entries in `2026-12-17-reading-list/`, each opened on 17 December 2026.
"Not found in my search" means exactly that: a search of a day, not a literature review,
so every "likely new" below is a claim to keep testing, not a priority claim to publish.
Labels follow the repository's rule: confirmed, likely, unverified.

## The short version

1. The parts of our work most likely to be new are the **denominators**: how much of each
   country, each quarter, the free instruments could see at all, weighted by people and by
   conflict deaths. Others have reported the Khartoum radar gap (Purdue, Conflict Ecology)
   and ESA's own plans said Europe came first, but nobody we found publishes a
   country-by-quarter dark share for radar or a judgeable share for open flight data.
2. Our **negative results agree with the literature's stated limits**. Sentinel-1 damage
   methods were all validated in cities, and their authors warn against scattered rural
   targets. Our Darfur null is what the published limits predict; what is new is that it
   was measured with a pre-registered test on a confirmed set.
3. There are **four real disagreements or tensions** to resolve (below): our reversed AUC,
   Wagner et al.'s zero African flood misses, Bellingcat's free-radar AUC of 0.87 versus our
   0.21, and the Yale/NASA Harvest crop-loss figure on the same 41 communities.
4. One **correction to our own wording**: the report's word is "razed", not "burned". It
   finds all 41 communities razed between 31 March and 12 June 2024, and 28 of them with no
   sign of life afterwards. (An earlier version of this note said only 28 were razed in the
   window; that came from the news page and was wrong. See the correction below.)

## A correction first: what the Yale set says

The Yale Humanitarian Research Lab's news page for its March 2026 report (with NASA
Harvest) says the attacks "depopulated 41 critical agricultural communities" and that "at
least 28 of 41 communities north-northwest of El-Fasher were depopulated following arson
attacks allegedly perpetrated by RSF between 31 March and 12 June 2024", with 10 razed more
than once (https://ysph.yale.edu/hrl/news-article/hrl-report-rsf-intentionally-targeted-agricultural-communities-el-fasher/).

**Corrected 17 Dec after reading the report itself** [confirmed; read from the report PDF
linked on that page]. The report's own executive summary says RSF "razed at least 41 rural
farming communities north and west of El-Fasher, Sudan between 31 March to 12 June 2024",
and that "28 (68 percent) of these communities appear to have no visible pattern of life"
since. So the 28 on the news page is the count with no sign of life afterwards, not the
count razed in the window: the report places all 41 razings in the window. Its appendix
table gives no per-community dates. The report says "razed", with burned and discoloured
structures as the indicators; it does not count burn scars per community.

What changes: only wording. Our files said "41 burned communities"; they now say razed.
The Sentinel-1 test compares scenes before 31 March with scenes after 12 June, so where
in the window each village was razed does not matter to it, and there is no in-window
subset to rescore. Two smaller caveats are logged in `gapwatch/VALIDATION.md`.

## Free radar and burned villages (sudan_radar)

**What we found.** Sentinel-1 backscatter change did not separate the 41 communities from
controls (AUC 0.21, pre-registered); VIIRS flagged 31 of 55 confirmed burned villages
within 1 km against about one in ten controls, MODIS 5 of 55 [confirmed; repository
results].

**Already known.** Every Sentinel-1 damage method we found was built and validated in
cities, mostly masonry: Ballinger's open method (AUC 0.88 in Ukraine,
https://arxiv.org/abs/2405.06323), Dietrich et al. (2025) and Racek et al. (2025). Racek et
al. write: "We do not recommend its application for detecting a small number of
individually destroyed buildings across a wide area with many buildings, as false
positives remain possible" [confirmed] (https://pmc.ncbi.nlm.nih.gov/articles/PMC12687346/).
Ballinger's paper states both that 98% and that 26% of validation footprints are smaller
than a pixel, in two different sections [confirmed; the paper is inconsistent], and asks
for tests "in Africa, Asia, and Latin America". An independent Ukrainian test of a
related approach gave AUC about 0.66 (Ślesiński et al. 2026) [confirmed]. So a rural
mud-and-thatch null is the expected outcome.

**Likely new.** A pre-registered free-radar test on a confirmed set of rural burnings
[likely; not found in my search].

**Disagreement 1: the AUC is reversed, not merely flat.** 0.21 means burned communities
changed *less* than controls. Washaya et al. (2018) and Dietrich et al. (2025) both report
that vegetation and farmland produce change that looks like damage [confirmed]. The
controls sit in seasonal Sahel land cover; the burned sites, once depopulated, stop being
farmed. A plausible reading is that the controls moved with the season and the abandoned
sites did not [unverified; to be tested with land-cover-matched controls].

**Disagreement 2: Bellingcat's free-radar tool.** Bellingcat's 2026 tool reports AUC 0.87
against UN footprints in 30 cities [likely; read from the page]
(https://www.bellingcat.com/resources/2026/04/07/tool-damage-assessment-destruction-sentinel-satellite-imagery-iran-us-gulf/).
This is not a contradiction of ours, since the targets differ, but it means "free radar
detects damage" and "free radar does not detect rural Sahel burnings" are both true, and a
reader of either needs the other.

**Fire products.** No official omission rate exists for VIIRS 375 m. Sofiev and Kouznetsov
(2026, preprint) estimate 20 to 40% omission in fire-prone regions; Sofan et al. (2020)
about 80% for small long-lived peat fires; Fu et al. (2020) 83% omission for MODIS on
low-biomass land [confirmed]. Our 44% VIIRS miss on short village fires sits above the
first range, which fits brief fires and one or two night passes [likely]. Optical
near-infrared methods do better on published numbers: Landsat caught 66% of Darfur
villages at high confidence (Marx 2013) and Planet 82.5% in Rakhine (2019) [confirmed].

**Likely new: circularity measured.** Peers use the fire record to find burnings and then
cite it as corroboration. CIR names FIRMS as one of three lead sources; Myanmar Witness's
verification tiers depend on whether FIRMS fired; Khthon's pending report tests FIRMS
against seven attacks and says it "picks up fires at five locations but misses or lags
others" [confirmed; https://khthon.org/research/sudan]. Nobody we found has measured how
much a fire-found confirmed set inflates the fire record's hit rate [likely new]. That is
the first-ranked direction.

**Base rates.** Mueller et al. (2021) show AUC 0.92 with precision 0.43 at realistic base
rates [confirmed]. Our fire and radar results should report precision at the base rate of
burning among all villages in the area, not only AUC against balanced controls.

## Who free radar saw (gapwatch, access_ledger)

**What we found.** In the land-imaging mode, about 28% of 139 countries' land was dark in
the one-satellite quarters (2022 Q1 to 2025 Q1), every Copernicus country stayed at 0%
dark, and Sudan, Chad, southern Libya and South Sudan were dark throughout; 6 to 7% of
city-dwellers lived in dark squares [confirmed; repository results].

**Already known, and now pinned to the document.** ESA's Sentinel High Level Operations
Plan (Issue 3.1, 16 Dec 2021, one week before Sentinel-1B failed) ranks "Copernicus service
use" first and "National utilisation by Participating States" second, and says that "a full
mapping of global land areas every 12 days ... has been reached, with a combined use of
S1A and S1B" [confirmed; PDF text]
(https://Sentinels.copernicus.eu/documents/247904/685154/Sentinel+HLOP+-+Issue+3.1+-+16+Dec+2021.pdf).
So global land mapping was written as a two-satellite product, and the written order put
Europe first when one satellite was left. Our 0% for Copernicus countries is what the plan
says, not a surprise. The same plan extended Europe's scheme to Ukraine and to a strip of
Russia "upon request from Finland", documented cases of a national request reshaping
coverage outside the EU.

**Independent confirmations.** Hu (Purdue, 2026) found "a gap of more than two years in
image coverage" over Khartoum [confirmed]. Conflict Ecology found almost no pre-war free
imagery of Khartoum and used commercial radar [likely; interview]. Jung (2026) found Russian
port coverage fell from 0.867 to 0.675 while US and European panels did not [confirmed]
(https://arxiv.org/pdf/2604.15444), the same direction as our "Russia about four fifths
dark", by a different method.

**Likely new.** A per-country, per-quarter dark share, and joining it to people and to
conflict deaths [likely; not found in my search]. Musienko et al. (2025) show commercial
imagery of Khartoum spiked in 2023 while our two archives show zero free radar images
there; free and paid coverage moved in opposite directions over the same crisis [likely
new as a paired measurement].

**Disagreement 3: Africa in the flood record.** Wagner et al. (2026) report that "For 10
events (9.6%) no Sentinel-1 data were acquired", with none in Africa or Europe, and 13 of
20 African floods detected [confirmed]
(https://elib.dlr.de/218412/1/1-s2.0-S0034425725005127-main.pdf). We find large African
areas dark. Their 20 African floods were probably outside Sudan, Chad and southern Libya,
so the two can both hold, but it should be tested at scale rather than left to sample
choice [unverified].

**Tension on faults.** ESA said in 2022 it added tectonic and volcanic coverage outside
Europe and kept priority volcanoes at 12 days; Biggs et al. (2026) show one priority
volcano kept 12-day sampling but in a degraded mode [confirmed]. Our "faults not
prioritised over cities" may hold for broad fault belts but not for named targets, and
look counts alone can hide a change of mode.

## Open flight data and GPS interference (adsb_ledger)

**What we found.** Interference is judgeable over 7 to 15% of crisis countries' flown land
against 84 to 93% in Europe; two pre-registered "jamming hides aircraft" tests were not
supported [confirmed; repository results].

**Already known.** Low NIC as a jamming proxy, position jumps as a spoofing proxy, and
open ADS-B's blindness where there are no receivers (Felux et al. 2025; Aireon 2025)
[confirmed].

**Likely new.** A measured judgeable share per country, and setting it against EASA's own
list of affected regions, which names the Khartoum, Asmara and Mogadishu flight regions
that our ledger can barely judge [likely; not found in my search]. Independent instruments
see interference exactly where we are blind: COSMIC-2 signal-to-noise shows persistent
interference over Sudan, Libya, Mali, the Central African Republic, Eritrea and Ethiopia,
and Yemen (Yizengaw 2024) [confirmed] (https://par.nsf.gov/servlets/purl/10633535). So our
gaps are absence of instrument, not absence of jamming.

**What to change before finding O is cited outside the repo.** Aireon's white papers show
jammed aircraft keep transmitting but without positions, or with broken tracks [confirmed].
In a position-only archive that can look like an aircraft vanishing, or like nothing at
all. Whether adsb.lol keeps position-less messages decides what O measured.

**What to change in wording.** Park, Lee and Son (2026) found that "More than 99% of
confirmed anomalies remained in high quality-indicator regimes" [confirmed]
(https://arxiv.org/abs/2607.09700). A low-NIC ledger is therefore blind to most spoofing.
Our denominator is "judgeable for jamming", not "judgeable for interference". Pleninger et
al. (2025) also show NIC responds differently by aircraft type, so Europe-versus-crisis
gaps may partly be fleet mix, which the ledger does not yet control.

## Photo geolocation (geolocate)

**What we found.** Clue search narrowed 6% of 527 conflict events to within 10 sites; an
open image model reading the scene got 4.5% against 24.5% for a perfect reader [confirmed;
repository results].

**Already known.** Map completeness is uneven: OpenStreetMap building completeness about
71% in Europe and Central Asia against 30% in Sub-Saharan Africa, 12% in the Middle East
and North Africa, and 9% in South Asia (Herfort et al. 2023) [likely; regional figures read
from the page]. So we should not claim "Africa is least mapped". Overture places, our
named-place layer, contain no OpenStreetMap data and have no published per-country
completeness [confirmed].

**Likely new.** A "narrowed to a handful of sites" rate on conflict footage with open data
only; the closest published figure is 32.6% top-10 in Amsterdam with municipal data
(Glistrup et al. 2022) [likely; not found in my search].

**Where we stand against peers.** Bellingcat's October 2026 tests put frontier language
models within 25 km for more than half of 52 photos [likely; read from the page]
(https://www.bellingcat.com/resources/2026/10/22/can-llms-supercharge-geolocations-our-tests-show-big-improvements-but-humans-remain-key/).
The metrics differ, but open-only geolocation is not competitive on accuracy, and we
should say so. Its value is a reproducible benchmark on real conflict footage. Our "within
10 sites" also mixes recall (the true site missing from candidates) with candidate count;
they should be reported apart.

**Priority for new readers.** In BOOM's May 2025 caseload, old or unrelated footage made up
64.4% of fact-checks against 13 AI-related items [likely]. "Is it from now?" matters more
than "is it generated?", which favours a chronolocation arm over a generated-footage
detector.

## Rainfall, gauges and conflict events (climate_extremism)

**What we found.** No link between rainfall and fighting in four of five areas; the
Euphrates/Tigris link depended on the rainfall record and was downgraded to unverified
after placebo seasons [confirmed; repository results].

**Already known.** Rainfall products disagree enough to flip coefficients in yield work
(Michler et al. 2021; Josephson et al. 2024) [confirmed]
(https://arxiv.org/html/2409.07506v1). IPCC AR6 calls climate's effect on conflict small
compared with socioeconomic factors [confirmed]. Our four nulls agree.

**Likely new.** A pre-registered climate-conflict test reported across three satellite
records where the answer changes with the record. The nearest is a working paper that
swaps two rainfall series in a civil-war model (Khalifa and Henning 2020) [likely; not
found in my search].

**Caution on our own reading.** CMORPH, the record that did not show the Euphrates link, is
rated least reliable in an arid basin (Qurishi et al. 2026) [confirmed]. "CMORPH says no"
is weaker evidence than it looked, which is one more reason the downgrade was right: the
honest statement is that no record can be checked against gauges there. Su et al. (2026)
say that "only 13.4% of the global land surface meets the World Meteorological Organization
requirements" and that in Africa "the scarcity of rain gauge data makes it impossible to
evaluate the accuracy of satellite-based precipitation products" [confirmed]
(https://ora.ox.ac.uk/objects/uuid:ddd49546-348c-4fef-9ee0-4ff8b1c76b34/files/rsf268738n).
An exploratory count of GHCN-Daily stations active in each year found Sudan falling from 26
(2010) to 5 (2015) to 0 (2024) [likely at best; station spans overstate activity, and the
drop may be an archive change].

**Event data.** UCDP undercounts small events (Vesco et al. 2024) [confirmed], so our
dark-death shares carry that uncertainty on top of their own. Koehnlein et al. (2024)
suggest testing opportunity (violence in greener months) rather than scarcity, which we
have not done.

## Crops and famine (planted_area)

**What we found.** The radar season signal tracked the season, not sowing; a year-only
rule matched it; FAO's Darfur reports disagree by up to a third [confirmed; repository
results].

**Disagreement 4: crop loss on the same 41 communities.** The Yale/NASA Harvest report gives
an 82% fall in Dynamic World crop area within 2 km of the same 41 communities (7.16 to
1.25 km²), with no untouched controls, in a year the report itself calls 33.7% wetter
[likely; read from the page]. Kerner et al. rate Dynamic World's crop class among the
weakest cropland maps in the Sahel (F1 0.21 in Mali) [likely]. Our planted_area work showed
that a season signal can be matched by a year-only rule. We do not dispute that the
communities were razed and emptied; the question is how much of the 82% is the war and how
much the season and the map. That is testable with open data, ranked second.

**Already known.** Honest baselines leave little room: FEWS NET about 78% accurate against
about 76% for carrying the last classification forward (Bertetti et al. 2024) [confirmed]
(https://arxiv.org/html/2410.09384v1). The IPC's 2026 Sudan snapshot inferred 24 of 56
areas from their neighbours [likely]. Those inferred areas overlap the places our gapwatch
shows radar-dark [unverified; not yet measured], the overlap the fourth-ranked
famine-evidence direction would count.

## Where we can be distinct from Khthon

Khthon is site-first: it starts from a reported grave or atrocity, works from commercial
sub-metre imagery and testimony, and produces a case file. It is building a screening model
(its "Mass Grave Detector") and promises to publish precision and recall, and it lists a
pending FIRMS check against seven Sudan attacks [confirmed; https://khthon.org/research/sudan].
It does not publish coverage denominators or detection rates against controls.

Our niche, stated plainly: **we measure the instruments, not the sites.** For any free
sensor and any confirmed set, we report how often the sensor was there, how often it saw
what happened, how that compares with controls and placebos, and whether the confirmed set
was itself found with that sensor. That makes us complementary, not a smaller Khthon:

- Their FIRMS check (7 attacks, unpublished) and our VIIRS check (55 villages, controls,
  pre-registered) answer the same question at different depths. The circularity audit is
  the piece only we are set up to do.
- A coverage flag (was any free image taken here this quarter?) would make their and
  Bellingcat's free-data screens honest about blind areas.
- When Khthon publishes its detector's metrics, an independent check of what free data
  could have detected on the same sites is a natural offer.

## Fixes this asks of the existing projects

| Project | Change | Why |
|---|---|---|
| sudan_radar | Say "razed" for the 41 communities (done 17 Dec) | The report says razed; all 41 in the window, 28 with no sign of life afterwards |
| sudan_radar | Report precision at the area's base rate beside AUC | Mueller et al. 2021 |
| adsb_ledger | Say "judgeable for jamming"; check position-less messages before citing finding O | Park, Lee and Son 2026; Aireon |
| geolocate | Report recall and candidate count separately; state that open-only is not competitive | Bianco et al.; Bellingcat Oct 2026 |
| gapwatch | Record acquisition mode as well as count | Biggs et al. 2026 |
| climate_extremism | Keep CMORPH's arid-zone weakness next to its "no" | Qurishi et al. 2026 |
