<!--
Draft only, not published. Out of date in one way: the test described here has since
run and failed (AUC 0.21; `sudan_radar/`). Rewrite the ending before any use.
Corrected 26 December 2026. Every claim below carries a label (confirmed, likely,
unverified) and a footnote. Every number comes from a real public source.
Footnotes 2 to 4 were read on 16 December 2026; footnote 1 on 15 December.
-->

# Before I look: can free radar see a burned village?

*Field Test, no. 1. Draft, December 2026.*

*Content note: this post discusses the destruction of villages in Darfur. It has no
graphic images.*

Between the end of March and the middle of June 2024, dozens of farming communities
around El Fasher in North Darfur were burned. Yale's Humanitarian Research Lab
documented the destruction of 41 of them in a report published this March. It used
fire detections from NASA's satellites and sharp optical pictures from commercial
companies and from Europe's Sentinel-2 satellite [confirmed].[^1]

That is how this kind of harm usually gets recorded now. A fire shows up as a hot spot.
Someone pulls before and after pictures. Roofs that were there are gone, the ground is
scorched, and an analyst who knows what a Darfur village looks like from above says so
in a report. It works, and it is careful work.

It has two weak spots. The best pictures cost money. And optical satellites, which take
ordinary photographs, cannot see through cloud. That matters in a place where the rainy
season runs from June to September, the same months when villages are cut off and news
gets thin.

So I want to test something narrower than "what happened". I want to know whether a
free instrument that sees through cloud can confirm what the optical monitors have
already confirmed.

## The instrument

A radar satellite sends out its own microwave pulse and records the echo. So it works
at night and through cloud. I use two that are free.

Europe's Sentinel-1 has flown since April 2014. It uses C-band, a wavelength of about
5.5 cm [confirmed].[^2] One of its two satellites broke and was declared finished in
2022, and a replacement only launched in December 2024 [confirmed].[^2] Over Sudan that
left gaps. One study of Khartoum reported more than two years without usable images
[confirmed, from its abstract].[^5]

The second free one is NISAR, a satellite built by NASA and the Indian Space Research
Organisation (ISRO). It uses L-band, a longer wavelength of about 25 cm. That passes
through plants and picks up small changes in the ground. Its first public data came out
on 20 July 2026, covering passes from 17 June onward, and it images the same
place twice every 12 days [confirmed].[^3]

Radar has been used to map war damage before, mostly in cities. Concrete buildings give
a strong echo, and when they collapse the echo changes a lot. One open method, which my
code borrows from, was tested on twelve cities in several countries
[confirmed].[^4] In Sudan I found radar damage work for Khartoum, but nothing that
tested it on rural villages [likely; this is a claim about my own search].[^5]

Rural villages are a different target. Many homes in rural Darfur are round huts with
grass roofs and grass or mud fences [likely; from published imagery analyses, not from my own work]. Grass does not echo the way a brick wall does. Whether a burned hut looks
any different to a radar satellite is an open question, and that is the question.

## The test

I am comparing radar change at the 41 burned communities in 2024 with radar change at
the same places over the same weeks of 2021 and 2020, before the war. If radar is useful,
they should look more changed in the year they burned. The usual score
for how well a measure separates two groups is the AUC: 0.5 is a coin flip, 1.0 is
perfect. <!-- not a claim -->

I wrote the rules down before touching any real data.[^6] The main ones:

- Sentinel-1 should separate burned villages from the same villages in earlier years, in the dry season
  with an AUC of at least 0.70. Below that, I will say it failed. <!-- not a claim -->
- It should do worse in the rainy season, when wet soil and growing plants change the
  whole scene.
- For events after NISAR's data began, L-band coherence (a measure of whether the
  ground stayed physically the same between two passes) should beat Sentinel-1 in the
  rainy season.

The pass marks, the grid, how many images count as enough: all of it is fixed in a
file in the repository, and a test fails if the code drifts from it. If I change
anything, the change goes in as a dated amendment with the reason, and the original
stays.

## A correction for rain

Rain changes everything a radar sees, not only burned places. Wet soil and green grass
shift the signal across a whole landscape. So a pass mark set in the dry months could
flag healthy villages in the wet ones. I added a second, clearly labelled score that
subtracts the change in the land around each village. It is a method choice made before
looking. It does not replace the rules above, and only real images can show whether it
helps.[^7]
<!-- not a claim -->

## What I will publish, and what I will not

I will publish the overall result: how many villages, the AUC, how often it caught a
burned village and how often it raised a false alarm, by season. If a group is smaller
than five, the code holds it back.

I will not publish the location of any village, any map, or any score for a single
village. If radar flags a place that no monitor has reported, I will not announce it. A
free detector that finds villages is also a detector that finds people. This work is
meant to help the people documenting harm, not anyone looking for targets.

The code, the rules and a running critique of my own work are public.[^8] If you work
on this and see a mistake, I would like to hear it.

The real data came next, and the test failed: AUC 0.21 on the 39 villages that had enough
images. The next post in this series is about why [confirmed].[^9]

V.

[^1]: Yale Humanitarian Research Lab, "The Impact of Systematic Razing of Agricultural
    Communities around El-Fasher", 10 March 2026, covering 31 March to 12 June 2024.
    Sensors listed in the report: NASA FIRMS (VIIRS and MODIS), Planet, Airbus, Vantor
    and Sentinel-2. https://ysph.yale.edu/download-file/f2198498-1b4e-4e83-8abb-56055b36b73e/
[^2]: European Space Agency, "Sentinel-1: Facts and figures": Sentinel-1A launched
    3 April 2014, Sentinel-1C on 5 December 2024, radar at 5.405 GHz (C-band); the
    page says Sentinel-1B's mission ended in 2022.
    https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Facts_and_figures
    Accessed 16 December 2026.
[^3]: NASA Earthdata, "NISAR L-band data released, expanding the record of surface
    changes": release began 20 July 2026 for observations from 17 June 2026, about
    25 cm wavelength, the same places twice every 12 days.
    https://www.earthdata.nasa.gov/news/nisar-l-band-data-released-expanding-record-surface-changes
    and ASF, "NISAR L-Band Data Now Publicly Available",
    https://asf.alaska.edu/notices/nisar-l-band-data-now-publicly-available/
    Both accessed 16 December 2026.
[^4]: Ollie Ballinger, "Open Access Battle Damage Detection via Pixel-Wise T-Test on
    Sentinel-1 Imagery", arXiv:2405.06323, May 2024. Tested on twelve cities; AUC 0.88
    in Ukraine.
    https://arxiv.org/abs/2405.06323 Accessed 16 December 2026.
[^5]: The novelty check, with every source searched and its label:
    `research/2026-12-15-sudan-radar-novelty-check.md` in
    https://github.com/VaishGajaraj/nightjar . The Khartoum coverage gap is from
    Jiashu Hu's Purdue poster (fall 2026),
    https://docs.lib.purdue.edu/purduepolygradsymposium/2026fall/presentations/1
[^6]: Pre-registration, written 15 December 2026:
    `sudan_radar/docs/preregistration.md`.
[^7]: Amendment 1, 16 December 2026, in the same file.
[^8]: https://github.com/VaishGajaraj/nightjar
[^9]: `sudan_radar/results/radar_test/totals.csv` and `sudan_radar/docs/critique.md`.
