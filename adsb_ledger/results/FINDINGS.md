# Findings: where open flight tracking cannot judge GPS interference

These are the results of the flight ledger. Planes broadcast their GPS position by radio
(ADS-B), with a trust score (NIC, low when GPS is jammed). Volunteer receivers pick these
up, and jamming maps are drawn from signals like these. This is one network, adsb.lol; the
best-known maps use others. The findings below say where that open data can
and cannot tell whether GPS was being jammed. How the counting works is in
[`../README.md`](../README.md).

Sample: the 15th of every month, January 2024 to November 2026 (35 days; 2026 Q4 has
two). The rules were fixed and pushed before counting (commit ea1f4b0, kept on the
`adsb-ledger` branch). Numbers come from `ledger.csv`; `tests.md` and `jamming_check.md`
are generated from it.

Labels: **confirmed** means computed directly from the archive as described in the
README; **likely** means an interpretation that the numbers support but do not prove.

Terms used below. A "square" is a 1 degree by 1 degree grid square. "Measurable" means the
square's flights were heard well enough to judge jamming. INFORM High and Very High are
the countries with the worst humanitarian crises on the INFORM Severity Index. The
Copernicus countries are the EU 27, Norway and Iceland. EASA is the European Union Aviation
Safety Agency, which names regions where GPS jamming is common. A "p" value is the chance
of a result this strong if there were no real effect.

## K. Crisis countries are rarely measurable (confirmed)

Across the 36 INFORM High and Very High countries, between 7% and 15% of the land that
aircraft were seen or inferred to fly over was measurable in each quarter (area-weighted).
In the Copernicus countries it was 84% to 93%. The median crisis country-quarter had 2% of
its flown land measurable, against 100% for the median Copernicus country-quarter, and 282
of 323 were below half. Pre-registered test H1: supported.

Of the 41 crisis country-quarters at half or more, 21 are Lebanon and the Palestinian
territories, which only read as measurable because they share squares with their
neighbours (below). Without those two, the median is 0.2% and 279 of 299 are below half
(checked 23 December 2026).

The pooled 7% to 15% range is the weakest of these figures. The number of crisis countries
with any flown land in a quarter ranged from 15 to 35 (19 in 2024 Q1, the 7% quarter), so
each quarter pools a different set of countries, and 2026 Q4 has two sample days, not
three. The 13 crisis countries with flown land in every quarter read 8.6% to 24.2%. The
median and the count below half are the figures to quote (checked 19 December 2026).

In 2026 Q3, the latest full quarter, none of the flown land was measurable in Sudan,
Ethiopia, Afghanistan, Haiti, Nigeria, Niger, Somalia and South Sudan, nor in Ecuador,
Guatemala, the Central African Republic, Mali, Eritrea, Djibouti, Mozambique, Malawi or
Chad. Iraq had 4%, Iran 5%, Myanmar 11%, Libya 12%, Colombia 15%, Syria 60%. Lebanon and
the Palestinian territories show as fully measurable, but only because they share their
1 degree squares with Israel and Cyprus. At this grid the ledger cannot speak for them
separately. (Haiti shares squares with the Dominican Republic too, and still had none.)

What it means (likely): a GPS-interference map built from this open archive can say
nothing about most of the countries where conflict is worst. Blank on such a map means
"not judged": no receiver heard planes there, too few planes flew, or interference was
strong enough to remove positions. It does not mean "no interference".

How firm the 2% is (checked 26 December 2026): it is the middle of 323 country-quarters, and
the middle moves. Quarter by quarter it runs from 0% to 15%. Drawing the 36 countries again at
random 4,000 times puts it between 0% and about 12%. In 140 of the 323 it is exactly 0%. The count
below half is steadier: 77% to 96% on the same redraws, 87% as counted. So "most of what
planes flew over could not be judged" is safe, and "exactly 2%" is not. The list of crisis
countries is the one for June 2026, used for all three years.

A second network says the same (added 26 December 2026). OpenSky, on the same 12 days of 2025, heard
enough planes over 9% of flown land in the middle crisis country-quarter and 100% in the middle
Copernicus one. On adsb.lol, by the same simpler rule, it is 3% and 100%. In 16 crisis countries
neither network heard enough planes over any land in any quarter of 2025, among them Sudan, South
Sudan, Chad, Ethiopia, Mali and Somalia. Single countries can differ a lot: Guatemala is 71% on
OpenSky and 20% on adsb.lol, Cuba 21% and 77%. So quote the overall gap, not one country's figure.
Details: [`second_network.md`](second_network.md).

## L. Europe's thin spot is the Arctic, which EASA names as a jamming area (confirmed)

Pre-registered test H2 (every Copernicus country-quarter at 0.90 or more) failed: 66 of
345 country-quarters fell short. Finland and Sweden were short in all 12 quarters, Norway
and Iceland in 9 (Norway's land here includes Svalbard), Greece and Latvia in 5, the
rest in fewer. On OpenSky in 2025, Finland, Sweden, Norway and Iceland were also short in all four
quarters (by the simpler rule, `second_network.md`). Malta was 0% in 2024 Q1 and fully measurable from 2024 Q2, probably because
adsb.lol's network grew.

## M. Where it can hear, the low-integrity signal points where EASA says (exploratory)

Not pre-registered. Countries were ranked by the share of airborne ADS-B positions
reporting low GPS integrity (NIC below 7), in measurable squares only. 12 of the top 15 in
2024, 10 of 15 in 2025 and 8 of 15 in 2026 sit in the regions EASA's bulletin of 3 July
2026 names (south and eastern Mediterranean, Black Sea, Middle East, Baltic Sea, Arctic).
About a third of all ranked countries sit there, so chance alone would give about 5 of 15:
2024 is well above that, 2026 only a little. Counting only countries with 50,000 positions
or more gives 8, 11 and 10 of 15, so the counts for single years depend on that cut-off. Neighbours that share squares (Lebanon,
Syria, Israel, Jordan and the Palestinian territories in 2024) are not separate evidence.
Recounted on 17 December 2026 with ground
positions left out and Northern Cyprus added to the Mediterranean list; the first count
gave 13, 8 and 8. High scorers outside the named regions are Belarus and Myanmar in every
year, Nepal, Pakistan and Azerbaijan in 2026, and Switzerland, the Netherlands and Czechia
in some years. None is checked against any source here. Liechtenstein's figure is its
neighbours' (finding K's grid limit). A low NIC can also come from old or faulty
equipment, which may explain the busy Western European airspaces.

## N. Five crisis countries were dark to both free radar and open flight tracking at once, four of them for five quarters (confirmed for these archives)

Checked on a second flight network for one of the five quarters (January to March 2025): OpenSky heard
enough planes over 0% of the land of Sudan, Chad and Libya, and 2% of South Sudan's.

Descriptive, not pre-registered (`overlap_radar.md`). This joins the flight ledger with
gapwatch's radar ledger (free satellite radar coverage) for 2024 Q1 to 2026 Q3, with the
same yardstick on both sides: a country is "dark" when 25% or more of it is below each
system's minimum. Sudan, Chad, Libya and South Sudan were dark to both in every quarter
from 2024 Q1 to 2025 Q1, and Colombia in 2024 Q1 and Q2. All 22 radar-dark
country-quarters were also dark to flight tracking. But flight tracking alone was dark in
370 of the 396 crisis country-quarters, so the overlap itself is expected. What it adds is
the list: for five quarters, free radar and open flight tracking were both missing over
Sudan, Chad, Libya and South Sudan at once. Other views existed: free camera satellites on
clear days, and paid imagery.

## O. Jamming trims open flight tracking at the edges; the pre-registered test was not supported

Pre-registered (README, "Pre-registered test: does jamming hide aircraft?", commit
9c43659, before any comparison), results in `self_blinding.md`. Each 1 degree square is
compared with itself: its share of flown slots heard on days when at least 10% of its
airborne positions had low integrity ("jammed"), against days when at most 2% did
("clean"). 284 squares qualify. The typical square is heard just as fully on jammed days
(median difference -0.000), mostly because many squares are heard in full every day. So
the test's rule, a median drop of at least two points, fails. More squares dip than rise
(142 against 108; permutation p 0.002, which here measures that tilt, not its size;
rechecked 19 Dec 2026 on the 35 days downloaded again: no float noise, the median is a
real -0.0000015, and the p stands). The p treats every square as separate evidence. In
fact neighbouring squares share the same few jammed days and the same aircraft, so the
true p is larger (note added 23 Dec 2026).

The dips are concentrated. A quarter of squares lose 5 points of heard share or more on
jammed days and a tenth lose 12 or more; the mean is -3.2 points. Inside EASA's named
regions the mean is -4.8 points (median -1.1), elsewhere about zero. That split was
described, not tested. It suggests that the low-integrity days outside those regions are
mostly old or faulty equipment rather than jamming.

Three things narrow this. First, part of the drop sits on a few sample days with
conflict-time airspace changes, when traffic itself fell. In the 73 squares with the
biggest dips, all their flown slots together were down 32% on jammed days, and the middle
square was down 15% (recounted 26 December 2026; this said only "about 15%" before); leaving out the four
busiest such days moves the mean to -2.1 points. Second, gap paths can run thousands of
kilometres, so a square's unheard slots can come from silence elsewhere. Third, the entry
rule needs 200 judged positions, so 324 square-days with traffic but too few positions
were left out, 255 of them with under 90% heard: the days jamming may have silenced most
never entered. So the dips are what we would expect if jamming cost open tracking some
coverage where EASA says it is strong, but the test that could have shown it failed, and
the split by region was only described. Nor can it rule out open tracking going blind
exactly where jamming is worst.

## P. Judged from the neighbours, jamming still does not silence the typical square

Pre-registered (README, "Pre-registered test: does jamming hide aircraft, judged from the
neighbours?", commit 52366b3, before any comparison), results in `self_blinding_ring.md`.
This answers the weakest point of finding O. There, a day entered only if the square
itself had 200 judged positions, so a day jamming silenced could not enter. Here each day
is judged jammed or clean from the eight surrounding squares, and the square needs only
traffic.

- 293 squares qualify. Median difference in heard share, jammed minus clean: +0.000;
  138 squares lower; p 0.94. Not supported.
- 425 square-days had too few positions of their own for the first test. Among them the
  mean heard share was 0.33 on ring-jammed days and 0.26 on ring-clean days: the quiet
  days that now enter are not quieter when the neighbours are jammed.
- The same pattern as finding O sits in the tail: squares mainly inside EASA's named
  regions average -0.058 (median -0.011, 92 of 157 lower), squares elsewhere +0.024. A
  quarter of all squares lose 6.6 points or more, a tenth 23 points or more.
- Limits: a jamming area is usually larger than one square, so a day that silenced the
  square may have silenced its ring too and still dropped out. Neighbouring squares can
  share receivers. Both push toward no effect.

What this changes: with the entry rule loosened, there is still no sign that jamming
silences open flight tracking in the typical square. The loss stays a tail, concentrated
where EASA warns of interference.

## Q. Jammed days do not double short dropouts at cruise either

Pre-registered (README, "Pre-registered test: on jammed days, do aircraft drop out more
often at cruise?", commit ddda49b, before any gap was counted), results in
`jamming_gaps.md`. Findings O and P count heard 15-minute slots, so a two-minute dropout
still counts as heard. The archive keeps positions only (no points without one in 5.9
million checked), so a dropout shows as a gap between an aircraft's points. At 25,000 ft
or higher a gap over 60 seconds is rare: 0.5% of intervals in the check.

- 269 squares qualify (2,202 jammed and 2,965 clean square-days with an hour of cruise).
  Median difference in log2 gaps per cruise hour, jammed minus clean: +0.068, a ratio of
  1.05; 139 squares higher; p 0.037. The tilt is there but small. Not supported: the test
  needed gaps at least twice as frequent.
- Pooled over all qualifying square-days, gaps per cruise hour were 0.40 on jammed days and
  0.45 on clean days.
- A quarter of squares did see at least twice the rate on jammed days. Squares mainly
  inside EASA's named regions have a median of +0.205 (1.15 times), squares elsewhere
  on land -0.272 (107 squares). (Corrected 19 Dec 2026: the first count, -0.182 over 125
  squares, also held 18 open-sea squares with no country, some in EASA's regions. Rerun
  on the 35 days downloaded again; see `../VALIDATION.md`.)
- Limits: the day label still needs the square's own 200 judged positions, so days when
  jamming removed nearly all positions drop out, as in O. Receivers are not in the
  archive, so a receiver going offline can make a gap. Gaps crossing several squares are
  credited to the square at their midpoint.

What this changes: finding O's "heard as fully" holds at the level of short dropouts too,
for the typical square. The extra loss on jammed days is again a modest tilt, larger where
EASA warns of interference. O can be cited with that caveat and this check beside it.

## Limits

- This measures adsb.lol, the one network whose full history is open. Other trackers have
  more receivers and keep their archives private; this ledger says nothing about them.
- Flights never heard at all leave no trace, so "flown" and "unheard" are floors. As the
  network grows it hears more flights on both sides of a gap, so flown land grows too.
  Compare quarters with care.
- Squares are 1 degree. A small country shares its square's status with its neighbours
  (Liechtenstein inherits from Switzerland and Austria; Lebanon and the Palestinian
  territories from Israel and Cyprus).
- The p-values in findings O, P and Q shuffle each square's days on their own, as if squares
  were independent. Neighbours share days, receivers and aircraft, so a small p there
  overstates the evidence. No verdict depends on it: each test failed on the size of the
  effect.
- "Jammed" is a label for a day when 10% or more of a square's positions had low
  integrity. One plane with a faulty unit can cause that in a quiet square.
- Unheard is not only unheard. An aircraft that loses GPS stops reporting a usable
  position, so heavy jamming can itself make a square look unmeasurable. Low measurability
  near known jamming areas may be partly interference, not missing receivers.
- Country outlines are Natural Earth's: Somalia excludes Somaliland, France includes French
  Guiana, Norway includes Svalbard, and Northern Cyprus is its own unit.
