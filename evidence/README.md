# Chain of evidence

Every public claim in this repository has a record here, so that someone who has never met us can check it. Each record runs from the sentence to the original source:

1. **The claim**, and where we say it.
2. **Each number**, and the exact cell in the saved file it comes from. A script works it out again every time the repository changes.
3. **The saved file**: the command that made it, the day, and what happened the last time it was run again.
4. **The original source**: its web address and the day we read it.
5. **A second check** by a separate method or a separate copy of the data. Where there is none, the record says "one method only".
6. **What else would give the same number**, for every claim on a page, and whether that is ruled out, partly ruled out or open.
7. **What a percentage is a share of**, and what it leaves out.
8. **What is still uncertain.**

`python tools/evidence.py check` runs on every change. It stops a new finding from going in without its record, and it stops a number that no longer comes out of its file. It can't tell whether the original source is right, and it can't read numbers written as words, such as "a quarter". A person has to check those.

`python tools/withdrawn_wording.py` runs too. It keeps a list of sentences we took back, and stops them from being used anywhere else.

This page is written by a script from the `.json` files in this folder. Change those, not this page.

There are 89 claims here. 37 of them rest on one method only, and each says so.

| Claim | State | Second check | Could something else give this number? |
|---|---|---|---|
| [One $554M military record for the Philippines, booked in September 2024, makes the fall look bigger: without it the fall is 33%, or 48% without the Compact states.](#one-554m-military-record-for-the-philippines-booked-in-september-2024-makes-the-fall-look-bigger-without-it-the-fall-is-33-or-48-without-the-compact-states) | Holds | yes | ruled out |
| [The aid research rests on 294 sourced claims. All have been opened a second time at their source; 85 had a detail wrong at some point and were rewritten, and 15 were withdrawn because they rested on a leaked list.](#the-aid-research-rests-on-294-sourced-claims-all-have-been-opened-a-second-time-at-their-source-85-had-a-detail-wrong-at-some-point-and-were-rewritten-and-15-were-withdrawn-because-they-rested-on-a-leaked-list) | Corrected | no | not asked yet |
| [We found no sign that China filled the gap left by the 2025 US cuts in the Asia-Pacific.](#we-found-no-sign-that-china-filled-the-gap-left-by-the-2025-us-cuts-in-the-asia-pacific) | Corrected | yes | not asked yet |
| [After the March 2025 Myanmar earthquake the US promised $9M and sent three USAID staff, who got notice that their jobs were ending; about ten days after the quake no full US disaster team was there.](#after-the-march-2025-myanmar-earthquake-the-us-promised-9m-and-sent-three-usaid-staff-who-got-notice-that-their-jobs-were-ending-about-ten-days-after-the-quake-no-full-us-disaster-team-was-there) | Corrected | yes | not asked yet |
| [The broken satellite opened North Korea's radar gap: 23% of the country went dark in early 2022. From July 2022 it was 66%, and about two thirds of that dark land had been covered in 2021 by the satellite that kept working. In China that share was at most 41%.](#the-broken-satellite-opened-north-koreas-radar-gap-23-of-the-country-went-dark-in-early-2022-from-july-2022-it-was-66-and-about-two-thirds-of-that-dark-land-had-been-covered-in-2021-by-the-satellite-that-kept-working-in-china-that-share-was-at-most-41) | Corrected | yes | not asked yet |
| [From 2022 to 2024 an average of 47% of North Korea and 12% of China got fewer than three free radar passes a quarter, against none and 0.3% in 2019 to 2021.](#from-2022-to-2024-an-average-of-47-of-north-korea-and-12-of-china-got-fewer-than-three-free-radar-passes-a-quarter-against-none-and-03-in-2019-to-2021) | Holds | yes | not asked yet |
| [Of 176 countries, only North Korea went from fully covered when one satellite flew alone in early 2016 (0% dark) to more than a quarter dark when one flew alone in 2023 (58%).](#of-176-countries-only-north-korea-went-from-fully-covered-when-one-satellite-flew-alone-in-early-2016-0-dark-to-more-than-a-quarter-dark-when-one-flew-alone-in-2023-58) | Holds | no | not asked yet |
| [In every quarter from 2022 to early 2025, 59% to 64% of Russia got fewer than three free radar passes. Counting only the mode used on land, it was 76% to 79% in NASA's copy.](#in-every-quarter-from-2022-to-early-2025-59-to-64-of-russia-got-fewer-than-three-free-radar-passes-counting-only-the-mode-used-on-land-it-was-76-to-79-in-nasas-copy) | Holds | yes | not asked yet |
| [China had more people where free radar was dark than any other country in every year from 2022 to 2025: 79 million in an average quarter of 2023, or 5.6% of its people. By the second half of 2025 it held more than four fifths of the 38 million people still in the dark.](#china-had-more-people-where-free-radar-was-dark-than-any-other-country-in-every-year-from-2022-to-2025-79-million-in-an-average-quarter-of-2023-or-56-of-its-people-by-the-second-half-of-2025-it-held-more-than-four-fifths-of-the-38-million-people-still-in-the-dark) | Holds | yes | open |
| [In an average quarter of 2023, 58% of North Korea's people, about 15 million, lived where free radar was dark. Pyongyang got no pass from 12 December 2021 to 23 July 2025.](#in-an-average-quarter-of-2023-58-of-north-koreas-people-about-15-million-lived-where-free-radar-was-dark-pyongyang-got-no-pass-from-12-december-2021-to-23-july-2025) | Holds | yes | not asked yet |
| [About half of the South China Sea's map squares got fewer than three free radar passes a quarter, 53% on average in 2019 to 2021 and 52% in 2022 to 2024. Around the Spratly Islands it was 79%, and around the Paracels 98% to 100%. The North Sea was never dark.](#about-half-of-the-south-china-seas-map-squares-got-fewer-than-three-free-radar-passes-a-quarter-53-on-average-in-2019-to-2021-and-52-in-2022-to-2024-around-the-spratly-islands-it-was-79-and-around-the-paracels-98-to-100-the-north-sea-was-never-dark) | Holds | yes | partly |
| [The radar forecast for 17 December 2026 to 3 January 2027 failed for North Korea and China. After nine days, 27 of the 51 squares it said North Korea would lose already had a pass, and 624 of 1,009 in China.](#the-radar-forecast-for-17-december-2026-to-3-january-2027-failed-for-north-korea-and-china-after-nine-days-27-of-the-51-squares-it-said-north-korea-would-lose-already-had-a-pass-and-624-of-1009-in-china) | A test that failed, reported as failed | no | not asked yet |
| [In November 2026 ESA's plans and the archive agreed closely in 50 countries on how much land got no pass. North Korea was the furthest apart: 26% planned, 24% found.](#in-november-2026-esas-plans-and-the-archive-agreed-closely-in-50-countries-on-how-much-land-got-no-pass-north-korea-was-the-furthest-apart-26-planned-24-found) | Weak: read the doubts | no | not asked yet |
| [NOAA's fire product flagged 23 of the 41 North Darfur villages Yale confirmed burned (56%), against 1 of 135 other villages 2 to 10 km away in the same weeks. In Kutum it flagged 8 of 14 (57%), against none of 26. The 56% is likely too high for burnings in general.](#noaas-fire-product-flagged-23-of-the-41-north-darfur-villages-yale-confirmed-burned-56-against-1-of-135-other-villages-2-to-10-km-away-in-the-same-weeks-in-kutum-it-flagged-8-of-14-57-against-none-of-26-the-56-is-likely-too-high-for-burnings-in-general) | Holds | no | partly |
| [Cloud does not explain why the fire satellites missed the other villages: the ground was clear on most passes.](#cloud-does-not-explain-why-the-fire-satellites-missed-the-other-villages-the-ground-was-clear-on-most-passes) | Corrected | yes | open |
| [Europe's free radar did not pick out the 41 burned villages. 39 could be scored, none passed the mark set in advance, and the score was 0.20 where 0.5 is a coin flip and 0.70 was needed.](#europes-free-radar-did-not-pick-out-the-41-burned-villages-39-could-be-scored-none-passed-the-mark-set-in-advance-and-the-score-was-020-where-05-is-a-coin-flip-and-070-was-needed) | A test that failed, reported as failed | no | not asked yet |
| [After the failed test, one number stood out: in 23 of 37 burned villages one kind of radar echo fell against the land around them, against 8 and 5 of 39 in two years without burning.](#after-the-failed-test-one-number-stood-out-in-23-of-37-burned-villages-one-kind-of-radar-echo-fell-against-the-land-around-them-against-8-and-5-of-39-in-two-years-without-burning) | Weak: read the doubts | no | not asked yet |
| [Europe's free radar took no images of Khartoum in 2023 and 2024. The first after the war began was on 6 April 2025.](#europes-free-radar-took-no-images-of-khartoum-in-2023-and-2024-the-first-after-the-war-began-was-on-6-april-2025) | Holds | no | not asked yet |
| [Yale's Humanitarian Research Lab found that 41 farming communities near El Fasher were razed between 31 March and 12 June 2024.](#yales-humanitarian-research-lab-found-that-41-farming-communities-near-el-fasher-were-razed-between-31-march-and-12-june-2024) | Holds | no | not asked yet |
| [Open flight tracking can rarely tell whether GPS was being jammed in a crisis country: in the middle country-quarter, 2% of the land planes flew over could be judged, against 100% in the middle one in the EU, Norway and Iceland, and 282 of 323 crisis country-quarters were below half.](#open-flight-tracking-can-rarely-tell-whether-gps-was-being-jammed-in-a-crisis-country-in-the-middle-country-quarter-2-of-the-land-planes-flew-over-could-be-judged-against-100-in-the-middle-one-in-the-eu-norway-and-iceland-and-282-of-323-crisis-country-quarters-were-below-half) | Holds | yes | partly |
| [A second network gives the same picture. On the same 12 days of 2025, OpenSky heard enough planes over 9% of flown land in the middle crisis country-quarter and 100% in the middle European one. 92 of 117 crisis country-quarters were below half.](#a-second-network-gives-the-same-picture-on-the-same-12-days-of-2025-opensky-heard-enough-planes-over-9-of-flown-land-in-the-middle-crisis-country-quarter-and-100-in-the-middle-european-one-92-of-117-crisis-country-quarters-were-below-half) | Holds | yes | not asked yet |
| [In July to September 2026, none of the land planes flew over could be judged in 17 crisis countries, among them Sudan, Ethiopia, Afghanistan and Nigeria.](#in-july-to-september-2026-none-of-the-land-planes-flew-over-could-be-judged-in-17-crisis-countries-among-them-sudan-ethiopia-afghanistan-and-nigeria) | Holds | no | not asked yet |
| [Among the 15 countries where planes most often reported a poor GPS position, 12 in 2024, 10 in 2025 and 8 in 2026 lie in regions Europe's air safety agency names for GPS interference.](#among-the-15-countries-where-planes-most-often-reported-a-poor-gps-position-12-in-2024-10-in-2025-and-8-in-2026-lie-in-regions-europes-air-safety-agency-names-for-gps-interference) | Weak: read the doubts | yes | not asked yet |
| [Sudan, Chad, Libya and South Sudan were dark to both free radar and open flight tracking in all 5 quarters from January 2024 to March 2025, and Colombia in the first 2. All 22 radar-dark country-quarters were dark to flight tracking too, but flight tracking was dark in 370 of all 396, so the overlap is expected.](#sudan-chad-libya-and-south-sudan-were-dark-to-both-free-radar-and-open-flight-tracking-in-all-5-quarters-from-january-2024-to-march-2025-and-colombia-in-the-first-2-all-22-radar-dark-country-quarters-were-dark-to-flight-tracking-too-but-flight-tracking-was-dark-in-370-of-all-396-so-the-overlap-is-expected) | Corrected | no | not asked yet |
| [A list of 39 dated decisions that limited, delayed or changed what satellites could show the public, each with its source.](#a-list-of-39-dated-decisions-that-limited-delayed-or-changed-what-satellites-could-show-the-public-each-with-its-source) | Corrected | no | not asked yet |
| [US rules let the government order imaging companies to stop collecting or sharing for a time. As of November 2023 and May 2026 it was reported never to have formally used that power.](#us-rules-let-the-government-order-imaging-companies-to-stop-collecting-or-sharing-for-a-time-as-of-november-2023-and-may-2026-it-was-reported-never-to-have-formally-used-that-power) | Holds | yes | not asked yet |
| [In April 2026 Planet told customers that the US government had asked all satellite image providers to hold back images of Iran and the wider conflict area with no end date.](#in-april-2026-planet-told-customers-that-the-us-government-had-asked-all-satellite-image-providers-to-hold-back-images-of-iran-and-the-wider-conflict-area-with-no-end-date) | Holds | yes | not asked yet |
| [Planet lifted some of its limits on 1 July 2026, mainly over Iran. Most of the hold over the Gulf was still in place in late August.](#planet-lifted-some-of-its-limits-on-1-july-2026-mainly-over-iran-most-of-the-hold-over-the-gulf-was-still-in-place-in-late-august) | Corrected | no | not asked yet |
| [In March 2025 the US suspended Ukraine's accounts in a US-paid portal for commercial satellite images. Users said access was back by 12 March.](#in-march-2025-the-us-suspended-ukraines-accounts-in-a-us-paid-portal-for-commercial-satellite-images-users-said-access-was-back-by-12-march) | Holds | yes | not asked yet |
| [In January 2023 the US sanctioned a Chinese firm, its Luxembourg arm and Russian firms over satellite images of Ukraine.](#in-january-2023-the-us-sanctioned-a-chinese-firm-its-luxembourg-arm-and-russian-firms-over-satellite-images-of-ukraine) | Holds | yes | not asked yet |
| [In May 2024 Ukraine's defence ministry said one large satellite company, not named, was willing to sign a memorandum to limit images of Ukraine.](#in-may-2024-ukraines-defence-ministry-said-one-large-satellite-company-not-named-was-willing-to-sign-a-memorandum-to-limit-images-of-ukraine) | Corrected | yes | not asked yet |
| [In July 2024 the Finnish firm ICEYE said images related to Ukraine are not shared with hostile countries.](#in-july-2024-the-finnish-firm-iceye-said-images-related-to-ukraine-are-not-shared-with-hostile-countries) | Holds | yes | not asked yet |
| [In April 2025 the US State Department accused a Chinese satellite firm of supporting Houthi attacks. The firm denied it.](#in-april-2025-the-us-state-department-accused-a-chinese-satellite-firm-of-supporting-houthi-attacks-the-firm-denied-it) | Corrected | yes | not asked yet |
| [In May 2026 Chinese state media reported a first security review for exporting satellite image data, in Hainan.](#in-may-2026-chinese-state-media-reported-a-first-security-review-for-exporting-satellite-image-data-in-hainan) | Holds | no | not asked yet |
| [In May 2026 the US sanctioned three Chinese firms over satellite images and Iran. One was listed for publishing open-source images of US military activity.](#in-may-2026-the-us-sanctioned-three-chinese-firms-over-satellite-images-and-iran-one-was-listed-for-publishing-open-source-images-of-us-military-activity) | Holds | yes | not asked yet |
| [China's 2017 mapping law lets foreigners survey there only with approval from the civil and military mapping offices.](#chinas-2017-mapping-law-lets-foreigners-survey-there-only-with-approval-from-the-civil-and-military-mapping-offices) | Holds | yes | not asked yet |
| [In May 2026 Taiwan's digital ministry said it had settled with the defence ministry to mask images of sensitive military sites, and met Apple, Google and Microsoft about it.](#in-may-2026-taiwans-digital-ministry-said-it-had-settled-with-the-defence-ministry-to-mask-images-of-sensitive-military-sites-and-met-apple-google-and-microsoft-about-it) | Holds | yes | not asked yet |
| [In 2018 the public could follow 69 days at sea for every hundred fishing days that the Pacific tuna belt's net boats reported. By 2024 it was 18.](#in-2018-the-public-could-follow-69-days-at-sea-for-every-hundred-fishing-days-that-the-pacific-tuna-belts-net-boats-reported-by-2024-it-was-18) | Holds | no | not asked yet |
| [In 2024, 93% of the tuna fishing hours that could be tracked in the Pacific tuna belt happened in places where Europe's free radar took no picture all year.](#in-2024-93-of-the-tuna-fishing-hours-that-could-be-tracked-in-the-pacific-tuna-belt-happened-in-places-where-europes-free-radar-took-no-picture-all-year) | Holds | yes | not asked yet |
| [Of 9,746 times in 2017 to 2019 when a fishing boat in the Pacific tuna belt had probably switched its tracker off, a radar picture covered its likely path 2.2% of the time.](#of-9746-times-in-2017-to-2019-when-a-fishing-boat-in-the-pacific-tuna-belt-had-probably-switched-its-tracker-off-a-radar-picture-covered-its-likely-path-22-of-the-time) | Holds | no | not asked yet |
| [Of the war deaths UCDP could tie to a known place, 1% to 6% a year from 2022 to 2025 happened where free radar was dark.](#of-the-war-deaths-ucdp-could-tie-to-a-known-place-1-to-6-a-year-from-2022-to-2025-happened-where-free-radar-was-dark) | Holds | no | open |
| [Counting every war death UCDP recorded, with a known place or not, at least 6 in 10 happened where free radar was looking, in every year from 2022 to 2025.](#counting-every-war-death-ucdp-recorded-with-a-known-place-or-not-at-least-6-in-10-happened-where-free-radar-was-looking-in-every-year-from-2022-to-2025) | Holds | yes | ruled out |
| [In 2024, 90% of the war deaths recorded at a known place in Sudan happened where free radar was dark. It was 17% in 2023 and 8% in 2025.](#in-2024-90-of-the-war-deaths-recorded-at-a-known-place-in-sudan-happened-where-free-radar-was-dark-it-was-17-in-2023-and-8-in-2025) | Holds | yes | ruled out |
| [Of the war deaths UCDP could tie to a known place, Sudan holds 85% of those from 2022 to 2024 that fell where free radar was dark.](#of-the-war-deaths-ucdp-could-tie-to-a-known-place-sudan-holds-85-of-those-from-2022-to-2024-that-fell-where-free-radar-was-dark) | Corrected | no | open |
| [From 2022 to 2025, 53% of Sudan's 1,411 recorded single-day events had no free radar image of their place within 120 days. In 2024 it was 88%.](#from-2022-to-2025-53-of-sudans-1411-recorded-single-day-events-had-no-free-radar-image-of-their-place-within-120-days-in-2024-it-was-88) | Holds | no | partly |
| [Among 36 crisis countries there were seven spells when at least 25% of a country's land was dark. Sudan, Chad, Libya and South Sudan each had one from 2022 Q1 to 2025 Q1. Sudan's worst quarter was 91% dark.](#among-36-crisis-countries-there-were-seven-spells-when-at-least-25-of-a-countrys-land-was-dark-sudan-chad-libya-and-south-sudan-each-had-one-from-2022-q1-to-2025-q1-sudans-worst-quarter-was-91-dark) | Holds | yes | ruled out |
| [In 2023 and 2024 free radar took 0 images of Khartoum. The same archive holds 222 images of Kyiv from those two years.](#in-2023-and-2024-free-radar-took-0-images-of-khartoum-the-same-archive-holds-222-images-of-kyiv-from-those-two-years) | Corrected | yes | not asked yet |
| [In 2024, while El Fasher was under siege, Microsoft's copy of the archive got no free radar image of the city.](#in-2024-while-el-fasher-was-under-siege-microsofts-copy-of-the-archive-got-no-free-radar-image-of-the-city) | Corrected | no | not asked yet |
| [Withdrawn: one row of the access ledger, because it rested on a leaked document.](#withdrawn-one-row-of-the-access-ledger-because-it-rested-on-a-leaked-document) | Withdrawn | no | not asked yet |
| [Withdrawn: a row repeating a claim that the 2026 hold was enforced through shutter control.](#withdrawn-a-row-repeating-a-claim-that-the-2026-hold-was-enforced-through-shutter-control) | Withdrawn | no | not asked yet |
| [New US aid promises to 26 Asia-Pacific countries fell 39% in the 2025 budget year, to $2,011M from an average of $3,299M in the two years before.](#new-us-aid-promises-to-26-asia-pacific-countries-fell-39-in-the-2025-budget-year-to-2011m-from-an-average-of-3299m-in-the-two-years-before) | Holds | no | partly |
| [Without the three Compact states (Micronesia, the Marshall Islands and Palau), new US aid promises to the region fell 54%.](#without-the-three-compact-states-micronesia-the-marshall-islands-and-palau-new-us-aid-promises-to-the-region-fell-54) | Holds | no | partly |
| [Among the named kinds of aid to the region, health fell least (13%), while environment (88%), democracy and governance (81%) and education (77%) fell most.](#among-the-named-kinds-of-aid-to-the-region-health-fell-least-13-while-environment-88-democracy-and-governance-81-and-education-77-fell-most) | Holds | no | partly |
| [For the 2026 budget year, agencies had reported $71M of new promises to these countries, in entries that run to June 2026 at the latest.](#for-the-2026-budget-year-agencies-had-reported-71m-of-new-promises-to-these-countries-in-entries-that-run-to-june-2026-at-the-latest) | Corrected | no | open |
| [In ForeignAssistance.gov's own data, USAID's new obligations in the 2025 budget year, against the average of the two years before, fell 98% in Nepal, 92% in Burma, 88% in the Philippines, 81% in Laos and Papua New Guinea, 77% in Sri Lanka, 66% in Cambodia, 64% in Indonesia, 54% in Bangladesh and 25% in Vietnam.](#in-foreignassistancegovs-own-data-usaids-new-obligations-in-the-2025-budget-year-against-the-average-of-the-two-years-before-fell-98-in-nepal-92-in-burma-88-in-the-philippines-81-in-laos-and-papua-new-guinea-77-in-sri-lanka-66-in-cambodia-64-in-indonesia-54-in-bangladesh-and-25-in-vietnam) | Corrected | no | not asked yet |
| [GAO counted about 13,600 USAID staff in January 2025 and 241 in April 2026, and about 6,780 of 7,510 awards ended, while Congress kept foreign aid money for 2026 near the old level ($35.0B, down 3.6%).](#gao-counted-about-13600-usaid-staff-in-january-2025-and-241-in-april-2026-and-about-6780-of-7510-awards-ended-while-congress-kept-foreign-aid-money-for-2026-near-the-old-level-350b-down-36) | Holds | no | not asked yet |
| [After the coups in Thailand (2006 and 2014) and Fiji (2006), US military aid came back once the State Department certified an elected government.](#after-the-coups-in-thailand-2006-and-2014-and-fiji-2006-us-military-aid-came-back-once-the-state-department-certified-an-elected-government) | Corrected | no | not asked yet |
| [From 2022 to early 2025, 21% to 25% of the world's land outside Antarctica got fewer than three free radar passes a quarter, against 0.7% to 2.9% in 2019 to 2021.](#from-2022-to-early-2025-21-to-25-of-the-worlds-land-outside-antarctica-got-fewer-than-three-free-radar-passes-a-quarter-against-07-to-29-in-2019-to-2021) | Corrected | yes | ruled out |
| [Most of the land that was dark from 2022 to early 2025 got no free radar image at all in the quarter, not just one or two.](#most-of-the-land-that-was-dark-from-2022-to-early-2025-got-no-free-radar-image-at-all-in-the-quarter-not-just-one-or-two) | Holds | yes | ruled out |
| [Of the land that was dark in July to September 2023, 92% had been covered in the same months of 2021 only with the help of Sentinel-1B, the satellite that failed on 23 December 2021.](#of-the-land-that-was-dark-in-july-to-september-2023-92-had-been-covered-in-the-same-months-of-2021-only-with-the-help-of-sentinel-1b-the-satellite-that-failed-on-23-december-2021) | Holds | yes | partly |
| [In 30 European countries, not one map square went dark in any quarter from 2022 to early 2025.](#in-30-european-countries-not-one-map-square-went-dark-in-any-quarter-from-2022-to-early-2025) | Holds | yes | not asked yet |
| [From 2022 to 2024, 352 million to 383 million people in an average quarter, 4.5% to 4.9% of everyone, lived where free radar took fewer than three pictures. In early 2025 it was 3.9%, and by the second half of 2025 it was 0.5%.](#from-2022-to-2024-352-million-to-383-million-people-in-an-average-quarter-45-to-49-of-everyone-lived-where-free-radar-took-fewer-than-three-pictures-in-early-2025-it-was-39-and-by-the-second-half-of-2025-it-was-05) | Holds | yes | ruled out |
| [Rio de Janeiro got no free radar picture from 14 April 2022 to 10 October 2024, two and a half years.](#rio-de-janeiro-got-no-free-radar-picture-from-14-april-2022-to-10-october-2024-two-and-a-half-years) | Corrected | yes | not asked yet |
| [Five Pacific states, the Marshall Islands, Tuvalu, Nauru, Niue and the Cook Islands, got no free radar pictures in almost any quarter since 2019.](#five-pacific-states-the-marshall-islands-tuvalu-nauru-niue-and-the-cook-islands-got-no-free-radar-pictures-in-almost-any-quarter-since-2019) | Holds | yes | ruled out |
| [Guam went from 75% dark in 2019 to 2021 to 100% in 2022 to 2024, Micronesia from 33% to 100%, and the Northern Mariana Islands from 9% to 69%.](#guam-went-from-75-dark-in-2019-to-2021-to-100-in-2022-to-2024-micronesia-from-33-to-100-and-the-northern-mariana-islands-from-9-to-69) | Corrected | yes | partly |
| [In 2022 to 2024 an average of 1% of Japan and 7% of South Korea got fewer than three free radar passes a quarter. The averages hide Okinawa, where the main city got 5 passes in those three years, and one quarter when South Korea was 31% dark.](#in-2022-to-2024-an-average-of-1-of-japan-and-7-of-south-korea-got-fewer-than-three-free-radar-passes-a-quarter-the-averages-hide-okinawa-where-the-main-city-got-5-passes-in-those-three-years-and-one-quarter-when-south-korea-was-31-dark) | Corrected | yes | open |
| [When Sentinel-1B failed, the waters around the Solomon Islands lost the most, from 54% dark to 99%. Around Guam it went from 73% to 90%.](#when-sentinel-1b-failed-the-waters-around-the-solomon-islands-lost-the-most-from-54-dark-to-99-around-guam-it-went-from-73-to-90) | Holds | yes | partly |
| [At their worst quarter from 2022 to 2024, 56% of Guyana, 42% of Venezuela, 33% of Angola and 28% of Colombia got fewer than three free radar passes and fewer than three days with a clear Sentinel-2 photo. Counting free Landsat photos too, the worst quarters are 53%, 21%, 11% and 16%. Sudan, Chad and Libya lost radar over about half or more of their land but kept clear photos.](#at-their-worst-quarter-from-2022-to-2024-56-of-guyana-42-of-venezuela-33-of-angola-and-28-of-colombia-got-fewer-than-three-free-radar-passes-and-fewer-than-three-days-with-a-clear-sentinel-2-photo-counting-free-landsat-photos-too-the-worst-quarters-are-53-21-11-and-16-sudan-chad-and-libya-lost-radar-over-about-half-or-more-of-their-land-but-kept-clear-photos) | Corrected | yes | open |
| [From July to September 2026, NISAR looked at almost all the land of all 36 crisis countries. No country had more than 0.2% of its land below three looks.](#from-july-to-september-2026-nisar-looked-at-almost-all-the-land-of-all-36-crisis-countries-no-country-had-more-than-02-of-its-land-below-three-looks) | Holds | no | open |
| [Even with every clue a perfect analyst could name, a clue search over open maps left one possible site for 8% to 22% of verified events with a mapped clue, and ten or fewer for 28% to 71%, depending on the city.](#even-with-every-clue-a-perfect-analyst-could-name-a-clue-search-over-open-maps-left-one-possible-site-for-8-to-22-of-verified-events-with-a-mapped-clue-and-ten-or-fewer-for-28-to-71-depending-on-the-city) | Holds | no | partly |
| [Free radar could not show whether Darfur's fields were planted. From 2019 to 2021 its signal moved the same way as the harvest in 7 of 10 state-years, but nearby grass, shrub and bare ground moved with the fields in all 10.](#free-radar-could-not-show-whether-darfurs-fields-were-planted-from-2019-to-2021-its-signal-moved-the-same-way-as-the-harvest-in-7-of-10-state-years-but-nearby-grass-shrub-and-bare-ground-moved-with-the-fields-in-all-10) | Corrected | yes | open |
| [Two free rainfall records showed no sign of disagreeing more after armed groups took hold: disagreement rose in 3 of 5 areas, with a mean change of +0.000. The tests set in advance did not pass.](#two-free-rainfall-records-showed-no-sign-of-disagreeing-more-after-armed-groups-took-hold-disagreement-rose-in-3-of-5-areas-with-a-mean-change-of-0000-the-tests-set-in-advance-did-not-pass) | A test that failed, reported as failed | yes | open |
| [In central and northern Mali, the open rain-gauge record fell from about 165 gauge-days a season before 2012 to about 38 after. Five of the area's six stations stopped.](#in-central-and-northern-mali-the-open-rain-gauge-record-fell-from-about-165-gauge-days-a-season-before-2012-to-about-38-after-five-of-the-areas-six-stations-stopped) | Corrected | yes | partly |
| [Adding all flown land together, 7% to 15% could be judged in the 36 crisis countries in each quarter, against 84% to 93% in the EU, Norway and Iceland.](#adding-all-flown-land-together-7-to-15-could-be-judged-in-the-36-crisis-countries-in-each-quarter-against-84-to-93-in-the-eu-norway-and-iceland) | Holds | yes | not asked yet |
| [A test written down first, that at least 90% of flown land could be judged in every Copernicus country in every quarter, failed: 66 of 345 country-quarters fell short, with Finland and Sweden short in all 12 quarters.](#a-test-written-down-first-that-at-least-90-of-flown-land-could-be-judged-in-every-copernicus-country-in-every-quarter-failed-66-of-345-country-quarters-fell-short-with-finland-and-sweden-short-in-all-12-quarters) | A test that failed, reported as failed | yes | not asked yet |
| [A test written down first, that jamming makes open flight tracking hear at least 2 points less of the traffic in the typical map square, failed: across 284 squares the middle difference was zero, 142 squares were lower and 108 higher.](#a-test-written-down-first-that-jamming-makes-open-flight-tracking-hear-at-least-2-points-less-of-the-traffic-in-the-typical-map-square-failed-across-284-squares-the-middle-difference-was-zero-142-squares-were-lower-and-108-higher) | A test that failed, reported as failed | no | not asked yet |
| [A second test written down first, judging each day from the eight squares around it, also failed: across 293 squares the middle difference was zero, 138 were lower, p 0.94.](#a-second-test-written-down-first-judging-each-day-from-the-eight-squares-around-it-also-failed-across-293-squares-the-middle-difference-was-zero-138-were-lower-p-094) | A test that failed, reported as failed | no | not asked yet |
| [A third test written down first, that planes at cruising height drop out at least twice as often on jammed days, failed: across 269 squares the middle rate was 1.05 times as high, with 139 squares higher.](#a-third-test-written-down-first-that-planes-at-cruising-height-drop-out-at-least-twice-as-often-on-jammed-days-failed-across-269-squares-the-middle-rate-was-105-times-as-high-with-139-squares-higher) | A test that failed, reported as failed | no | not asked yet |
| [While Planet held back images of Iran and the Gulf in March and April 2026, Europe's free archives over the same box did not drop: 1,439 radar images and 10,117 camera images, against 1,176 and 10,014 a year before, on all 61 days both years.](#while-planet-held-back-images-of-iran-and-the-gulf-in-march-and-april-2026-europes-free-archives-over-the-same-box-did-not-drop-1439-radar-images-and-10117-camera-images-against-1176-and-10014-a-year-before-on-all-61-days-both-years) | Holds | no | not asked yet |
| [A list of 36 published tests of how often a rescue search misses someone, each with its source.](#a-list-of-36-published-tests-of-how-often-a-rescue-search-misses-someone-each-with-its-source) | Corrected | yes | not asked yet |
| [Of the 13 listed tests of a camera or software looking for someone already in the water, 1 gives a wave height and 2 knew the true position without relying on the picture. Neither of those 2 says how often the person was missed.](#of-the-13-listed-tests-of-a-camera-or-software-looking-for-someone-already-in-the-water-1-gives-a-wave-height-and-2-knew-the-true-position-without-relying-on-the-picture-neither-of-those-2-says-how-often-the-person-was-missed) | Corrected | yes | not asked yet |
| [All 7 listed tests of human eyes over water, run by the US Coast Guard between 1978 and 2005, give the wave height and publish the misses.](#all-7-listed-tests-of-human-eyes-over-water-run-by-the-us-coast-guard-between-1978-and-2005-give-the-wave-height-and-publish-the-misses) | Holds | yes | not asked yet |
| [In Ukraine the median wait for a free radar image was 2 days, and in Sudan the median wait for a free photo with 30% cloud or less was 2 days, from 2022 to 2025.](#in-ukraine-the-median-wait-for-a-free-radar-image-was-2-days-and-in-sudan-the-median-wait-for-a-free-photo-with-30-cloud-or-less-was-2-days-from-2022-to-2025) | Holds | no | open |
| [Sentinel-1B stopped working on 23 December 2021 and Sentinel-1C's data opened on 26 March 2025. The four long dark spells start and end with those dates.](#sentinel-1b-stopped-working-on-23-december-2021-and-sentinel-1cs-data-opened-on-26-march-2025-the-four-long-dark-spells-start-and-end-with-those-dates) | Corrected | yes | partly |
| [The first free radar image of Khartoum after the war began was taken on 6 April 2025 by Sentinel-1C.](#the-first-free-radar-image-of-khartoum-after-the-war-began-was-taken-on-6-april-2025-by-sentinel-1c) | Holds | no | not asked yet |
| [In the last quarter of 2024, 70% of Libya's land was dark to free radar. Sabha got 52 images in 2021, all from Sentinel-1B, and 0 from 2022 to 2024.](#in-the-last-quarter-of-2024-70-of-libyas-land-was-dark-to-free-radar-sabha-got-52-images-in-2021-all-from-sentinel-1b-and-0-from-2022-to-2024) | Corrected | yes | not asked yet |
| [For three years, about 82% of Sudan, 70% of Libya, 46% of Chad and 30% of South Sudan was dark to free radar.](#for-three-years-about-82-of-sudan-70-of-libya-46-of-chad-and-30-of-south-sudan-was-dark-to-free-radar) | Corrected | yes | not asked yet |
| [In the first half of 2016, with one satellite, 22% of Sudan got no radar image in an average quarter. In 2023, also with one satellite, 82% got none.](#in-the-first-half-of-2016-with-one-satellite-22-of-sudan-got-no-radar-image-in-an-average-quarter-in-2023-also-with-one-satellite-82-got-none) | Holds | no | not asked yet |
| [We found nobody who had already counted the radar gap over Sudan's war.](#we-found-nobody-who-had-already-counted-the-radar-gap-over-sudans-war) | Corrected | no | not asked yet |

## The most sensitive claims

### One $554M military record for the Philippines, booked in September 2024, makes the fall look bigger: without it the fall is 33%, or 48% without the Compact states.

**Holds.** Checked 2026-12-26: Found the single record in the raw file, worked the falls out again without it, and read the joint statement.

- **Where we say it:** [aid-asia-pacific](../site/views/aid-asia-pacific.json) page, [aid_rebuild/README.md](../aid_rebuild/README.md)
- **$554M:** [`aid_rebuild/fa_ledger/large_items.csv`](../aid_rebuild/fa_ledger/large_items.csv), `obligations` where country_code PHL, fiscal_year 2024
- **33%:** not worked out again: needs two files at once; worked out by hand today: 2,011 against 3,299 minus half of 554
- **48%:** not worked out again: needs two files at once; worked out by hand today: 1,226 against 2,644 minus half of 554
- **File** [`aid_rebuild/fa_ledger/large_items.csv`](../aid_rebuild/fa_ledger/large_items.csv): made 2026-12-23 with `curl -s https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv | python aid_rebuild/fa_ledger/extract_complete.py -`; rerun 2026-12-26: identical to the saved file
- **File** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv): made 2026-12-23 with `python aid_rebuild/fa_ledger/measure.py`; rerun 2026-12-26: identical to the saved file
- **Source:** [ForeignAssistance.gov, complete activity file (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv), read 2026-12-26 (downloaded in full; SHA-256 db909dd0..., the same as on 19 December. The website itself could not be reached; this is the server behind its download page)
- **Source:** [ForeignAssistance.gov, summary by country and kind of aid (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_usg_sector.csv), read 2026-12-26 (downloaded in full; SHA-256 462c27b5..., the same as on 19 December. It agrees with the complete file to the dollar)
- **Source:** [Joint statement of the US and the Philippines (30 July 2024)](https://www.pacom.mil/Media/News/News-Articles/Article/3856000/joint-statement-on-the-philippines-united-states-fourth-22-ministerial-dialogue/), read 2026-12-26 (read through a page-reading tool)
- **Second, separate check:** yes. The US and the Philippines said in public on 30 July 2024 that $500M of military money would come from a special 2024 law.
- **What else would give this number?** The record could be ordinary yearly money that happened to be booked late. **Ruled out.** The US and the Philippines announced $500M from a special 2024 law on 30 July 2024.
- **A share of what?** the same totals, with the one record taken out. Left out: nothing else.
- **Still uncertain:** The record is $554M in 2025 dollars and the public promise was $500M. We take them to be mostly the same money; the file does not say so.

### The aid research rests on 294 sourced claims. All have been opened a second time at their source; 85 had a detail wrong at some point and were rewritten, and 15 were withdrawn because they rested on a leaked list.

**Corrected.** Checked 2026-12-26: Opened the page behind every one of the 298 claims and compared each number, date, name and qualifier with it. Rewrote 61 claims in all that day, kept the old wording in the recheck log, and saved words from the page for every claim. On 27 December 15 claims that rested on a leaked list of ended awards were withdrawn and 11 official figures added.

- **Where we say it:** [aid_rebuild/README.md](../aid_rebuild/README.md)
- **294:** [`aid_rebuild/data/rechecks.json`](../aid_rebuild/data/rechecks.json), number of rows with `claim`
- **85:** not worked out again: claims whose recheck record keeps an 'original' wording in aid_rebuild/data/rechecks.json
- **15:** not worked out again: one line per withdrawn claim in aid_rebuild/data/withdrawn.jsonl, which this check can't open
- **File** [`aid_rebuild/data/claims.jsonl`](../aid_rebuild/data/claims.jsonl): made 2026-12-26 with `written by hand: one line per claim, with its web address and the words it rests on`; rerun 2026-12-26: opened the pages behind all 298 claims; 242 matched, 61 were rewritten (5 opened twice)
- **File** [`aid_rebuild/data/rechecks.json`](../aid_rebuild/data/rechecks.json): made 2026-12-26 with `written by hand: one record per claim opened a second time`; never rerun since
- **Source:** [The 208 pages listed in the claims file, each with its own web address](https://github.com/VaishGajaraj/nightjar/blob/main/aid_rebuild/data/claims.jsonl), read 2026-12-26 (all 298 claims opened on 26 December 2026 through a page-reading tool; the day of each reading is in data/rechecks.json)
- **Second, separate check:** none; one method only. On 26 December a new reader opened 117 of the claims (109 matched, 8 did not). The same day the other 181 were opened, plus 5 with no saved words: 133 matched and 53 said more than the page. None was wholly unsupported. The readers and the first writer used the same kind of tool.
- **Still uncertain:** Six of the 20 newest claims were wrong in a detail although each had passed this project's own second reading days before, and 53 of the last 186 opened needed rewriting. So a "passed" mark here is weaker than it sounds.
- **Still uncertain:** No claim records the day it was first read; the recheck log holds the day of the latest reading.
- **Still uncertain:** Pages were read through a tool that summarises them, often from a stored copy, and that quotes at most about 125 characters at a time. Saved words are what the tool returned.
- **Still uncertain:** A few pages were read on copies hosted elsewhere, not the publisher's own site; each claim's note says so.
- **Still uncertain:** About 89 claims rest on news or other secondary sources.

### We found no sign that China filled the gap left by the 2025 US cuts in the Asia-Pacific.

**Corrected.** Checked 2026-12-26: Opened the Lowy, CGD, Devex and AidData pages and checked which years each covers.

- **Where we say it:** [aid_rebuild/README.md](../aid_rebuild/README.md)
- **China is not filling the gap:** from [Lowy Institute, 2026 Southeast Asia Aid Map report, China chapter](https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/china-is-cutting-rather-than-stepping-into-the-gap)
- **File** [`aid_rebuild/data/claims.jsonl`](../aid_rebuild/data/claims.jsonl): made 2026-12-26 with `written by hand: one line per claim, with its web address and the words it rests on`; rerun 2026-12-26: opened the pages behind all 298 claims; 242 matched, 61 were rewritten (5 opened twice)
- **Source:** [Lowy Institute, 2026 Southeast Asia Aid Map report, China chapter](https://www.lowyinstitute.org/publications/2026-southeast-asia-aid-map-report/china-is-cutting-rather-than-stepping-into-the-gap), read 2026-12-26 (read through a page-reading tool)
- **Source:** [Center for Global Development on China and USAID (31 March 2025)](https://www.cgdev.org/blog/chinese-assistance-wont-replace-usaid-thats-problem), read 2026-12-26 (read through a page-reading tool)
- **Source:** [Devex, survey of 10 experts on China in Asia (4 December 2025)](https://www.devex.com/news/after-usaid-exit-china-hasn-t-moved-to-fill-asia-s-funding-gap-111405), read 2026-12-26 (read through a page-reading tool)
- **Second, separate check:** yes. Three separate writers agree: Lowy (its own database), CGD (March 2025) and Devex, whose 10 experts could not name a project in Asia where China directly replaced USAID money. Lowy's staff are also quoted by Devex.
- **Still uncertain:** We found no published total for what China paid out in 2025. Lowy's newest full year is 2024.
- **Still uncertain:** CGD wrote in March 2025, two months after the cuts began.
- **Still uncertain:** We used to say Lowy's 2026 Pacific report said it too. It does not discuss it; a Lowy article of November 2025 does.
- **Still uncertain:** We used to say "every quantitative source" agrees and named AidData. Its figures stop in 2023, so it can't speak to 2025. We also used to say China delivered far less than it promised in 2025; we found no figures for that.
- **Still uncertain:** China did pay for some things: cash, food and houses after disasters, and small grants for refugees.

### After the March 2025 Myanmar earthquake the US promised $9M and sent three USAID staff, who got notice that their jobs were ending; about ten days after the quake no full US disaster team was there.

**Corrected.** Checked 2026-12-26: Read the CSIS and Radio Free Asia pages again.

- **Where we say it:** [aid_rebuild/README.md](../aid_rebuild/README.md)
- **$9M:** from [CSIS on the US response to the Myanmar earthquake (7 April 2025)](https://www.csis.org/analysis/where-united-states-earthquake-myanmar-first-test-president-trumps-emergency-aid-cuts)
- **File** [`aid_rebuild/data/claims.jsonl`](../aid_rebuild/data/claims.jsonl): made 2026-12-26 with `written by hand: one line per claim, with its web address and the words it rests on`; rerun 2026-12-26: opened the pages behind all 298 claims; 242 matched, 61 were rewritten (5 opened twice)
- **Source:** [CSIS on the US response to the Myanmar earthquake (7 April 2025)](https://www.csis.org/analysis/where-united-states-earthquake-myanmar-first-test-president-trumps-emergency-aid-cuts), read 2026-12-26 (read through a page-reading tool)
- **Source:** [Radio Free Asia on aid after the Myanmar earthquake (11 April 2025)](https://rfa.org/english/myanmar/2025/04/11/china-aid-myanmar-earthquake/), read 2026-12-26 (read through a page-reading tool)
- **Second, separate check:** yes. Radio Free Asia also reports the $9M. Only CSIS reports the three staff and the missing team.
- **Still uncertain:** CSIS wrote on 7 April 2025, ten days after the quake. We did not find a source for what happened later.
- **Still uncertain:** We used to say "no US disaster team deployed", which was more than the source says.

### The broken satellite opened North Korea's radar gap: 23% of the country went dark in early 2022. From July 2022 it was 66%, and about two thirds of that dark land had been covered in 2021 by the satellite that kept working. In China that share was at most 41%.

**Corrected.** Checked 2026-12-26: New test, run today on every scene of 2021 and of each quarter from 2022 to early 2025. A first version looked at one quarter only and said "most of the gap". Over the whole gap it is about half, so the words were narrowed. Then read ESA's plan files. The folder said Sentinel-1A "had stopped covering" the land. It had thinned its visits there, and the words were corrected.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md), [gapwatch/ledger/world/README.md](../gapwatch/ledger/world/README.md)
- **23%:** [`gapwatch/ledger/world/who_by_quarter.csv`](../gapwatch/ledger/world/who_by_quarter.csv), `dark` where iso3 PRK, period 2022 Q1
- **none of it had been covered by the working satellite alone:** [`gapwatch/ledger/world/who_by_quarter.csv`](../gapwatch/ledger/world/who_by_quarter.csv), `dark_that_1a_had_covered` where iso3 PRK, period 2022 Q1
- **66%:** [`gapwatch/ledger/world/who_by_quarter.csv`](../gapwatch/ledger/world/who_by_quarter.csv), `dark` where iso3 PRK, period 2022 Q3
- **about two thirds, lowest quarter from mid-2022 to the end of 2023:** [`gapwatch/ledger/world/who_by_quarter.csv`](../gapwatch/ledger/world/who_by_quarter.csv), min of `dark_that_1a_had_covered` where iso3 PRK, period 2022 Q3 to 2023 Q4 (6 in all)
- **about two thirds, highest quarter from mid-2022 to the end of 2023:** [`gapwatch/ledger/world/who_by_quarter.csv`](../gapwatch/ledger/world/who_by_quarter.csv), max of `dark_that_1a_had_covered` where iso3 PRK, period 2022 Q3 to 2023 Q4 (6 in all)
- **20% by July 2024:** [`gapwatch/ledger/world/who_by_quarter.csv`](../gapwatch/ledger/world/who_by_quarter.csv), `dark` where iso3 PRK, period 2024 Q3
- **41%:** [`gapwatch/ledger/world/who_by_quarter.csv`](../gapwatch/ledger/world/who_by_quarter.csv), max of `dark_that_1a_had_covered` where iso3 CHN, period 2022 Q1 to 2025 Q1 (13 in all)
- **17% of North Korea's land due a pass was due it again at the next turn, in ESA's plan of early 2023:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `first_week_planned_again_12_days_on` where place PRK, from 2023-01-28
- **98% for the world:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `first_week_planned_again_12_days_on` where place WORLD, from 2023-01-28
- **88% for South Korea:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `first_week_planned_again_12_days_on` where place KOR, from 2023-01-28
- **all of it in the plan of early 2026:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `first_week_planned_again_12_days_on` where place PRK, from 2026-02-11
- **22% of North Korea with no pass planned in early 2023:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place PRK, from 2023-01-28
- **23% with no picture:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture` where place PRK, from 2023-01-28
- **6 passes over a typical square, January to March 2022:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), `median` where iso3 PRK, year 2022, quarter 1
- **3 passes over a typical square, April to June 2022:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), `median` where iso3 PRK, year 2022, quarter 2
- **2 passes over a typical square, July to September 2022:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), `median` where iso3 PRK, year 2022, quarter 3
- **File** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv): made 2026-12-26 with `gapwatch ledger --watchlist gapwatch/data/indo_pacific_watchlist.csv --from-year 2019 --outlines 10m --local gapwatch/local --shard K/6 --out gapwatch/local/ipK for K from 1 to 6, then all areas/*.json files copied into gapwatch/local/ip/areas and the same command run once with --out gapwatch/local/ip and no --shard`; rerun 2026-12-26: All 44 places searched again on the live archive and set beside the first run of 19 December: squares, shares and medians are the same in all 1,364 rows. The passes column was too high in 314 rows (13 places) and the list of satellites was wrong in 21, because the old code also counted passes over the neighbours. This file is the new run. Also, 161 place-quarters for 13 places were counted with separate code and random points: 154 were within 5 points. The 7 others are 5 for Micronesia (40% against 35%) and 2 for the Northern Mariana Islands (8% against 19%, 49% against 35%).
- **File** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv): made 2026-12-26 with `python gapwatch/scripts/plan_check.py --cache gapwatch/local/plan_check --outlines gapwatch/local/ne_10m_admin_0_countries.geojson --zones gapwatch/data/sea_zones.csv --out gapwatch/ledger/plans/past_plans.csv --lost 1B.kml --window 2022-01-15:2022-02-02:A:1B.kml --window 2023-01-28:2023-02-15:A:1A_2023.kml --window 2026-02-11:2026-03-01:A:1A_2026.kml (full file names at the top of the script)`; rerun 2026-12-26: Run again the same day, plan files and live archive both read again: the file came out identical, byte for byte.
- **File** [`gapwatch/ledger/world/who_by_quarter.csv`](../gapwatch/ledger/world/who_by_quarter.csv): made 2026-12-26 with `python gapwatch/scripts/world_recount.py who-quarters --cache local/recount --out gapwatch/ledger/world/who_by_quarter.csv`; never rerun since
- **File** [`gapwatch/ledger/world/who_covered.csv`](../gapwatch/ledger/world/who_covered.csv): made 2026-12-26 with `python gapwatch/scripts/world_recount.py who --cache local/recount --out gapwatch/ledger/world/who_covered.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Sentinel-1 mission status report 389, 11 to 17 January 2022, European Space Agency](https://sentinels.copernicus.eu/documents/247904/4742744/Sentinel-1-Mission_Status_Report_389-Period-11-17_Jan_2022.pdf), read 2026-12-26 (PDF read in full; it says the plan was being reviewed to fill, to some extent, some gaps)
- **Source:** [Sentinel-1A acquisition plan, 27 January to 16 February 2023 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4866447/S1A_MP_USER_20230127T160000_20230216T180000.kml), read 2026-12-26 (file downloaded from ESA's site; found through a web search, because the plans page no longer links it. SHA-256 9fd657dd8e09fa9a5f196aed3fc8b302f90fe435b67d967b2134caed14b1d2e0)
- **Source:** [Sentinel-1A acquisition plan, 10 February to 2 March 2026 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/d/sentinel/s1a_mp_user_20260210t171627_20260302t194000), read 2026-12-26 (file downloaded from ESA's plans page. SHA-256 7908ad74ebff9eaf29e820b3d897b67903cd1cac1089ce113a4ff19b80fa5568)
- **Source:** [Sentinel-1 mission status report 408, 14 to 27 June 2022, European Space Agency](https://sentinels.copernicus.eu/documents/247904/4742744/Sentinel-1-Mission_Status_Report_408-Period-14-27_June_2022.pdf), read 2026-12-26 (PDF read in full, with 17 others from January 2022 to 2023; the last one read that says the plan was being changed to fill gaps)
- **Source:** [Sentinel-1 mission status report 411, 5 to 29 August 2022, European Space Agency](https://sentinels.copernicus.eu/documents/247904/4742744/Sentinel-1-Mission_Status_Report_411-Period-5-29_Aug_2022.pdf), read 2026-12-26 (PDF read in full; it no longer mentions the change)
- **Second, separate check:** yes. ESA's plan for 27 January to 16 February 2023. Of North Korea's land due a pass in the first week, only 17% was due the same track again 12 days later, against 98% for the world, 88% for South Korea, and all of North Korea in the plan of early 2026. So the working satellite was told to skip turns there. This holds for that window only. China's share is still counted from pictures alone, by two scripts.
- **Still uncertain:** We found nothing that says why the plan changed there. ESA's report of January 2022 says only that the plan was under review. Nothing here shows it was about North Korea or China as such.
- **Still uncertain:** North Korea is small (215 squares), so one strip of pictures moves its share a lot.
- **Still uncertain:** "Covered" means at least three passes in the same quarter of 2021.
- **Still uncertain:** The jump in July 2022 is partly our three-pass line. A typical square went from 6 passes to 3 to 2 over the first three quarters of 2022, so the thinning began in spring.
- **Still uncertain:** The test of skipped turns was added after we saw the first result.
- **Still uncertain:** ESA's own plan files could be tested for 19 days of January and February 2023 and 19 days of early 2022 only. The older files are on another ESA site that this machine can't open.
- **Still uncertain:** ESA's reports from 11 January to 27 June 2022 say the plan was being changed to fill gaps. The next one read, for August 2022, no longer does. None names North Korea or China. Reports 409 and 410, for July, could not be opened.

### From 2022 to 2024 an average of 47% of North Korea and 12% of China got fewer than three free radar passes a quarter, against none and 0.3% in 2019 to 2021.

**Holds.** Checked 2026-12-26: North Korea counted again live in seven quarters with random points: within 2 points every time. China counted again in every quarter of the world recount: within 1 point. Compared China in both archives, quarter by quarter.

- **Where we say it:** [gapwatch/ledger/indopacific/README.md](../gapwatch/ledger/indopacific/README.md)
- **47%:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 PRK, year 2022 or 2023 or 2024
- **12%:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 CHN, year 2022 or 2023 or 2024
- **0.3%:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 CHN, year 2019 or 2020 or 2021
- **none:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), max of `area_share_below_minimum` where iso3 PRK, year 2019 or 2020 or 2021
- **22% of North Korea with no pass planned, 28 January to 15 February 2023:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place PRK, from 2023-01-28
- **23% with no picture:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture` where place PRK, from 2023-01-28
- **14% of China with no pass planned:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place CHN, from 2023-01-28
- **14% of China with no picture:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture` where place CHN, from 2023-01-28
- **File** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv): made 2026-12-26 with `gapwatch ledger --watchlist gapwatch/data/indo_pacific_watchlist.csv --from-year 2019 --outlines 10m --local gapwatch/local --shard K/6 --out gapwatch/local/ipK for K from 1 to 6, then all areas/*.json files copied into gapwatch/local/ip/areas and the same command run once with --out gapwatch/local/ip and no --shard`; rerun 2026-12-26: All 44 places searched again on the live archive and set beside the first run of 19 December: squares, shares and medians are the same in all 1,364 rows. The passes column was too high in 314 rows (13 places) and the list of satellites was wrong in 21, because the old code also counted passes over the neighbours. This file is the new run. Also, 161 place-quarters for 13 places were counted with separate code and random points: 154 were within 5 points. The 7 others are 5 for Micronesia (40% against 35%) and 2 for the Northern Mariana Islands (8% against 19%, 49% against 35%).
- **File** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv): made 2026-12-26 with `python gapwatch/scripts/plan_check.py --cache gapwatch/local/plan_check --outlines gapwatch/local/ne_10m_admin_0_countries.geojson --zones gapwatch/data/sea_zones.csv --out gapwatch/ledger/plans/past_plans.csv --lost 1B.kml --window 2022-01-15:2022-02-02:A:1B.kml --window 2023-01-28:2023-02-15:A:1A_2023.kml --window 2026-02-11:2026-03-01:A:1A_2026.kml (full file names at the top of the script)`; rerun 2026-12-26: Run again the same day, plan files and live archive both read again: the file came out identical, byte for byte.
- **File** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv): made 2026-12-26 with `gh api repos/VaishGajaraj/nightjar/actions/jobs/JOB/logs > logs/JOB.log for jobs 153798874505, 153804337953, 153865466581, 153869588285, 159275597331, 159277972958, 159278028900 and 160792574291, then: python gapwatch/scripts/second_archive_places.py logs/*.log --out gapwatch/ledger/second_archive/places.csv`; never rerun since
- **File** [`gapwatch/ledger/second_archive/world.csv`](../gapwatch/ledger/second_archive/world.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job world (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437461357/gapwatch-world-joined-50437461357 --out gapwatch/ledger/second_archive/world.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Sentinel-1A acquisition plan, 27 January to 16 February 2023 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4866447/S1A_MP_USER_20230127T160000_20230216T180000.kml), read 2026-12-26 (file downloaded from ESA's site; found through a web search, because the plans page no longer links it. SHA-256 9fd657dd8e09fa9a5f196aed3fc8b302f90fe435b67d967b2134caed14b1d2e0)
- **Second, separate check:** yes. ESA's plan and the pictures agree for 28 January to 15 February 2023: 22% of North Korea had no pass planned and 23% no picture; in China both were 14%. For the full three years there is a second archive for China only: NASA's copy is within 2.6 points in all 31 quarters. North Korea could not be counted in NASA's copy, because its search fails there. Only Pyongyang was: no pass in 2022 or 2023.
- **Still uncertain:** North Korea's three-year average of 47% rests on one archive. Counting it in NASA's copy, or reading all of ESA's old plan files, would settle it.
- **Still uncertain:** These are pictures by Europe's free radar only. Other countries' radar and commercial radar kept working.
- **Still uncertain:** ESA's own plan files could be tested for 19 days of January and February 2023 and 19 days of early 2022 only. The older files are on another ESA site that this machine can't open.

### Of 176 countries, only North Korea went from fully covered when one satellite flew alone in early 2016 (0% dark) to more than a quarter dark when one flew alone in 2023 (58%).

**Holds.** Checked 2026-12-26: Looked for every country under 10% dark in 2016 and at least 25% dark in 2023 in the saved table. North Korea is the only one. The 2016 scenes were not counted again. Looked at three of the 22 maps of 2016 on ESA's archive page by eye.

- **Where we say it:** [gapwatch/ledger/world/README.md](../gapwatch/ledger/world/README.md)
- **176 countries:** [`gapwatch/ledger/world/one_satellite.csv`](../gapwatch/ledger/world/one_satellite.csv), number of rows with `iso3`
- **0%:** [`gapwatch/ledger/world/one_satellite.csv`](../gapwatch/ledger/world/one_satellite.csv), `one_2016h1` where iso3 PRK
- **58%:** [`gapwatch/ledger/world/one_satellite.csv`](../gapwatch/ledger/world/one_satellite.csv), `one_2023` where iso3 PRK
- **File** [`gapwatch/ledger/world/one_satellite.csv`](../gapwatch/ledger/world/one_satellite.csv): made 2026-12-23 with `python gapwatch/scripts/one_satellite.py --early local/early2016/*/ledger.csv --later gapwatch/ledger/world/ledger.csv gapwatch/ledger/ledger.csv --outlines local/ne_110m_admin_0_countries.geojson --out gapwatch/ledger/world/one_satellite.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Sentinel-1 observation scenario archive, maps of 2016 (cycles 70, 73 and 77), European Space Agency](https://sentinels.copernicus.eu/copernicus/sentinel-1/acquisition-plans/observation-scenario-archive), read 2026-12-26 (three maps opened and looked at by eye)
- **Source:** [Sentinel-1A acquisition plan, 27 January to 16 February 2023 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4866447/S1A_MP_USER_20230127T160000_20230216T180000.kml), read 2026-12-26 (file downloaded from ESA's site; found through a web search, because the plans page no longer links it. SHA-256 9fd657dd8e09fa9a5f196aed3fc8b302f90fe435b67d967b2134caed14b1d2e0)
- **Second, separate check:** none; one method only. That no other country did the same was counted in one archive only. For North Korea itself there is a second source: three of ESA's own maps of what Sentinel-1A was to cover, for 28 January to 9 February, 4 to 16 March and 21 April to 3 May 2016, colour the whole country. ESA's plan of early 2023 skips turns over about half of it (past_plans.csv).
- **Still uncertain:** "Covered" here means under 10% dark. Colombia (20% then 29%), Bolivia (14% then 30%) and Paraguay (23% then 66%) also got darker, from a less complete start.
- **Still uncertain:** Early 2016 was Sentinel-1A's second year, so its plan may still have been growing.
- **Still uncertain:** That North Korea is the only such country rests on one archive. ESA's yearly plan files for 2016 and 2023 would settle it.

### In every quarter from 2022 to early 2025, 59% to 64% of Russia got fewer than three free radar passes. Counting only the mode used on land, it was 76% to 79% in NASA's copy.

**Holds.** Checked 2026-12-26: Read the 13 quarters in both archives. Counted Russia again in the world recount: within 1 point of the ledger by land.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md), [gapwatch/ledger/world/README.md](../gapwatch/ledger/world/README.md)
- **59%:** [`gapwatch/ledger/world/ledger.csv`](../gapwatch/ledger/world/ledger.csv), min of `share_below_minimum` where period 2022 Q1 to 2025 Q1 (13 in all), iso3 RUS
- **64%:** [`gapwatch/ledger/world/ledger.csv`](../gapwatch/ledger/world/ledger.csv), max of `share_below_minimum` where period 2022 Q1 to 2025 Q1 (13 in all), iso3 RUS
- **76%:** [`gapwatch/ledger/second_archive/world.csv`](../gapwatch/ledger/second_archive/world.csv), min of `share_below_minimum` where period 2022 Q1 to 2025 Q1 (13 in all), iso3 RUS
- **79%:** [`gapwatch/ledger/second_archive/world.csv`](../gapwatch/ledger/second_archive/world.csv), max of `share_below_minimum` where period 2022 Q1 to 2025 Q1 (13 in all), iso3 RUS
- **89% of the dark land had needed Sentinel-1B:** [`gapwatch/ledger/world/who_covered.csv`](../gapwatch/ledger/world/who_covered.csv), `dark_that_needed_1b` where iso3 RUS
- **66% of Russia with no pass planned, 28 January to 15 February 2023:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place RUS, from 2023-01-28
- **66% with no picture:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture` where place RUS, from 2023-01-28
- **File** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv): made 2026-12-26 with `python gapwatch/scripts/plan_check.py --cache gapwatch/local/plan_check --outlines gapwatch/local/ne_10m_admin_0_countries.geojson --zones gapwatch/data/sea_zones.csv --out gapwatch/ledger/plans/past_plans.csv --lost 1B.kml --window 2022-01-15:2022-02-02:A:1B.kml --window 2023-01-28:2023-02-15:A:1A_2023.kml --window 2026-02-11:2026-03-01:A:1A_2026.kml (full file names at the top of the script)`; rerun 2026-12-26: Run again the same day, plan files and live archive both read again: the file came out identical, byte for byte.
- **File** [`gapwatch/ledger/second_archive/world.csv`](../gapwatch/ledger/second_archive/world.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job world (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437461357/gapwatch-world-joined-50437461357 --out gapwatch/ledger/second_archive/world.csv`; never rerun since
- **File** [`gapwatch/ledger/world/ledger.csv`](../gapwatch/ledger/world/ledger.csv): made 2026-12-19 with `gapwatch ledger --watchlist gapwatch/data/world_watchlist.csv --from-year 2019 --local gapwatch/local --out gapwatch/ledger/world`; rerun 2026-12-26: compared with the full run of 19 December (GitHub run 50437461357): every share for all 4,340 country-quarters is the same. All 31 quarters were also counted again with separate code: recount.csv
- **File** [`gapwatch/ledger/world/who_covered.csv`](../gapwatch/ledger/world/who_covered.csv): made 2026-12-26 with `python gapwatch/scripts/world_recount.py who --cache local/recount --out gapwatch/ledger/world/who_covered.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Sentinel-1A acquisition plan, 27 January to 16 February 2023 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4866447/S1A_MP_USER_20230127T160000_20230216T180000.kml), read 2026-12-26 (file downloaded from ESA's site; found through a web search, because the plans page no longer links it. SHA-256 9fd657dd8e09fa9a5f196aed3fc8b302f90fe435b67d967b2134caed14b1d2e0)
- **Second, separate check:** yes. NASA's copy, searched in the land mode only, is darker still. The difference is the coarse sea-ice mode over the Arctic coast. ESA's plan for 28 January to 15 February 2023 left 66% of Russia without a pass, and the archive has no picture of 66%. Both weigh squares by size; by land the ledger has 64% that quarter.
- **Still uncertain:** Squares near the pole are smaller. Weighed by land it is 64% to 67%.
- **Still uncertain:** Why Sentinel-1A stopped covering about an eighth of the land it had covered in 2021 is not known.
- **Still uncertain:** ESA's own plan files could be tested for 19 days of January and February 2023 and 19 days of early 2022 only. The older files are on another ESA site that this machine can't open.

### China had more people where free radar was dark than any other country in every year from 2022 to 2025: 79 million in an average quarter of 2023, or 5.6% of its people. By the second half of 2025 it held more than four fifths of the 38 million people still in the dark.

**Holds.** Checked 2026-12-26: Ranked the countries in every year of the saved table. Ranked them again on the second population map.

- **Where we say it:** [people-dark](../site/views/people-dark.json) page, [gapwatch/ledger/people/README.md](../gapwatch/ledger/people/README.md)
- **79 million:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), `people_dark_per_quarter` where iso3 CHN, year 2023
- **5.6%:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), `share_people_dark` where iso3 CHN, year 2023
- **79 million is the highest of any country in 2023:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), max of `people_dark_per_quarter` where year 2023
- **70 million, China in 2022:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), `people_dark_per_quarter` where iso3 CHN, year 2022
- **70 million is the highest of any country in 2022:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), max of `people_dark_per_quarter` where year 2022
- **96 million, China in 2024:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), `people_dark_per_quarter` where iso3 CHN, year 2024
- **96 million is the highest of any country in 2024:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), max of `people_dark_per_quarter` where year 2024
- **56 million, China in 2025:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), `people_dark_per_quarter` where iso3 CHN, year 2025
- **56 million is the highest of any country in 2025:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), max of `people_dark_per_quarter` where year 2025
- **38 million:** [`gapwatch/ledger/people/ghsl_2025_quarters.csv`](../gapwatch/ledger/people/ghsl_2025_quarters.csv), mean of `people_dark` where period 2025 Q3 or 2025 Q4
- **more than four fifths:** [`gapwatch/ledger/people/ghsl_2025_quarter_countries.csv`](../gapwatch/ledger/people/ghsl_2025_quarter_countries.csv), mean of `people_dark` where iso3 CHN, period 2025 Q3 or 2025 Q4. divided by the world's average for the two quarters, 37.9 million, from ghsl_2025_quarters.csv
- **File** [`gapwatch/ledger/people/ghsl_2025_quarter_countries.csv`](../gapwatch/ledger/people/ghsl_2025_quarter_countries.csv): made 2026-12-19 with `python gapwatch/scripts/ghsl_cells.py local/ghsl 2022,2023,2024,2025, then gapwatch exposure --events local/ghsl/quarters.csv --from-year 2022 --to-year 2025 --at point --part N/6 for N from 1 to 6, then gapwatch exposure-merge, run once per quarter of 2025 with an events file holding that quarter only, then the last step: python gapwatch/scripts/ghsl_tables.py quarters`; rerun 2026-12-26: Partly. ghsl_tables.py check added the country rows up again: they match the world rows to within 3 people in every year and exactly in every quarter of 2025, and the four quarters of 2025 match the year in all 175 countries. The count itself was not run again.
- **File** [`gapwatch/ledger/people/ghsl_2025_quarters.csv`](../gapwatch/ledger/people/ghsl_2025_quarters.csv): made 2026-12-19 with `python gapwatch/scripts/ghsl_cells.py local/ghsl 2022,2023,2024,2025, then gapwatch exposure --events local/ghsl/quarters.csv --from-year 2022 --to-year 2025 --at point --part N/6 for N from 1 to 6, then gapwatch exposure-merge, run once per quarter of 2025 with an events file holding that quarter only, then the last step: python gapwatch/scripts/ghsl_tables.py quarters`; rerun 2026-12-26: Partly. ghsl_tables.py check added the country rows up again: they match the world rows to within 3 people in every year and exactly in every quarter of 2025, and the four quarters of 2025 match the year in all 175 countries. The count itself was not run again.
- **File** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv): made 2026-12-19 with `python gapwatch/scripts/ghsl_cells.py local/ghsl 2022,2023,2024,2025, then gapwatch exposure --events local/ghsl/quarters.csv --from-year 2022 --to-year 2025 --at point --part N/6 for N from 1 to 6, then gapwatch exposure-merge, then the last step: python gapwatch/scripts/ghsl_tables.py years`; rerun 2026-12-26: Partly. ghsl_tables.py check added the country rows up again: they match the world rows to within 3 people in every year and exactly in every quarter of 2025, and the four quarters of 2025 match the year in all 175 countries. The count itself was not run again.
- **File** [`gapwatch/ledger/people/second_map.csv`](../gapwatch/ledger/people/second_map.csv): made 2026-12-26 with `python gapwatch/scripts/world_recount.py people --cache local/recount --population local/kontur_population_20220630_r6.gpkg --out gapwatch/ledger/people/second_map.csv`; never rerun since
- **Source:** [GHSL population grid GHS-POP R2023A, European Commission Joint Research Centre](https://human-settlement.emergency.copernicus.eu/ghs_pop2023.php), read 2026-12-19 (2020 and 2025 grids downloaded from the Joint Research Centre's server; the server and page could not be opened on 26 December 2026)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Kontur Population, 3 km hexagons, June 2022 release, on the UN's Humanitarian Data Exchange](https://data.humdata.org/dataset/kontur-population-dataset-3km), read 2026-12-23 (kontur_population_20220630_r6.gpkg downloaded; the page's listing was read again on 26 December 2026)
- **Second, separate check:** yes. On Kontur's population map, laid over a separate count of every scene, China again has the largest number in every year among the six most affected countries: 71 million in 2022, 79 million in 2023, 97 million in 2024, 57 million in 2025
- **What else would give this number?** China could lead only because it has so many people. **Open.** It does. China's share, about one person in twenty, is close to the world's. Angola's was 90% and Sudan's 74%.
- **A share of what?** China's people, and then all people still in the dark in late 2025. Left out: nothing known.
- **Still uncertain:** China has the most people of any country but one, so a small share is a large number. Its share, about one person in twenty, is close to the world's. Angola's was 90% and Sudan's 74%.
- **Still uncertain:** In 2022 China, Brazil and Russia were close (70, 59 and 59 million).
- **Still uncertain:** The count shows that the satellite did not look often. It does not show why.

### In an average quarter of 2023, 58% of North Korea's people, about 15 million, lived where free radar was dark. Pyongyang got no pass from 12 December 2021 to 23 July 2025.

**Holds.** Checked 2026-12-26: Counted Pyongyang live, pass by pass, 2021 to 2025. Counted the people again on a second map.

- **Where we say it:** [gapwatch/ledger/people/README.md](../gapwatch/ledger/people/README.md)
- **58%:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), `share_people_dark` where iso3 PRK, year 2023
- **15 million:** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv), `people_dark_per_quarter` where iso3 PRK, year 2023
- **no pass in 2022, 2023 or 2024:** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv), max of `q1` where city Pyongyang, year 2022 or 2023 or 2024
- **no pass over Pyongyang in 2022 or 2023 in NASA's copy:** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv), max of `passes` where place Pyongyang, year 2022 or 2023
- **File** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv): made 2026-12-26 with `python gapwatch/scripts/city_check.py local/ne_places.geojson --names "Rio de Janeiro,Pyongyang,Luanda,Harare,Novosibirsk,São Paulo,Los Angeles,Shanghai,Naha,Tokyo,Seoul,Capitol Hill" --year 2021,2022,2023,2024,2025 > gapwatch/ledger/people/city_passes.csv`; never rerun since
- **File** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv): made 2026-12-19 with `python gapwatch/scripts/ghsl_cells.py local/ghsl 2022,2023,2024,2025, then gapwatch exposure --events local/ghsl/quarters.csv --from-year 2022 --to-year 2025 --at point --part N/6 for N from 1 to 6, then gapwatch exposure-merge, then the last step: python gapwatch/scripts/ghsl_tables.py years`; rerun 2026-12-26: Partly. ghsl_tables.py check added the country rows up again: they match the world rows to within 3 people in every year and exactly in every quarter of 2025, and the four quarters of 2025 match the year in all 175 countries. The count itself was not run again.
- **File** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv): made 2026-12-26 with `gh api repos/VaishGajaraj/nightjar/actions/jobs/JOB/logs > logs/JOB.log for jobs 153798874505, 153804337953, 153865466581, 153869588285, 159275597331, 159277972958, 159278028900 and 160792574291, then: python gapwatch/scripts/second_archive_places.py logs/*.log --out gapwatch/ledger/second_archive/places.csv`; never rerun since
- **Source:** [GHSL population grid GHS-POP R2023A, European Commission Joint Research Centre](https://human-settlement.emergency.copernicus.eu/ghs_pop2023.php), read 2026-12-19 (2020 and 2025 grids downloaded from the Joint Research Centre's server; the server and page could not be opened on 26 December 2026)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Natural Earth populated places](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-populated-places/), read 2026-12-23 (downloaded from the project's own GitHub copy)
- **Source:** [Kontur Population, 3 km hexagons, June 2022 release, on the UN's Humanitarian Data Exchange](https://data.humdata.org/dataset/kontur-population-dataset-3km), read 2026-12-23 (kontur_population_20220630_r6.gpkg downloaded; the page's listing was read again on 26 December 2026)
- **Second, separate check:** yes. On Kontur's population map 55% of North Korea's people were dark in 2023, 13 million. For Pyongyang, NASA's copy also has no pass in 2022 or 2023.
- **Still uncertain:** The country share rests on one archive.
- **Still uncertain:** North Korea's population figures are UN estimates.

### About half of the South China Sea's map squares got fewer than three free radar passes a quarter, 53% on average in 2019 to 2021 and 52% in 2022 to 2024. Around the Spratly Islands it was 79%, and around the Paracels 98% to 100%. The North Sea was never dark.

**Holds.** Checked 2026-12-26: Counted all 17 zones again from every scene of 31 quarters with separate code, squares with their centre at sea only: the South China Sea came out within 4 points in every quarter, the Spratlys within 2 and the Paracels the same.

- **Where we say it:** [sea-indo-pacific](../site/views/sea-indo-pacific.json) page, [gapwatch/ledger/sea/README.md](../gapwatch/ledger/sea/README.md)
- **53%:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), mean of `share_below_minimum` where iso3 Z-SCS, year 2019 or 2020 or 2021
- **52%:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), mean of `share_below_minimum` where iso3 Z-SCS, year 2022 or 2023 or 2024
- **79%, Spratlys before:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), mean of `share_below_minimum` where iso3 Z-SPR, year 2019 or 2020 or 2021
- **79%, Spratlys after:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), mean of `share_below_minimum` where iso3 Z-SPR, year 2022 or 2023 or 2024
- **98%:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), mean of `share_below_minimum` where iso3 Z-PAR, year 2019 or 2020 or 2021
- **100%:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), mean of `share_below_minimum` where iso3 Z-PAR, year 2022 or 2023 or 2024
- **never:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), max of `share_below_minimum` where iso3 Z-NSE
- **5 passes over Antelope Reef in the Paracels from 2015 to 2026, NASA's copy:** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv), sum of `passes` where place Antelope Reef
- **55% of the South China Sea with no pass planned, 28 January to 15 February 2023:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place Z-SCS, from 2023-01-28
- **80% of the Spratly box:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place Z-SPR, from 2023-01-28
- **100% of the Paracel box:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place Z-PAR, from 2023-01-28
- **none of the North Sea:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place Z-NSE, from 2023-01-28
- **0.7% of the empty sea was on Sentinel-1B's last plan:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture_but_on_lost_plan` where place Z-SCS, from 2022-01-15
- **File** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv): made 2026-12-26 with `python gapwatch/scripts/plan_check.py --cache gapwatch/local/plan_check --outlines gapwatch/local/ne_10m_admin_0_countries.geojson --zones gapwatch/data/sea_zones.csv --out gapwatch/ledger/plans/past_plans.csv --lost 1B.kml --window 2022-01-15:2022-02-02:A:1B.kml --window 2023-01-28:2023-02-15:A:1A_2023.kml --window 2026-02-11:2026-03-01:A:1A_2026.kml (full file names at the top of the script)`; rerun 2026-12-26: Run again the same day, plan files and live archive both read again: the file came out identical, byte for byte.
- **File** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv): made 2026-12-19 with `python gapwatch/scripts/sea_ledger.py --zones gapwatch/data/sea_zones.csv --from-year 2019 --local gapwatch/local --out gapwatch/local/sea`; rerun 2026-12-26: Every zone and quarter counted again from the live archive with separate code, using squares with their centre at sea only. Every zone-quarter is within 7 points and mostly a little darker, as expected.
- **File** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv): made 2026-12-26 with `gh api repos/VaishGajaraj/nightjar/actions/jobs/JOB/logs > logs/JOB.log for jobs 153798874505, 153804337953, 153865466581, 153869588285, 159275597331, 159277972958, 159278028900 and 160792574291, then: python gapwatch/scripts/second_archive_places.py logs/*.log --out gapwatch/ledger/second_archive/places.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Natural Earth populated places](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-populated-places/), read 2026-12-23 (downloaded from the project's own GitHub copy)
- **Source:** [Sentinel-1A acquisition plan, 27 January to 16 February 2023 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4866447/S1A_MP_USER_20230127T160000_20230216T180000.kml), read 2026-12-26 (file downloaded from ESA's site; found through a web search, because the plans page no longer links it. SHA-256 9fd657dd8e09fa9a5f196aed3fc8b302f90fe435b67d967b2134caed14b1d2e0)
- **Source:** [Sentinel-1B acquisition plan, 14 January to 3 February 2022 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4742709/Sentinel-1B_MP_20220114T160000_20220203T180000.kml), read 2026-12-26 (file downloaded from ESA's plans page. SHA-256 f46f5595f7860a48b84fa85c247f995fcda5ccb5f4e95b2004050c133b17c58b)
- **Second, separate check:** yes. ESA's orders. The plan for 28 January to 15 February 2023 left out 55% of the South China Sea, 80% of the Spratly box, all of the Paracel box and none of the North Sea. The archive has no picture of 55%, 81%, 100% and 0%. Sentinel-1B's last plan left the same sea out, so the hole is by plan and older than the failure. NASA's copy was asked about one place only, Antelope Reef in the Paracels: 5 passes in 12 years, in every mode.
- **What else would give this number?** The shares could come from where we drew the boxes. **Partly.** Another box gives another share. ESA's plan, measured in the same boxes, leaves out 55%, 80%, 100% and 0%, so the pattern is real.
- **A share of what?** map squares in the box we drew round each sea. Left out: small open-ocean snapshots that are not in this collection.
- **Still uncertain:** The zones are boxes we drew. Another box gives another share.
- **Still uncertain:** The averages hide one lighter quarter: at the end of 2020 the Paracel box was 76% dark and the Spratly box 71%.
- **Still uncertain:** The count includes squares on the coast. Counting only squares whose centre is at sea makes the South China Sea a little darker.
- **Still uncertain:** Sentinel-1 also takes small open-ocean snapshots (wave mode) that are not in this collection.
- **Still uncertain:** It shows where the satellite did not look. It does not show why, or where ships were.
- **Still uncertain:** ESA's own plan files could be tested for 19 days of January and February 2023 and 19 days of early 2022 only. The older files are on another ESA site that this machine can't open.

### The radar forecast for 17 December 2026 to 3 January 2027 failed for North Korea and China. After nine days, 27 of the 51 squares it said North Korea would lose already had a pass, and 624 of 1,009 in China.

**A test that failed, reported as failed.** Checked 2026-12-26: Downloaded ESA's plan files again, rebuilt the forecast (the same in all 176 countries), and laid 10,121 live scenes of 17 to 25 December over it.

- **Where we say it:** [gapwatch/ledger/plans/README.md](../gapwatch/ledger/plans/README.md)
- **27:** [`gapwatch/ledger/plans/forecast_test_2026-12-25.csv`](../gapwatch/ledger/plans/forecast_test_2026-12-25.csv), `of_those_already_seen` where iso3 PRK
- **51:** [`gapwatch/ledger/plans/forecast_test_2026-12-25.csv`](../gapwatch/ledger/plans/forecast_test_2026-12-25.csv), `forecast_no_pass` where iso3 PRK
- **624:** [`gapwatch/ledger/plans/forecast_test_2026-12-25.csv`](../gapwatch/ledger/plans/forecast_test_2026-12-25.csv), `of_those_already_seen` where iso3 CHN
- **1,009:** [`gapwatch/ledger/plans/forecast_test_2026-12-25.csv`](../gapwatch/ledger/plans/forecast_test_2026-12-25.csv), `forecast_no_pass` where iso3 CHN
- **4 of Colombia's squares:** [`gapwatch/ledger/plans/forecast_test_2026-12-25.csv`](../gapwatch/ledger/plans/forecast_test_2026-12-25.csv), `of_those_already_seen` where iso3 COL
- **103 squares forecast empty in Colombia:** [`gapwatch/ledger/plans/forecast_test_2026-12-25.csv`](../gapwatch/ledger/plans/forecast_test_2026-12-25.csv), `forecast_no_pass` where iso3 COL
- **19% of North Korea was forecast to get no pass:** [`gapwatch/ledger/plans/forecast_2026-12-17_2027-01-03.csv`](../gapwatch/ledger/plans/forecast_2026-12-17_2027-01-03.csv), `plan_share_with_none` where iso3 PRK
- **6% of China was forecast to get no pass:** [`gapwatch/ledger/plans/forecast_2026-12-17_2027-01-03.csv`](../gapwatch/ledger/plans/forecast_2026-12-17_2027-01-03.csv), `plan_share_with_none` where iso3 CHN
- **File** [`gapwatch/ledger/plans/forecast_2026-12-17_2027-01-03.csv`](../gapwatch/ledger/plans/forecast_2026-12-17_2027-01-03.csv): made 2026-12-16 with `gapwatch plan --plans local/plans --from 2026-12-17 --to 2027-01-03 --local local --out local/plans/fc`; rerun 2026-12-26: The two plan files it used were downloaded again from ESA. They give the same forecast in all 176 countries.
- **File** [`gapwatch/ledger/plans/forecast_test_2026-12-25.csv`](../gapwatch/ledger/plans/forecast_test_2026-12-25.csv): made 2026-12-26 with `python gapwatch/scripts/forecast_test.py --plans local/plans_17dec --from 2026-12-17 --to 2027-01-03 --until 2026-12-25 --outlines local/ne_110m_admin_0_countries.geojson --out gapwatch/ledger/plans/forecast_test_2026-12-25.csv`; never rerun since
- **Source:** [Sentinel-1 acquisition plans, European Space Agency](https://sentinels.copernicus.eu/copernicus/sentinel-1/acquisition-plans), read 2026-12-26 (plan files downloaded from this page)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** none; one method only. Separate code with another grid gave the same answer. It used the same plan files and the same archive.
- **Still uncertain:** Nine of the 18 days are tested. The rest is still to come.
- **Still uncertain:** The new plan that made the forecast wrong came out on 17 December, the day the window opened. We can't tell from the archive why ESA changed it.
- **Still uncertain:** The test counts squares, not land.
- **Still uncertain:** To settle it: test all 18 days after 3 January 2027, then repeat for several windows, each with only the plans published by its first day.

### In November 2026 ESA's plans and the archive agreed closely in 50 countries on how much land got no pass. North Korea was the furthest apart: 26% planned, 24% found.

**Weak: read the doubts.** Checked 2026-12-26: Read all 50 rows again: 49 are within 0.5 points. Not counted again today.

- **Where we say it:** [gapwatch/ledger/plans/README.md](../gapwatch/ledger/plans/README.md)
- **50:** [`gapwatch/ledger/plans/check_2026_11.csv`](../gapwatch/ledger/plans/check_2026_11.csv), number of rows with `iso3`
- **26%:** [`gapwatch/ledger/plans/check_2026_11.csv`](../gapwatch/ledger/plans/check_2026_11.csv), `plan_share_with_none` where iso3 PRK
- **24%:** [`gapwatch/ledger/plans/check_2026_11.csv`](../gapwatch/ledger/plans/check_2026_11.csv), `archive_share_with_none` where iso3 PRK
- **File** [`gapwatch/ledger/plans/check_2026_11.csv`](../gapwatch/ledger/plans/check_2026_11.csv): made 2026-12-16 with `gapwatch plan --plans local/plans --from 2026-11-01 --to 2026-11-30 --check --local local --out local/plans/check`; never rerun since
- **Source:** [Sentinel-1 acquisition plans, European Space Agency](https://sentinels.copernicus.eu/copernicus/sentinel-1/acquisition-plans), read 2026-12-26 (plan files downloaded from this page)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** none; one method only. Eight of the countries were counted with separate code on 23 December 2026, from the same plan files and archive.
- **Still uncertain:** This test looks back. It used every plan file of the month, including those published after the month began. So it shows that ESA's latest plan matches what was taken. It does not show that a forecast made weeks ahead would be right. The December forecast was not.
- **Still uncertain:** 50 countries were chosen, not all.
- **Still uncertain:** To settle it: count November's pictures in NASA's copy too, and repeat with only the plans published before the month began.

### NOAA's fire product flagged 23 of the 41 North Darfur villages Yale confirmed burned (56%), against 1 of 135 other villages 2 to 10 km away in the same weeks. In Kutum it flagged 8 of 14 (57%), against none of 26. The 56% is likely too high for burnings in general.

**Holds.** Checked 2026-12-28: I downloaded Yale's March 2026 report, rebuilt the 41 positions from it (identical), and counted the flags again with my own code from NOAA's files. Every count was the same. On a second full read the same day the names of the 2,561 files were saved, the counts were the same, and Yale's Kutum report was opened: all 14 positions match. On 28 December the other villages were added, with the rules written first, and counted twice with separate code: 1 flagged both times in North Darfur (of 135, and of 134 when distance is measured another way) and none of 26 around Kutum.

- **Where we say it:** [sudan-fire](../site/views/sudan-fire.json) page, [EDITORIAL.md](../EDITORIAL.md), [README.md](../README.md), [sudan_radar/docs/fire_flags.md](../sudan_radar/docs/fire_flags.md)
- **23:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), `flagged` where area North Darfur, kind burned
- **41:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), `places` where area North Darfur, kind burned
- **56%:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), max of `flagged / places` where area North Darfur, kind burned
- **1:** [`sudan_radar/results/fire/villages.csv`](../sudan_radar/results/fire/villages.csv), `flagged` where area North Darfur, kind other villages 2 to 10 km away
- **135:** [`sudan_radar/results/fire/villages.csv`](../sudan_radar/results/fire/villages.csv), `places` where area North Darfur, kind other villages 2 to 10 km away
- **none:** [`sudan_radar/results/fire/villages.csv`](../sudan_radar/results/fire/villages.csv), `flagged` where area Kutum, kind other villages 2 to 10 km away
- **26:** [`sudan_radar/results/fire/villages.csv`](../sudan_radar/results/fire/villages.csv), `places` where area Kutum, kind other villages 2 to 10 km away
- **6:** [`sudan_radar/results/fire/villages.csv`](../sudan_radar/results/fire/villages.csv), `flagged` where area North Darfur, kind other villages 2 to 10 km away, same weeks a year later. the same weeks of 2025
- **4%:** [`sudan_radar/results/fire/villages.csv`](../sudan_radar/results/fire/villages.csv), max of `flagged / places` where area North Darfur, kind other villages 2 to 10 km away, same weeks a year later. the same weeks of 2025
- **13:** [`sudan_radar/results/fire/map_points.csv`](../sudan_radar/results/fire/map_points.csv), `flagged` where area North Darfur, distance less than 2 km from another burned village. of the 18 flagged points
- **18:** [`sudan_radar/results/fire/villages_checks.csv`](../sudan_radar/results/fire/villages_checks.csv), `places` where area North Darfur, kind other villages 0.5 to 2 km away, too close to tell apart. villages right beside a burned one, left out of the comparison
- **3:** [`sudan_radar/results/fire/villages_checks.csv`](../sudan_radar/results/fire/villages_checks.csv), `flagged` where area North Darfur, kind other villages 0.5 to 2 km away, too close to tell apart. villages right beside a burned one, left out of the comparison
- **18:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), `flagged` where area North Darfur, kind shifted 5 km. the first comparison, still shown lower on the page
- **164:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), `places` where area North Darfur, kind shifted 5 km. the first comparison, still shown lower on the page
- **11%:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), max of `flagged / places` where area North Darfur, kind shifted 5 km. the first comparison, still shown lower on the page
- **5 km:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), `places` where area North Darfur, kind shifted 5 km. the distance is a setting, fixed in docs/preregistration_fire.md; the first comparison, still shown lower on the page
- **4:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), `flagged` where area North Darfur, kind same weeks a year later. the first comparison, still shown lower on the page
- **10%:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), max of `flagged / places` where area North Darfur, kind same weeks a year later. the first comparison, still shown lower on the page
- **8:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), `flagged` where area Kutum, kind burned
- **14:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), `places` where area Kutum, kind burned
- **57%:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), max of `flagged / places` where area Kutum, kind burned
- **about half:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), max of `flagged / places` where kind burned
- **1 km:** not worked out again: a setting: how near a fire had to be, fixed in sudan_radar/docs/preregistration_fire.md
- **2 km:** from [Yale Humanitarian Research Lab, The Impact of Systematic Razing of Agricultural Communities around El-Fasher, 10 March 2026](https://ysph.yale.edu/download-file/f2198498-1b4e-4e83-8abb-56055b36b73e/)
- **27:** [`sudan_radar/results/fire/at_2km/totals.csv`](../sudan_radar/results/fire/at_2km/totals.csv), `flagged` where area North Darfur, kind burned. within 2 km
- **26%:** [`sudan_radar/results/fire/at_2km/totals.csv`](../sudan_radar/results/fire/at_2km/totals.csv), max of `flagged / places` where area North Darfur, kind shifted 5 km. within 2 km
- **2 to 10 km:** not worked out again: a setting: how far the other villages may lie from a burned one, fixed in sudan_radar/docs/preregistration_fire.md, amendment 1
- **at least 75 communities:** from [Yale Humanitarian Research Lab, The Impact of Systematic Razing of Agricultural Communities around El-Fasher, 10 March 2026](https://ysph.yale.edu/download-file/f2198498-1b4e-4e83-8abb-56055b36b73e/)
- **File** [`sudan_radar/results/fire/against_source_check.csv`](../sudan_radar/results/fire/against_source_check.csv): made 2026-12-23 with `python sudan_radar/scripts/fire_check.py totals --source-thermal sudan_radar/local/source_thermal.csv --write sudan_radar/results/fire`; rerun 2026-12-26: Run again from a full new read of NOAA's files: the same, byte for byte. Yale's side was checked against both reports: 30 of 41 and 9 of 14.
- **File** [`sudan_radar/results/fire/at_2km/totals.csv`](../sudan_radar/results/fire/at_2km/totals.csv): made 2026-12-26 with `python sudan_radar/scripts/fire_check.py fires; python sudan_radar/scripts/fire_check.py totals --radius-km 2 --write sudan_radar/results/fire/at_2km`; never rerun since
- **File** [`sudan_radar/results/fire/files_read.csv`](../sudan_radar/results/fire/files_read.csv): made 2026-12-26 with `python sudan_radar/scripts/fire_check.py fires; python sudan_radar/scripts/fire_check.py files --write sudan_radar/results/fire`; never rerun since
- **File** [`sudan_radar/results/fire/map_points.csv`](../sudan_radar/results/fire/map_points.csv): made 2026-12-28 with `python sudan_radar/scripts/fire_check.py fires; python sudan_radar/scripts/fire_villages.py pick; python sudan_radar/scripts/fire_villages.py count --write sudan_radar/results/fire`; rerun 2026-12-28: Counted again with separate code: the same flags. One village on the 2 km edge drops out when distance is measured another way (134, not 135).
- **File** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv): made 2026-12-23 with `python sudan_radar/scripts/build_aois.py --report-text sudan_radar/local/yale/report.txt --points sudan_radar/local/yale/kutum_points.csv --out sudan_radar/local; python sudan_radar/scripts/fire_check.py fires; python sudan_radar/scripts/fire_check.py totals --source-thermal sudan_radar/local/source_thermal.csv --write sudan_radar/results/fire`; rerun 2026-12-26: All 18 counts came out the same. Made with separate code that checked every NOAA fire file from the hours the satellites pass (over 100,000 files), read the 2,561 that cover the area, and measured distances another way. Run once more with the project's own code, from a full new read: the same, byte for byte.
- **File** [`sudan_radar/results/fire/villages.csv`](../sudan_radar/results/fire/villages.csv): made 2026-12-28 with `python sudan_radar/scripts/fire_check.py fires; python sudan_radar/scripts/fire_villages.py pick; python sudan_radar/scripts/fire_villages.py count --write sudan_radar/results/fire`; rerun 2026-12-28: Counted again with separate code: the same flags. One village on the 2 km edge drops out when distance is measured another way (134, not 135).
- **File** [`sudan_radar/results/fire/villages_checks.csv`](../sudan_radar/results/fire/villages_checks.csv): made 2026-12-28 with `python sudan_radar/scripts/fire_check.py fires; python sudan_radar/scripts/fire_villages.py pick; python sudan_radar/scripts/fire_villages.py count --write sudan_radar/results/fire`; never rerun since
- **File** [`sudan_radar/results/fire/villages_test.csv`](../sudan_radar/results/fire/villages_test.csv): made 2026-12-28 with `python sudan_radar/scripts/fire_check.py fires; python sudan_radar/scripts/fire_villages.py pick; python sudan_radar/scripts/fire_villages.py count --write sudan_radar/results/fire`; never rerun since
- **Source:** [Yale Humanitarian Research Lab, The Impact of Systematic Razing of Agricultural Communities around El-Fasher, 10 March 2026](https://ysph.yale.edu/download-file/f2198498-1b4e-4e83-8abb-56055b36b73e/), read 2026-12-26 (downloaded and read. It says 41 rural communities were intentionally razed between 31 March and 12 June 2024, and that its analysts used fire detections to find and date them. Its Appendix F lists 41 rows, 30 with a fire detection within 2 km)
- **Source:** [Yale Humanitarian Research Lab, Special Report: Fourteen Arson Attacks on Villages in North Darfur, 2-12 October 2024, 16 October 2024](https://files-profile.medicine.yale.edu/documents/a1b264c5-985d-4987-a32b-74a8dab0c95b), read 2026-12-26 (the report was opened on Yale's site through a page reader. Title, date, 14 villages, 2 to 12 October 2024, and 9 of 14 with a VIIRS detection. All 14 positions and all 14 yes-or-no answers in Table 1 match our private file)
- **Source:** [NOAA's active fire product from the VIIRS sensor (Enterprise Active Fire v1r2), files on Amazon's cloud](https://noaa-nesdis-snpp-pds.s3.amazonaws.com/), read 2026-12-26 (by script, from NOAA's two public buckets (S-NPP and NOAA-20))
- **Source:** [US State Department, Humanitarian Information Unit, Darfur Damaged and Destroyed Villages, December 2010](https://data.humdata.org/dataset/darfur-damaged-and-destroyed-villages), read 2026-12-28 (the CSV file was downloaded and read by script: 9,183 villages, 5,647 marked no damage. Public domain)
- **Source:** [Google, Open Buildings v3](https://sites.research.google/gr/open-buildings/), read 2026-12-28 (the one file that covers the area (542 MB) was read by script from Google's public bucket, only to see which villages have a building within 200 m)
- **Second, separate check:** none; one method only. Partly separate: Yale counted NASA's fire list, which other software makes from the same satellites. At the same distance, 2 km, NOAA flags 27 of the 41 North Darfur villages and Yale found a fire at 30. That was within the margin of 4 set first. But at 2 km, 26% of places 5 km away have a flag too. An older NASA sensor, MODIS, flagged only 5 of 55 within 1 km.
- **What else would give this number?** Fires burn near villages all the time, so any village could get a flag. **Partly.** In the same weeks it is ruled out: 1 of 135 other villages nearby was flagged, and none of 26 in Kutum. Other seasons were not tested, and a year later it was 6 of 135.
- **A share of what?** villages Yale confirmed burned. Left out: burned villages Yale did not name: it says at least 75 communities were attacked, and names 41.
- **Still uncertain:** Nobody has confirmed that the other villages were unburned. Yale says at least 75 communities in the area were attacked and names 41, so a few may have burned too.
- **Still uncertain:** Yale used fire detections to help find and date the burned villages, so the true share of burnings that get a flag is likely lower.
- **Still uncertain:** The low false alarm rate is for these weeks only. In the same weeks of 2025, 6 of the 135 had a flag, and nobody has checked why. The months after the harvest were not tested.
- **Still uncertain:** The share depends on the product and the distance. Within 2 km NOAA flags 66%. In Yale's check of NASA's data it was about seven in ten.
- **Still uncertain:** A flag near a village does not prove that the attack made the fire.
- **Still uncertain:** NASA's own fire list could not be reached from here, so its side is Yale's count.

### Cloud does not explain why the fire satellites missed the other villages: the ground was clear on most passes.

**Corrected.** Checked 2026-12-26: I ran the full look count again for Kutum from NOAA's files: 38 to 45 clear looks a village and 2 to 7 cloudy, and the six missed villages were seen clear as often as the flagged ones. One line said the missed villages were seen clear hundreds of times; in Kutum it was about 40. Fixed.

- **Where we say it:** [sudan-fire](../site/views/sudan-fire.json) page, [EDITORIAL.md](../EDITORIAL.md), [sudan_radar/docs/fire_flags.md](../sudan_radar/docs/fire_flags.md)
- **most passes:** [`sudan_radar/results/fire/clear_looks.csv`](../sudan_radar/results/fire/clear_looks.csv), `clear_fewest` where area Kutum, kind burned, sensor VIIRS. Kutum: the least-seen village had 38 clear looks. No village had more than 7 cloudy ones
- **every village:** [`sudan_radar/results/fire/clear_looks.csv`](../sudan_radar/results/fire/clear_looks.csv), `clear_fewest` where area North Darfur, kind burned, sensor MODIS. North Darfur, another sensor: every village was seen clear on at least 24 satellite-days
- **File** [`sudan_radar/results/fire/clear_looks.csv`](../sudan_radar/results/fire/clear_looks.csv): made 2026-12-26 with `python sudan_radar/scripts/fire_check.py scan and summary, with --events sudan_radar/data/events_yale_hrl_kutum_oct2024.csv --out sudan_radar/local/fire_kutum; python sudan_radar/scripts/fire_modis.py scan and summary. The table is typed from what the two summary commands print.`; rerun 2026-12-26: First saved today. The Kutum VIIRS rows were read again from NOAA's files today and match the report of 17 December. The MODIS rows are today's summary of files downloaded on 23 December.
- **Source:** [NOAA's active fire product from the VIIRS sensor (Enterprise Active Fire v1r2), files on Amazon's cloud](https://noaa-nesdis-snpp-pds.s3.amazonaws.com/), read 2026-12-26 (by script, from NOAA's two public buckets (S-NPP and NOAA-20))
- **Source:** [NASA MODIS daily fire mask, collection 6.1, on Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/modis-14A1-061), read 2026-12-23 (128 files read by script)
- **Second, separate check:** yes. MODIS, a different sensor on other satellites, saw all 55 villages clear on at least 20 satellite-days.
- **What else would give this number?** The fires could have been too small or too short for the sensor. **Open.** That is the likely reason. It has not been tested.
- **Still uncertain:** For North Darfur, the look counts from the fire product itself (about 280 clear against 11 cloudy) come from the 17 December run. Its files were not kept and it was not run again.
- **Still uncertain:** A village seen clear on most days could still have burned on a cloudy one.
- **Still uncertain:** That the missed fires were too small or too short is the likely reason, not a tested one.

### Europe's free radar did not pick out the 41 burned villages. 39 could be scored, none passed the mark set in advance, and the score was 0.20 where 0.5 is a coin flip and 0.70 was needed.

**A test that failed, reported as failed.** Checked 2026-12-26: I scored the villages again from the raw images with my own code (0.204) and with the project's (0.203), fetched the second test's images again and scored them (0.45 and 0.38). The totals had never been saved to a file. They are now.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md), [MANIFESTO.md](../MANIFESTO.md), [README.md](../README.md), [sudan_radar/README.md](../sudan_radar/README.md)
- **41:** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv), `places` where area North Darfur, kind burned
- **39:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `burned` where test change, compared_with 2021
- **none:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `burned_over_mark` where test change, compared_with 2021
- **0.20:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `auc` where test change, compared_with 2021. 0.21 in the first run on 16 December; 0.203 now
- **0.5:** not worked out again: the meaning of the score, not a result
- **0.70:** not worked out again: the pass mark, set in sudan_radar/docs/preregistration.md before the data was read
- **37:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `burned` where test step, echo vv, compared_with 2021. the second test, on dry months only
- **0.45:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `auc` where test step, echo vv, compared_with 2021. second test; 0.46 in the first run
- **0.38:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `auc` where test step, echo vv, compared_with 2020. second test, against 2020
- **30 of the 41:** from [Yale Humanitarian Research Lab, The Impact of Systematic Razing of Agricultural Communities around El-Fasher, 10 March 2026](https://ysph.yale.edu/download-file/f2198498-1b4e-4e83-8abb-56055b36b73e/)
- **File** [`sudan_radar/results/fire/totals.csv`](../sudan_radar/results/fire/totals.csv): made 2026-12-23 with `python sudan_radar/scripts/build_aois.py --report-text sudan_radar/local/yale/report.txt --points sudan_radar/local/yale/kutum_points.csv --out sudan_radar/local; python sudan_radar/scripts/fire_check.py fires; python sudan_radar/scripts/fire_check.py totals --source-thermal sudan_radar/local/source_thermal.csv --write sudan_radar/results/fire`; rerun 2026-12-26: All 18 counts came out the same. Made with separate code that checked every NOAA fire file from the hours the satellites pass (over 100,000 files), read the 2,561 that cover the area, and measured distances another way. Run once more with the project's own code, from a full new read: the same, byte for byte.
- **File** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv): made 2026-12-26 with `python sudan_radar/scripts/fetch_pc_rtc.py, then score_run.py (change score); python sudan_radar/scripts/fetch_series.py, then score_series.py (step and shift scores), as set out in sudan_radar/README.md and in each script's opening text; then python sudan_radar/scripts/radar_totals.py --run ... --write sudan_radar/results/radar_test/totals.csv`; rerun 2026-12-26: First saved today; until now these numbers were only in a report. The step and shift rows come from images fetched again today. The change rows come from images fetched on 23 December and scored again today. Separate code gave 0.204 and 0.278 for the change score, against 0.203 and 0.272.
- **Source:** [Yale Humanitarian Research Lab, The Impact of Systematic Razing of Agricultural Communities around El-Fasher, 10 March 2026](https://ysph.yale.edu/download-file/f2198498-1b4e-4e83-8abb-56055b36b73e/), read 2026-12-26 (downloaded and read. It says 41 rural communities were intentionally razed between 31 March and 12 June 2024, and that its analysts used fire detections to find and date them. Its Appendix F lists 41 rows, 30 with a fire detection within 2 km)
- **Source:** [Sentinel-1 terrain-corrected radar images, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-rtc), read 2026-12-26 (small clips around each place, read by script)
- **Second, separate check:** none; one method only. One satellite and one kind of change score. Separate code on the same images gave 0.204 against 2021 and 0.278 against 2020.
- **Still uncertain:** It is a test of one satellite, one season and one region. The pictures after the burnings fall at the start of the rains, which changes the ground more than a burning does.
- **Still uncertain:** The low score does not mean that burned villages changed less. With different end dates, two years with no burning score anywhere from 0.96 to 0.17.
- **Still uncertain:** A second set, the 14 Kutum villages burned in October 2024, could not be tested: the satellite had hardly looked at them.

### After the failed test, one number stood out: in 23 of 37 burned villages one kind of radar echo fell against the land around them, against 8 and 5 of 39 in two years without burning.

**Weak: read the doubts.** Checked 2026-12-26: I fetched about 2,000 image clips again and ran the scoring script: 23 of 37, 8 of 39 and 5 of 39, the same as first reported.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md)
- **23:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `burned_darker` where test shift, echo vh, compared_with 2021
- **37:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `burned` where test shift, echo vh, compared_with 2021
- **8:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `comparison_darker` where test shift, echo vh, compared_with 2021
- **5:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `comparison_darker` where test shift, echo vh, compared_with 2020
- **39:** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv), `comparison` where test shift, echo vh, compared_with 2020
- **File** [`sudan_radar/results/radar_test/totals.csv`](../sudan_radar/results/radar_test/totals.csv): made 2026-12-26 with `python sudan_radar/scripts/fetch_pc_rtc.py, then score_run.py (change score); python sudan_radar/scripts/fetch_series.py, then score_series.py (step and shift scores), as set out in sudan_radar/README.md and in each script's opening text; then python sudan_radar/scripts/radar_totals.py --run ... --write sudan_radar/results/radar_test/totals.csv`; rerun 2026-12-26: First saved today; until now these numbers were only in a report. The step and shift rows come from images fetched again today. The change rows come from images fetched on 23 December and scored again today. Separate code gave 0.204 and 0.278 for the change score, against 0.203 and 0.272.
- **Source:** [Sentinel-1 terrain-corrected radar images, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-rtc), read 2026-12-26 (small clips around each place, read by script)
- **Source:** [Yale Humanitarian Research Lab, The Impact of Systematic Razing of Agricultural Communities around El-Fasher, 10 March 2026](https://ysph.yale.edu/download-file/f2198498-1b4e-4e83-8abb-56055b36b73e/), read 2026-12-26 (downloaded and read. It says 41 rural communities were intentionally razed between 31 March and 12 June 2024, and that its analysts used fire detections to find and date them. Its Appendix F lists 41 rows, 30 with a fire detection within 2 km)
- **Second, separate check:** none; one method only. None. The images were fetched again and gave the same counts, but that is the same data.
- **Still uncertain:** It was found by looking, after the planned test failed. It is a hint, not a finding.
- **Still uncertain:** The land around the villages got darker too, so a drier year could look the same.
- **Still uncertain:** All the 2024 images are from one satellite and all the earlier ones from another.

### Europe's free radar took no images of Khartoum in 2023 and 2024. The first after the war began was on 6 April 2025.

**Holds.** Checked 2026-12-26: I asked the live Planetary Computer catalogue for every image over Khartoum from 2021 on: 28 in 2021, 1 in 2022, none in 2023 or 2024, and the next on 6 April 2025. Kyiv had 222 in 2023 and 2024.

- **Where we say it:** [MANIFESTO.md](../MANIFESTO.md), [posts/drafts/02-the-war-europes-free-radar-didnt-see.md](../posts/drafts/02-the-war-europes-free-radar-didnt-see.md)
- **no images:** from [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd)
- **6 April 2025:** from [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Second, separate check:** none; one method only. One archive. A search of NASA's copy on 16 December 2026 was read by hand and never saved, so it no longer counts. NASA's saved table of city counts shows Khartoum was dark (under three passes) for at least three quarters of 2023, which fits but does not prove zero.
- **Still uncertain:** Only Microsoft's copy of the archive backs the zero and the day.
- **Still uncertain:** ESA's own catalogue has not been checked.

### Yale's Humanitarian Research Lab found that 41 farming communities near El Fasher were razed between 31 March and 12 June 2024.

**Holds.** Checked 2026-12-26: I downloaded the report and read the sentence, the dates and the 41 rows of Appendix F.

- **Where we say it:** [posts/drafts/01-before-i-look.md](../posts/drafts/01-before-i-look.md), [sudan_radar/VALIDATION.md](../sudan_radar/VALIDATION.md)
- **41:** from [Yale Humanitarian Research Lab, The Impact of Systematic Razing of Agricultural Communities around El-Fasher, 10 March 2026](https://ysph.yale.edu/download-file/f2198498-1b4e-4e83-8abb-56055b36b73e/)
- **Source:** [Yale Humanitarian Research Lab, The Impact of Systematic Razing of Agricultural Communities around El-Fasher, 10 March 2026](https://ysph.yale.edu/download-file/f2198498-1b4e-4e83-8abb-56055b36b73e/), read 2026-12-26 (downloaded and read. It says 41 rural communities were intentionally razed between 31 March and 12 June 2024, and that its analysts used fire detections to find and date them. Its Appendix F lists 41 rows, 30 with a fire detection within 2 km)
- **Second, separate check:** none; one method only. Yale's report cites a list by the Darfur Human Rights Network of fifteen villages burned in April 2024. We have not compared the two.
- **Still uncertain:** Yale's word is razed; we say burned, because the report describes burned and charred buildings.
- **Still uncertain:** The report names the Rapid Support Forces as responsible. We repeat what it says and have not checked who did it.
- **Still uncertain:** 28 of the 41 had no visible life in pictures from August to November 2024. That is a separate count.

### Open flight tracking can rarely tell whether GPS was being jammed in a crisis country: in the middle country-quarter, 2% of the land planes flew over could be judged, against 100% in the middle one in the EU, Norway and Iceland, and 282 of 323 crisis country-quarters were below half.

**Holds.** Checked 2026-12-26: All 35 days were downloaded again and counted by a separate program. The ledger rebuilt from those counts is the same, byte for byte, and a second rebuild with separate code matched all 2,904 rows. Every figure was then worked out from the ledger with separate code. The crisis list was checked against the June 2026 index: the same 36 countries and scores.

- **Where we say it:** [flight-jamming](../site/views/flight-jamming.json) page, [README.md](../README.md), [adsb_ledger/results/FINDINGS.md](../adsb_ledger/results/FINDINGS.md)
- **2%:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), median of `share`
- **100%:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), median of `share`. the README says "all of it"
- **282:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), number of rows with `share` where share under 0.5
- **323:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), number of rows with `share`
- **File** [`adsb_ledger/results/days.csv`](../adsb_ledger/results/days.csv): made 2026-12-26 with `cd adsb_ledger; scripts/run_sample.sh; scripts/run_gaps.sh; python scripts/day_record.py`; never rerun since
- **File** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv): made 2026-12-16 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/aggregate.py`; rerun 2026-12-26: all 35 days downloaded again and counted by a separate program; the ledger rebuilt from them is the same, byte for byte
- **File** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv): made 2026-12-26 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/second_network.py EXPOSURE_FOLDER`; never rerun since
- **File** [`adsb_ledger/results/tests.md`](../adsb_ledger/results/tests.md): made 2026-12-16 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/aggregate.py`; rerun 2026-12-26: every number in it worked out again from ledger.csv with separate code: the same
- **Source:** [adsb.lol daily flight-tracking archive (Open Database License)](https://github.com/adsblol/globe_history_2026), read 2026-12-26 (all 35 sample days downloaded from the archive's release pages by script (the same address with _2024 and _2025 for earlier years))
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [INFORM Severity Index, June 2026](https://drmkc.jrc.ec.europa.eu/inform-index/Portals/0/InfoRM/Severity/2026/INFORM%20Severity%20Index%20June%202026%20-%20All%20Countires.pdf), read 2026-12-26 (the June 2026 list of all countries, read through a web fetch tool (a stored copy): 18 Very High and 18 High, the same 36 as our list)
- **Source:** [EASA Safety Information Bulletin 2022-02R4, 3 July 2026](https://ad.easa.europa.eu/blob/EASA_SIB_2022_02R4.pdf/SIB_2022-02R4_1), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [OpenSky Network, seconds of flight heard per small square on every day of 2025 (GET-25 dataset by Eugene Pik, CC BY 4.0)](https://zenodo.org/records/19557474), read 2026-12-26 (the 12 exposure_grids_2025_MM.zip files downloaded by script; their checksums match the ones Zenodo lists)
- **Second, separate check:** yes. OpenSky, a second network with its own receivers, was asked the same question for the same 12 days of 2025. It heard enough planes over 9% of flown land in the middle crisis country-quarter and 100% in the middle European one; adsb.lol, by the same simpler rule, gives 3% and 100%. 92 of 117 crisis country-quarters were below half on OpenSky, 97 on adsb.lol. What would count as agreement was written down first.
- **What else would give this number?** One network could simply have few volunteers there. **Partly.** A second network with its own receivers gives 9% where the first gives 3%, against 100% in Europe on both. Only 2025 could be compared.
- **A share of what?** land that planes flew over, in the middle country and quarter. Left out: days other than the 15th of each month.
- **Still uncertain:** The 2% moves: it runs from 0% to 15% from quarter to quarter, and in 140 of the 323 it is exactly 0%. "Most could not be judged" is safe; "2%" is only the middle value.
- **Still uncertain:** The figures are from one network, adsb.lol. OpenSky gives the same picture for 2025, but 2024 and 2026 have no second network, and OpenSky's files can't test the rule that half of all flights must be heard.
- **Still uncertain:** One country's figure can depend on the network: Guatemala is 71% on OpenSky and 20% on adsb.lol, Cuba 21% and 77%. Some volunteers may feed both networks.
- **Still uncertain:** Only the 15th of each month was counted, 35 days in all. On OpenSky, all 365 days of 2025 give the same middle value as the 12 sampled ones.
- **Still uncertain:** "Judged" uses our own cut-off, set before counting: at least 8 plane sightings a day and half of the flights heard.
- **Still uncertain:** The crisis list is the one for June 2026, used for all three years.
- **Still uncertain:** Two very small places on the eastern Mediterranean coast only count as judged because they share map squares with their neighbours.

### A second network gives the same picture. On the same 12 days of 2025, OpenSky heard enough planes over 9% of flown land in the middle crisis country-quarter and 100% in the middle European one. 92 of 117 crisis country-quarters were below half.

**Holds.** Checked 2026-12-26: Wrote down what would count as agreement, then added up the open files into our squares. Worked out the country totals again with separate code: the same in all 233 rows.

- **Where we say it:** [adsb_ledger/results/FINDINGS.md](../adsb_ledger/results/FINDINGS.md)
- **12:** not worked out again: the 15th of each month of 2025; the script stops if a day is missing
- **9%:** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv), median of `share`
- **100%:** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv), median of `share`
- **92:** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv), number of rows with `share` where share under 0.5
- **117:** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv), number of rows with `share`
- **3%:** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv), median of `share`. adsb.lol by the same rule
- **File** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv): made 2026-12-26 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/second_network.py EXPOSURE_FOLDER`; never rerun since
- **File** [`adsb_ledger/results/second_network.md`](../adsb_ledger/results/second_network.md): made 2026-12-26 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/second_network.py EXPOSURE_FOLDER`; never rerun since
- **Source:** [OpenSky Network, seconds of flight heard per small square on every day of 2025 (GET-25 dataset by Eugene Pik, CC BY 4.0)](https://zenodo.org/records/19557474), read 2026-12-26 (the 12 exposure_grids_2025_MM.zip files downloaded by script; their checksums match the ones Zenodo lists)
- **Source:** [adsb.lol daily flight-tracking archive (Open Database License)](https://github.com/adsblol/globe_history_2026), read 2026-12-26 (all 35 sample days downloaded from the archive's release pages by script (the same address with _2024 and _2025 for earlier years))
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [INFORM Severity Index, June 2026](https://drmkc.jrc.ec.europa.eu/inform-index/Portals/0/InfoRM/Severity/2026/INFORM%20Severity%20Index%20June%202026%20-%20All%20Countires.pdf), read 2026-12-26 (the June 2026 list of all countries, read through a web fetch tool (a stored copy): 18 Very High and 18 High, the same 36 as our list)
- **Second, separate check:** yes. This is the second check on the main flight finding, and the first network checks it in turn: 3% and 100% by the same rule.
- **Still uncertain:** Some volunteers may feed both networks, so they are not wholly separate.
- **Still uncertain:** 2025 only.
- **Still uncertain:** OpenSky's files hold seconds, so we had to say what one sighting is worth: 300 seconds. Half that gives 14%, double gives 7%.
- **Still uncertain:** It checks only that enough planes were heard, not that half of all flights were. OpenSky's files do not say what it missed.
- **Still uncertain:** The flown land is the first network's. OpenSky also heard planes over land equal to 18% more of it, where adsb.lol saw none.
- **Still uncertain:** We read a researcher's totals, not OpenSky's raw history, which needs a login.

### In July to September 2026, none of the land planes flew over could be judged in 17 crisis countries, among them Sudan, Ethiopia, Afghanistan and Nigeria.

**Holds.** Checked 2026-12-26: Listed every crisis country with flown land and nothing judged in that quarter with separate code. It gave the same 17.

- **Where we say it:** [MANIFESTO.md](../MANIFESTO.md), [adsb_ledger/results/FINDINGS.md](../adsb_ledger/results/FINDINGS.md)
- **17:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), count_distinct of `iso3` where quarter 2026Q3, share at most 0
- **File** [`adsb_ledger/results/days.csv`](../adsb_ledger/results/days.csv): made 2026-12-26 with `cd adsb_ledger; scripts/run_sample.sh; scripts/run_gaps.sh; python scripts/day_record.py`; never rerun since
- **File** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv): made 2026-12-16 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/aggregate.py`; rerun 2026-12-26: all 35 days downloaded again and counted by a separate program; the ledger rebuilt from them is the same, byte for byte
- **File** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv): made 2026-12-26 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/second_network.py EXPOSURE_FOLDER`; never rerun since
- **File** [`adsb_ledger/results/tests.md`](../adsb_ledger/results/tests.md): made 2026-12-16 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/aggregate.py`; rerun 2026-12-26: every number in it worked out again from ledger.csv with separate code: the same
- **Source:** [adsb.lol daily flight-tracking archive (Open Database License)](https://github.com/adsblol/globe_history_2026), read 2026-12-26 (all 35 sample days downloaded from the archive's release pages by script (the same address with _2024 and _2025 for earlier years))
- **Source:** [INFORM Severity Index, June 2026](https://drmkc.jrc.ec.europa.eu/inform-index/Portals/0/InfoRM/Severity/2026/INFORM%20Severity%20Index%20June%202026%20-%20All%20Countires.pdf), read 2026-12-26 (the June 2026 list of all countries, read through a web fetch tool (a stored copy): 18 Very High and 18 High, the same 36 as our list)
- **Second, separate check:** none; one method only. No second network could be read for 2026. In 2025 OpenSky heard enough planes over almost none of the land in 14 of these 17 countries, Sudan, Ethiopia and Afghanistan among them. The other three were Guatemala (71%), Haiti (61%) and Nigeria (16%).
- **Still uncertain:** It is true of adsb.lol, not of every network. A year earlier OpenSky heard most of Guatemala and Haiti well enough.
- **Still uncertain:** Three sample days only.
- **Still uncertain:** In some of these the evidence is thin. In Chad one passing plane was inferred in the whole quarter.
- **Still uncertain:** Planes that no receiver ever heard leave no trace, so real traffic is higher.

### Among the 15 countries where planes most often reported a poor GPS position, 12 in 2024, 10 in 2025 and 8 in 2026 lie in regions Europe's air safety agency names for GPS interference.

**Weak: read the doubts.** Checked 2026-12-26: Ranked the countries again from ledger.csv with separate code, tried two other cut-offs, and opened the bulletin (3 July 2026), which names the southern and eastern Mediterranean, Black Sea, Middle East, Baltic Sea and Arctic.

- **Where we say it:** [adsb_ledger/results/FINDINGS.md](../adsb_ledger/results/FINDINGS.md)
- **12, 10, 8:** not worked out again: counted from ledger.csv with separate code on 26 Dec 2026: 12, 10 and 8. It is a count inside a ranking, which the checker cannot do
- **15:** not worked out again: how many top countries we chose to look at
- **File** [`adsb_ledger/results/jamming_check.md`](../adsb_ledger/results/jamming_check.md): made 2026-12-26 with `python adsb_ledger/scripts/jamming_check.py`; rerun 2026-12-26: same tables; a warning paragraph was added at the top
- **File** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv): made 2026-12-16 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/aggregate.py`; rerun 2026-12-26: all 35 days downloaded again and counted by a separate program; the ledger rebuilt from them is the same, byte for byte
- **Source:** [adsb.lol daily flight-tracking archive (Open Database License)](https://github.com/adsblol/globe_history_2026), read 2026-12-26 (all 35 sample days downloaded from the archive's release pages by script (the same address with _2024 and _2025 for earlier years))
- **Source:** [EASA Safety Information Bulletin 2022-02R4, 3 July 2026](https://ad.easa.europa.eu/blob/EASA_SIB_2022_02R4.pdf/SIB_2022-02R4_1), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. The regions come from the agency's own public bulletin, which does not use this archive. It names regions, not countries, so matching countries to regions was our reading. No single country's figure was checked against anything.
- **Still uncertain:** A poor GPS report is not proof of jamming. Old or faulty equipment does it too, which may explain Switzerland, the Netherlands and Czechia.
- **Still uncertain:** Counting only countries with 50,000 positions or more gives 8, 11 and 10, so single years depend on the cut-off.
- **Still uncertain:** Neighbours share map squares, so the top countries are not separate pieces of evidence.
- **Still uncertain:** This was explored after the counting, not written down first.
- **Still uncertain:** This is the flight result closest to needing a prepublication look. It uses only an open archive and a public bulletin, gives one number per country per year, and names no place and no source of jamming.

### Sudan, Chad, Libya and South Sudan were dark to both free radar and open flight tracking in all 5 quarters from January 2024 to March 2025, and Colombia in the first 2. All 22 radar-dark country-quarters were dark to flight tracking too, but flight tracking was dark in 370 of all 396, so the overlap is expected.

**Corrected.** Checked 2026-12-26: Ran the script again: the same file, byte for byte. Rebuilt all 396 rows with separate code: no differences. The heading said four countries; it now says five, because Colombia was dark to both for two quarters.

- **Where we say it:** [MANIFESTO.md](../MANIFESTO.md), [adsb_ledger/results/FINDINGS.md](../adsb_ledger/results/FINDINGS.md)
- **5:** [`adsb_ledger/results/overlap_radar.csv`](../adsb_ledger/results/overlap_radar.csv), number of rows with `quarter` where iso3 SDN, dark_both 1. SDN
- **5:** [`adsb_ledger/results/overlap_radar.csv`](../adsb_ledger/results/overlap_radar.csv), number of rows with `quarter` where iso3 TCD, dark_both 1. TCD
- **5:** [`adsb_ledger/results/overlap_radar.csv`](../adsb_ledger/results/overlap_radar.csv), number of rows with `quarter` where iso3 LBY, dark_both 1. LBY
- **5:** [`adsb_ledger/results/overlap_radar.csv`](../adsb_ledger/results/overlap_radar.csv), number of rows with `quarter` where iso3 SSD, dark_both 1. SSD
- **2:** [`adsb_ledger/results/overlap_radar.csv`](../adsb_ledger/results/overlap_radar.csv), number of rows with `quarter` where iso3 COL, dark_both 1
- **22:** [`adsb_ledger/results/overlap_radar.csv`](../adsb_ledger/results/overlap_radar.csv), number of rows with `quarter` where radar_dark_share at least 0.25
- **370:** [`adsb_ledger/results/overlap_radar.csv`](../adsb_ledger/results/overlap_radar.csv), number of rows with `quarter` where flight_dark_share at least 0.25
- **396:** [`adsb_ledger/results/overlap_radar.csv`](../adsb_ledger/results/overlap_radar.csv), number of rows with `quarter`
- **File** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv): made 2026-12-16 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/aggregate.py`; rerun 2026-12-26: all 35 days downloaded again and counted by a separate program; the ledger rebuilt from them is the same, byte for byte
- **File** [`adsb_ledger/results/overlap_radar.csv`](../adsb_ledger/results/overlap_radar.csv): made 2026-12-16 with `python adsb_ledger/scripts/overlap_radar.py`; rerun 2026-12-26: the same file, byte for byte; all 396 rows also rebuilt with separate code, no differences
- **File** [`adsb_ledger/results/overlap_radar.md`](../adsb_ledger/results/overlap_radar.md): made 2026-12-16 with `python adsb_ledger/scripts/overlap_radar.py`; rerun 2026-12-26: the same file, byte for byte
- **File** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv): made 2026-12-26 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/second_network.py EXPOSURE_FOLDER`; never rerun since
- **Source:** [adsb.lol daily flight-tracking archive (Open Database License)](https://github.com/adsblol/globe_history_2026), read 2026-12-26 (all 35 sample days downloaded from the archive's release pages by script (the same address with _2024 and _2025 for earlier years))
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Second, separate check:** none; one method only. Partly checked. On a second flight network, OpenSky, enough planes were heard over 0% of the land of Sudan, Chad and Libya and 2% of South Sudan's in January to March 2025, one of the five quarters. The other quarters and the radar side rest on one count each here.
- **Still uncertain:** "Dark" means a quarter or more of the country was below our minimum, not that nothing was seen.
- **Still uncertain:** Dark to flight tracking includes land where few planes fly at all.
- **Still uncertain:** Free camera satellites and paid images could still see these countries.

### A list of 39 dated decisions that limited, delayed or changed what satellites could show the public, each with its source.

**Corrected.** Checked 2026-12-26: Opened the sources of all 39 rows again (all rows on the US, China, Taiwan and Ukraine included). Withdrew two rows, added a denial, an official statement and a refusal to comment, and fixed the wording of rows 17 and 22.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **39:** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv), number of rows with `id`
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [Columbia Journalism Review, "Blind Spots", 11 May 2026](https://cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [US rule 15 CFR 960.9, limited-operations directives](https://www.law.cornell.edu/cfr/text/15/960.9), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [EU Regulation 1159/2013](https://eur-lex.europa.eu/eli/reg_del/2013/1159/oj/eng), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** none; one method only. Each row was compared with its own source. 12 of the 39 rows still have one address. Most of those are the law or the agency page itself; rows 3a and 5 are news reports on Gaza, where no new work is done. Twelve single-source rows gained another source on 26 December 2026, and that changed rows 7 and 24.
- **Still uncertain:** The web tool answers questions about a page and often reads a stored copy, not the live one. Quotes were checked through it, not by eye on the live page.
- **Still uncertain:** The list is what we found, not everything there is.
- **Still uncertain:** One row (18a) cites a page that has since gone; the quote was found in a stored copy.

### US rules let the government order imaging companies to stop collecting or sharing for a time. As of November 2023 and May 2026 it was reported never to have formally used that power.

**Holds.** Checked 2026-12-26: Opened the source again and compared date, actor and quote.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 4 and 4a:** from [US rule 15 CFR 960.9, limited-operations directives](https://www.law.cornell.edu/cfr/text/15/960.9)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [US rule 15 CFR 960.9, limited-operations directives](https://www.law.cornell.edu/cfr/text/15/960.9), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Defense One, 8 November 2023](https://defenseone.com/technology/2023/11/us-says-it-wont-tell-space-imagery-companies-stop-showing-gaza-photos/391851), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Columbia Journalism Review, "Blind Spots", 11 May 2026](https://cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. Two outlets, two and a half years apart, say so.
- **Still uncertain:** That a power was never used cannot be proved from outside. If it was used in secret, these sources would not show it.

### In April 2026 Planet told customers that the US government had asked all satellite image providers to hold back images of Iran and the wider conflict area with no end date.

**Holds.** Checked 2026-12-26: Opened four reports and compared them. Added the Pentagon's refusal to comment.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 11, 12 and 15:** from [Columbia Journalism Review, "Blind Spots", 11 May 2026](https://cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [Columbia Journalism Review, "Blind Spots", 11 May 2026](https://cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Al Jazeera, 5 April 2026](https://aljazeera.com/news/2026/4/5/us-satellite-firm-planet-labs-announces-blackout-on-war-on-iran-images), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Reuters, April 2026, copy at bdnews24](https://bdnews24.com/world/middle-east/16fa9d9b69d7), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Bloomberg, 2026, on imagery limits](https://www.bloomberg.com/graphics/2026-satellite-imagery-restrictions-iran/), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. Several outlets quote the same email. That confirms the email, not the request.
- **Still uncertain:** The government request is known only from Planet's own email. The Pentagon would not comment.
- **Still uncertain:** Vantor told Reuters the government had not contacted it, which does not fit "all providers".
- **Still uncertain:** That governments kept access is Bloomberg's report of a Planet spokesperson.

### Planet lifted some of its limits on 1 July 2026, mainly over Iran. Most of the hold over the Gulf was still in place in late August.

**Corrected.** Checked 2026-12-26: Looked for a source on what changed in July 2026 and found one. We used to say that the sources disagreed on whether the hold still ran; they fit together.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **1 July:** from [Middle East Eye, 28 August 2026](https://www.middleeasteye.net/news/us-satellite-imagery-restrictions-leave-journalists-dark-iran-and-gaza)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [Via Satellite, opinion, 22 October 2026](https://www.satellitetoday.com/opinion/2026/10/22/the-question-gulf-buyers-are-now-asking-who-can-switch-this-off/), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [The Defense Post, 30 November 2026](https://thedefensepost.com/2026/11/30/us-restricts-mideast-satellite-imagery/), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [US House Intelligence Committee, 20 July 2026](https://intelligence.house.gov/2026/07/20/house-intelligence-committee-passes-fy2027-intelligence-authorization-act-out-of-committee/), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Middle East Eye, 28 August 2026](https://www.middleeasteye.net/news/us-satellite-imagery-restrictions-leave-journalists-dark-iran-and-gaza), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** none; one method only. Middle East Eye is the only outlet found that says what changed. Two others fit it: a SatNews headline of 5 July and an opinion piece of October saying the policy still runs.
- **Still uncertain:** No statement by Planet about the July change was found.
- **Still uncertain:** What applies after October 2026 is not known.
- **Still uncertain:** The SatNews page could not be opened, only its headline.
- **Still uncertain:** Whether the House committee's bill became law was not checked.

### In March 2025 the US suspended Ukraine's accounts in a US-paid portal for commercial satellite images. Users said access was back by 12 March.

**Holds.** Checked 2026-12-26: Opened the source again and compared date, actor and quote.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 9:** from [Breaking Defense, 7 March 2025](https://breakingdefense.com/2025/03/nga-suspends-ukraines-access-to-commercial-satellite-imagery)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [Breaking Defense, 7 March 2025](https://breakingdefense.com/2025/03/nga-suspends-ukraines-access-to-commercial-satellite-imagery), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Kyiv Independent, 12 March 2025](https://kyivindependent.com/nobot/maxar-technologies-restores-ukraines-access-to-high-resolution-satellite-imagery), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. The US agency and the company each confirmed the suspension in their own words. The restoration has one origin.
- **Still uncertain:** The day access came back rests on unnamed users quoted by one Ukrainian outlet, repeated by others.

### In January 2023 the US sanctioned a Chinese firm, its Luxembourg arm and Russian firms over satellite images of Ukraine.

**Holds.** Checked 2026-12-26: Opened the source again and compared date, actor and quote.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 6:** from [US Treasury, 26 January 2023](https://home.treasury.gov/news/press-releases/jy1220)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [US Treasury, 26 January 2023](https://home.treasury.gov/news/press-releases/jy1220), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Global Times (Chinese state media), 29 January 2023](https://globaltimes.cn/page/202301/1284442.shtml), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [South China Morning Post on Spacety's denial, January 2023](https://scmp.com/news/china/diplomacy/article/3208451/chinese-satellite-start-named-us-sanctions-aimed-wagner-group-denies-aiding-russia-ukraine-war), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. The company itself answered in January 2023. It denied any dealings with the parties named and any military use. That confirms the sanctions, and disputes the reason for them.
- **Still uncertain:** The two sides disagree on whether the images served Wagner. Nothing public settles it.
- **Still uncertain:** One of the two reports of the denial is Chinese state media.

### In May 2024 Ukraine's defence ministry said one large satellite company, not named, was willing to sign a memorandum to limit images of Ukraine.

**Corrected.** Checked 2026-12-26: Looked for a second source, and found that our one source was the odd one out. The row and this claim used to say that a memorandum had been signed with several companies.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 7:** from [LB.ua, 1 May 2024](https://en.lb.ua/news/2024/05/01/28834_ministry_defence_agrees.html)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [Kyiv Independent, 1 May 2024](https://kyivindependent.com/ukraine-working-to-limit-satellite-imaging-of-ukrainian-territory), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [LB.ua, 1 May 2024](https://en.lb.ua/news/2024/05/01/28834_ministry_defence_agrees.html), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Censor.net, 1 May 2024](https://censor.net/en/news/3487289/the_ministry_of_defense_wants_to_limit_space_filming_over_ukraine), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Forbes Ukraine, 1 May 2024, in Russian](https://forbes.ua/ru/news/minoboroni-domovlyaetsya-z-odnieyu-z-suputnikovikh-kompaniy-pro-obmezhennya-zyomki-teritorii-ukraini-01052024-20929), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. Five other outlets carry the deputy minister's words, and they contradict what we said. They give one company, "willing to sign". Only the Kyiv Independent says signed, with several.
- **Still uncertain:** The outlets conflict on whether anything had been signed by 1 May 2024. The ministry's own post was not opened, only reports that quote it.
- **Still uncertain:** The text is not public and the company is not named, so what it changed is unknown.

### In July 2024 the Finnish firm ICEYE said images related to Ukraine are not shared with hostile countries.

**Holds.** Checked 2026-12-26: Opened the source again and compared date, actor and quote.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 8:** from [ICEYE press release, 8 July 2024](https://www.iceye.com/press/press-releases/iceye-strengthens-cooperation-with-the-ministry-of-defense-of-ukraine)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [ICEYE press release, 8 July 2024](https://www.iceye.com/press/press-releases/iceye-strengthens-cooperation-with-the-ministry-of-defense-of-ukraine), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Kyiv Post on the ministry's announcement, 9 July 2024, in Ukrainian](https://www.kyivpost.com/uk/post/35529), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Via Satellite, 8 July 2024](https://www.satellitetoday.com/government-military/2024/07/08/iceye-limits-satellite-imaging-over-ukraine-in-deal-with-ukrainian-mod), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. Ukraine's defence ministry announced the same memorandum, and its deputy minister thanked the company for limiting images of Ukraine. The promise itself has one source, the company.
- **Still uncertain:** It is the company's promise. Nobody outside has checked it here.

### In April 2025 the US State Department accused a Chinese satellite firm of supporting Houthi attacks. The firm denied it.

**Corrected.** Checked 2026-12-26: Opened the report, looked for the firm's answer, found it and added it.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 10:** from [The National, 17 April 2025](https://www.thenationalnews.com/news/us/2025/04/17/china-houthis-yemen-satellite-images)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [The National, 17 April 2025](https://www.thenationalnews.com/news/us/2025/04/17/china-houthis-yemen-satellite-images), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Middle East Monitor, 20 April 2025](https://www.middleeastmonitor.com/20250420-chinese-satellite-company-rejects-us-accusation-of-supporting-houthis/), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [South China Morning Post, 18 April 2025](https://www.scmp.com/news/world/middle-east/article/3306997/us-says-chinese-satellite-firm-supporting-houthi-attacks-us-interests), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. A third outlet quotes the spokesperson saying it on the record at a briefing. The denial comes from another. That confirms both were said, not who is right.
- **Still uncertain:** An accusation is not proof. No evidence was published with it.
- **Still uncertain:** Before 26 December 2026 the row left out the denial.
- **Still uncertain:** The charge first came out in the Financial Times from unnamed US officials.

### In May 2026 Chinese state media reported a first security review for exporting satellite image data, in Hainan.

**Holds.** Checked 2026-12-26: Opened the source again and compared date, actor and quote.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 27:** from [CGTN (Chinese state media), 19 May 2026](https://news.cgtn.com/news/2026-05-19/China-completes-first-remote-sensing-data-export-security-review-1NgBskkZVYY/p.html)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [CGTN (Chinese state media), 19 May 2026](https://news.cgtn.com/news/2026-05-19/China-completes-first-remote-sensing-data-export-security-review-1NgBskkZVYY/p.html), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [CCTV News, 18 May 2026, copy at Huanqiu, in Chinese](https://china.huanqiu.com/article/4RcKNhDEbY5), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** none; one method only. CCTV News reported it a day earlier. But CGTN and CCTV are one state broadcaster, and both cite the same Hainan office.
- **Still uncertain:** State media is the only source. "First" is its word.
- **Still uncertain:** Neither report names the company or the rule.

### In May 2026 the US sanctioned three Chinese firms over satellite images and Iran. One was listed for publishing open-source images of US military activity.

**Holds.** Checked 2026-12-26: Opened the source again and compared date, actor and quote.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 30:** from [US State Department fact sheet, 8 May 2026, copy at Iran Watch](https://www.iranwatch.org/library/governments/united-states/executive-branch/department-state/fact-sheet-disrupting-irans-overseas-military-procurement-networks)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [US State Department fact sheet, 8 May 2026, copy at Iran Watch](https://www.iranwatch.org/library/governments/united-states/executive-branch/department-state/fact-sheet-disrupting-irans-overseas-military-procurement-networks), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [US Treasury sanctions notice, 8 May 2026](https://ofac.treasury.gov/recent-actions/20260508_33), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [The Star, from the South China Morning Post, 18 May 2026](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/05/18/chinese-company-that-tracked-us-bombers-over-iran-wears-sanctions-with-pride), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Bloomberg, 9 May 2026](https://bloomberg.com/news/articles/2026-05-09/us-sanctions-chinese-satellite-imagery-companies-over-iran-war), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. One of the three firms, MizarVision, showed the US sanctions notice in its own job advert on 17 May 2026. Bloomberg names the same three firms.
- **Still uncertain:** These are the US government's reasons. The State Department text was read in a copy kept by Iran Watch.
- **Still uncertain:** The company did not answer the charge itself.

### China's 2017 mapping law lets foreigners survey there only with approval from the civil and military mapping offices.

**Holds.** Checked 2026-12-26: Read Article 8 in two English translations in place of a legal site's summary.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 33:** from [China Justice Observer, summary of the 2017 mapping law](https://www.chinajusticeobserver.com/law/x/surveying-and-mapping-law-20170427)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [China Justice Observer, summary of the 2017 mapping law](https://www.chinajusticeobserver.com/law/x/surveying-and-mapping-law-20170427), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [China's Surveying and Mapping Law, English translation held by the UN food agency (FAOLEX)](https://faolex.fao.org/docs/pdf/chn173733.pdf), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [China's Surveying and Mapping Law, English translation at LexisNexis China](https://www.lexiscn.com/law/law-english-1-3063696-T.html?eng=0), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. Article 8 was read in two separate English translations. They say the same.
- **Still uncertain:** The Chinese text was not read, and neither translation is marked as official.

### In May 2026 Taiwan's digital ministry said it had settled with the defence ministry to mask images of sensitive military sites, and met Apple, Google and Microsoft about it.

**Holds.** Checked 2026-12-26: Opened the source again and compared date, actor and quote.

- **Where we say it:** [access_ledger/README.md](../access_ledger/README.md)
- **row 34:** from [United Daily News (Taiwan), 22 May 2026, in Chinese](https://udn.com/news/story/10930/9519254)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [United Daily News (Taiwan), 22 May 2026, in Chinese](https://udn.com/news/story/10930/9519254), read 2026-12-26 (read through a web fetch tool, which may give a stored copy, in translation)
- **Source:** [iThome (Taiwan), 22 May 2026, in Chinese](https://www.ithome.com.tw/news/176064), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Public Television Service (Taiwan), 22 May 2026, in Chinese](https://news.pts.org.tw/article/809536), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. Two other Taiwanese outlets reported it the same day. One quotes the ministry saying it had settled with the defence ministry and would mask in stages.
- **Still uncertain:** All read in translation.
- **Still uncertain:** Public television quotes the defence ministry separately and does not say that it agreed.
- **Still uncertain:** What has been masked since is not known.
- **Still uncertain:** The row names no site and must stay that way.

### In 2018 the public could follow 69 days at sea for every hundred fishing days that the Pacific tuna belt's net boats reported. By 2024 it was 18.

**Holds.** Checked 2026-12-27: Pass marks for the same boats, the longliners and the reported days were written down before the boat-by-boat file was opened. A first version in separate code gave the same three results. The checks near land, in other oceans and under other labels were added afterwards.

- **Where we say it:** [gapwatch/ledger/fishing/README.md](../gapwatch/ledger/fishing/README.md)
- **69:** [`gapwatch/ledger/fishing/trackers.csv`](../gapwatch/ledger/fishing/trackers.csv), `tracked_per_100_reported` where year 2018, longitudes all
- **18:** [`gapwatch/ledger/fishing/trackers.csv`](../gapwatch/ledger/fishing/trackers.csv), `tracked_per_100_reported` where year 2024, longitudes all
- **-60.0%:** [`gapwatch/ledger/fishing/same_boats.csv`](../gapwatch/ledger/fishing/same_boats.csv), `change` where gear purse seine, flag all. The middle one of the net boats heard in both 2018 and 2024: its change in tracked hours
- **-5.9%:** [`gapwatch/ledger/fishing/same_boats.csv`](../gapwatch/ledger/fishing/same_boats.csv), `change` where gear longline, flag all. The same for the long-line boats
- **File** [`gapwatch/ledger/fishing/labels.csv`](../gapwatch/ledger/fishing/labels.csv): made 2026-12-27 with `python gapwatch/scripts/quiet_trackers.py --box 130,-20,210,20 --years 2017,2018,2019,2020,2021,2022,2023,2024 --same-boats 2018,2024 --commission WCPFC --local gapwatch/local --out gapwatch/ledger/fishing`; never rerun since
- **File** [`gapwatch/ledger/fishing/same_boats.csv`](../gapwatch/ledger/fishing/same_boats.csv): made 2026-12-27 with `python gapwatch/scripts/quiet_trackers.py --box 130,-20,210,20 --years 2017,2018,2019,2020,2021,2022,2023,2024 --same-boats 2018,2024 --commission WCPFC --local gapwatch/local --out gapwatch/ledger/fishing`; rerun 2026-12-27: same file again after the script also began counting every other boat label
- **File** [`gapwatch/ledger/fishing/trackers.csv`](../gapwatch/ledger/fishing/trackers.csv): made 2026-12-27 with `python gapwatch/scripts/quiet_trackers.py --box 130,-20,210,20 --years 2017,2018,2019,2020,2021,2022,2023,2024 --same-boats 2018,2024 --commission WCPFC --local gapwatch/local --out gapwatch/ledger/fishing`; rerun 2026-12-27: same file again after the script also began counting every other boat label
- **Source:** [Global AIS-based Apparent Fishing Effort Dataset, version 3.0, Global Fishing Watch](https://doi.org/10.5281/zenodo.14982712), read 2026-12-27 (monthly files by fleet for 2017 to 2024, daily files by boat for 2018 and 2024, and the boat list, read by script; notes on known problems read in full)
- **Source:** [Global tuna fishing effort reported to the commissions (level 0), IRD and FIRMS](https://doi.org/10.5281/zenodo.20834708), read 2026-12-27 (global_effort_ird_1950_2024_public_harmonized.csv, read by script)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** none; one method only. Same boats: the 110 net boats heard in both years, against 795 longliners in the same water. Near land against far from it. Net boats in other oceans. Every other boat label, in case net boats were filed under another name: those gained 10,613 tracked days while net boats lost 26,368, so that explains at most 40%. All of these use the same tracking source, so a fault in that source could still explain part of the fall. The fishing days come from a separate source, the fleets' own reports.
- **Still uncertain:** Every tracker number comes from one source, Global Fishing Watch, which calls 2024 provisional.
- **Still uncertain:** Its count of net boats' days in the Indian Ocean was eight times as high in 2024 as in 2018, so its sorting or hearing of boats can change a lot.
- **Still uncertain:** Net boats in the Atlantic also fell, by 39%, so the change is not only in the Pacific belt.
- **Still uncertain:** A tracked day is 24 tracked hours at sea, which may be travel. A reported fishing day is counted by the fleet. The ratio is a trend, not an exact share.
- **Still uncertain:** Many Indonesian and Philippine boats never had trackers. That lowers the ratio in every year.
- **Still uncertain:** We do not know why the trackers went quiet. It does not show that any boat broke a rule, and governments follow licensed boats with a separate system.
- **Still uncertain:** Fleets that reported their work in another unit are not in the reported days.
- **Still uncertain:** A 2026 paper in npj Ocean Sustainability covers close ground and its site was down when we tried to read it, so we can't say this is new.

### In 2024, 93% of the tuna fishing hours that could be tracked in the Pacific tuna belt happened in places where Europe's free radar took no picture all year.

**Holds.** Checked 2026-12-27: Counted with two scripts, on 0.25 and 0.1 degree squares, and with picture edges moved out by 15 km: 92% to 93% each time for 2024.

- **Where we say it:** [gapwatch/ledger/fishing/README.md](../gapwatch/ledger/fishing/README.md)
- **93%:** [`gapwatch/ledger/fishing/effort.csv`](../gapwatch/ledger/fishing/effort.csv), `share_no_picture` where year 2024, gear all, flag all, waters all
- **93%, NASA's copy:** [`gapwatch/ledger/fishing/nasa/effort.csv`](../gapwatch/ledger/fishing/nasa/effort.csv), `share_no_picture` where year 2024, gear all, flag all, waters all
- **92% in 2022, NASA's copy:** [`gapwatch/ledger/fishing/nasa/effort.csv`](../gapwatch/ledger/fishing/nasa/effort.csv), `share_no_picture` where year 2022, gear all, flag all, waters all
- **66% of reported catch came from squares with no picture at all:** [`gapwatch/ledger/fishing/catch.csv`](../gapwatch/ledger/fishing/catch.csv), `none_seen` where year 2024, gear all
- **84% of reported catch if spread evenly:** [`gapwatch/ledger/fishing/catch.csv`](../gapwatch/ledger/fishing/catch.csv), `even` where year 2024, gear all
- **File** [`gapwatch/ledger/fishing/catch.csv`](../gapwatch/ledger/fishing/catch.csv): made 2026-12-27 with `python gapwatch/scripts/fishing_dark.py --box 130,-20,210,20 --years 2018,2019,2020,2021,2022,2023,2024 --commission WCPFC --local gapwatch/local --out gapwatch/ledger/fishing`; never rerun since
- **File** [`gapwatch/ledger/fishing/effort.csv`](../gapwatch/ledger/fishing/effort.csv): made 2026-12-27 with `python gapwatch/scripts/fishing_dark.py --box 130,-20,210,20 --years 2018,2019,2020,2021,2022,2023,2024 --commission WCPFC --local gapwatch/local --out gapwatch/ledger/fishing`; never rerun since
- **File** [`gapwatch/ledger/fishing/nasa/effort.csv`](../gapwatch/ledger/fishing/nasa/effort.csv): made 2026-12-27 with `GitHub workflow gapwatch.yml, job fishing (run 52081988262), read back from its log`; never rerun since
- **Source:** [Global AIS-based Apparent Fishing Effort Dataset, version 3.0, Global Fishing Watch](https://doi.org/10.5281/zenodo.14982712), read 2026-12-27 (monthly files by fleet for 2017 to 2024, daily files by boat for 2018 and 2024, and the boat list, read by script; notes on known problems read in full)
- **Source:** [Global monthly catches from tuna fisheries by 1 and 5 degree squares (level 0), FIRMS](https://doi.org/10.5281/zenodo.21115261), read 2026-12-27 (public file, read by script)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-27 (every search for this folder, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** yes. NASA's copy of the radar archive, searched on GitHub's machines in every mode, gives 92.9% for 2024 and 91.8% for 2022. Catch reported by the fleets, which doesn't depend on trackers, gives 66% to 84% for 2024.
- **Still uncertain:** It covers fishing that could be tracked. Boats with no tracker are missing from the hours, but not from the catch.
- **Still uncertain:** It counts tracked hours, and long-line boats make up most of them. For net boats alone the 2024 share is 79%.
- **Still uncertain:** A square counts as pictured if one picture covered its middle once in the year, which is far too seldom to watch fishing.
- **Still uncertain:** Radar satellites are known to skip most open ocean. We found no published count for this fishery, but we could have missed one.
- **Still uncertain:** Private radar, NISAR and the radar satellites of Canada and Japan are not counted. Pacific governments get some of those pictures.
- **Still uncertain:** A missing picture does not show that anything happened there.

### Of 9,746 times in 2017 to 2019 when a fishing boat in the Pacific tuna belt had probably switched its tracker off, a radar picture covered its likely path 2.2% of the time.

**Holds.** Checked 2026-12-27: Two versions of the code gave the same share for the belt. The second fixed how pictures east of Greenwich were matched, which only changed the West Africa row.

- **Where we say it:** [gapwatch/ledger/fishing/README.md](../gapwatch/ledger/fishing/README.md)
- **9,746:** [`gapwatch/ledger/fishing/switchoffs.csv`](../gapwatch/ledger/fishing/switchoffs.csv), `switch_offs` where region Pacific tuna belt
- **2.2%:** [`gapwatch/ledger/fishing/switchoffs.csv`](../gapwatch/ledger/fishing/switchoffs.csv), `on_path` where region Pacific tuna belt
- **18% off West Africa:** [`gapwatch/ledger/fishing/switchoffs.csv`](../gapwatch/ledger/fishing/switchoffs.csv), `on_path` where region Off West Africa
- **File** [`gapwatch/ledger/fishing/switchoffs.csv`](../gapwatch/ledger/fishing/switchoffs.csv): made 2026-12-27 with `python gapwatch/scripts/switchoff_looks.py --regions gapwatch/data/fishing_regions.csv --belt "Pacific tuna belt" --local gapwatch/local --out gapwatch/ledger/fishing`; never rerun since
- **Source:** [AIS disabling events, Welch and others 2022, Hot spots of unseen fishing vessels](https://doi.org/10.5281/zenodo.6984506), read 2026-12-27 (the study's event list, read by script; the paper read at pmc.ncbi.nlm.nih.gov/articles/PMC9629714)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-27 (every search for this folder, by script, through the catalogue's public search address)
- **Second, separate check:** none; one method only. One archive and one list of switch-offs. A looser test, any picture within 54 nautical miles of the likely path, gives 7.9%.
- **Still uncertain:** A switch-off is the judgement of a published method with a stated precision of 86%, not proof.
- **Still uncertain:** The path is a straight line at a steady speed. The boat may have gone elsewhere.
- **Still uncertain:** It covers 2017 to 2019 only, and only places more than 50 nautical miles from land.
- **Still uncertain:** The Northwest Pacific was seen even less: 0.1%.

### Of the war deaths UCDP could tie to a known place, 1% to 6% a year from 2022 to 2025 happened where free radar was dark.

**Holds.** Checked 2026-12-26: Counted deaths and places again from UCDP's own file, then searched the live archive for every placed event of 2021 to 2025 with new code (tools/recount.py). For most wars, we counted countries: of the 28 with at least 1,000 placed deaths from 2022 to 2024, 26 had under 10% dark. The other two are Sudan and the Central African Republic.

- **Where we say it:** [conflict-dark](../site/views/conflict-dark.json) page, [EDITORIAL.md](../EDITORIAL.md), [README.md](../README.md), [gapwatch/ledger/conflict/README.md](../gapwatch/ledger/conflict/README.md)
- **1%:** [`gapwatch/ledger/conflict/finer_outlines/totals.csv`](../gapwatch/ledger/conflict/finer_outlines/totals.csv), min of `share_deaths_dark_10m`. the lowest year, 2022
- **6%:** [`gapwatch/ledger/conflict/finer_outlines/totals.csv`](../gapwatch/ledger/conflict/finer_outlines/totals.csv), max of `share_deaths_dark_10m`. the highest year, 2024
- **1% in the new count:** [`gapwatch/ledger/conflict/recount.csv`](../gapwatch/ledger/conflict/recount.csv), `share_deaths_dark` where scope World, period 2022
- **6% in the new count:** [`gapwatch/ledger/conflict/recount.csv`](../gapwatch/ledger/conflict/recount.csv), `share_deaths_dark` where scope World, period 2024
- **560,291 deaths with a usable place, 2021 to 2025:** [`gapwatch/ledger/conflict/unplaced.csv`](../gapwatch/ledger/conflict/unplaced.csv), sum of `deaths_placed`
- **596,757 deaths tied only to a region or country:** [`gapwatch/ledger/conflict/unplaced.csv`](../gapwatch/ledger/conflict/unplaced.csv), sum of `deaths_unplaced`
- **about half have no exact place:** [`gapwatch/ledger/conflict/unplaced.csv`](../gapwatch/ledger/conflict/unplaced.csv), sum of `deaths_unplaced`
- **52%:** [`gapwatch/ledger/conflict/unplaced.csv`](../gapwatch/ledger/conflict/unplaced.csv), sum of `deaths_unplaced`
- **3.5% of the second list outside Sudan, 2022:** [`gapwatch/ledger/conflict/second_list/world.csv`](../gapwatch/ledger/conflict/second_list/world.csv), `middle` where method as planned, area World without Sudan, period 2022
- **3.0% outside Sudan, 2023:** [`gapwatch/ledger/conflict/second_list/world.csv`](../gapwatch/ledger/conflict/second_list/world.csv), `middle` where method as planned, area World without Sudan, period 2023
- **2.5% outside Sudan, 2024:** [`gapwatch/ledger/conflict/second_list/world.csv`](../gapwatch/ledger/conflict/second_list/world.csv), `middle` where method as planned, area World without Sudan, period 2024
- **0.7% outside Sudan, 2025:** [`gapwatch/ledger/conflict/second_list/world.csv`](../gapwatch/ledger/conflict/second_list/world.csv), `middle` where method as planned, area World without Sudan, period 2025
- **File** [`gapwatch/ledger/conflict/exposure.csv`](../gapwatch/ledger/conflict/exposure.csv): made 2026-12-17 with `gapwatch exposure --events gapwatch/local/ucdp/ged_2021_2025.csv --from-year 2021 --to-year 2025 --at point --part N/6 (six parts), then gapwatch exposure-merge`; rerun 2026-12-26: Sudan, 2021 to 2025: the same five rows. The other countries were counted with separate code (recount.csv)
- **File** [`gapwatch/ledger/conflict/finer_outlines/totals.csv`](../gapwatch/ledger/conflict/finer_outlines/totals.csv): made 2026-12-17 with `python gapwatch/scripts/finer_outlines.py pick, then gapwatch exposure --at point --outlines 10m, then python gapwatch/scripts/finer_outlines.py join (full commands at the top of the script)`; rerun 2026-12-26: All 8,029 left-out events of 2021 to 2025 searched again in the live archive: the same file, byte for byte. The 2026 row was not run again.
- **File** [`gapwatch/ledger/conflict/recount.csv`](../gapwatch/ledger/conflict/recount.csv): made 2026-12-26 with `python tools/recount.py deaths --events GEDEvent_v26_1.csv --cache local/recount`; never rerun since
- **File** [`gapwatch/ledger/conflict/second_list/world.csv`](../gapwatch/ledger/conflict/second_list/world.csv): made 2026-12-26 with `written by the same second_list.py count command`; never rerun since
- **File** [`gapwatch/ledger/conflict/totals.csv`](../gapwatch/ledger/conflict/totals.csv): made 2026-12-17 with `gapwatch exposure --events gapwatch/local/ucdp/ged_2021_2025.csv --from-year 2021 --to-year 2025 --at point --part N/6 (six parts), then gapwatch exposure-merge`; rerun 2026-12-26: Added up again from exposure.csv with other code: the same
- **File** [`gapwatch/ledger/conflict/unplaced.csv`](../gapwatch/ledger/conflict/unplaced.csv): made 2026-12-23 with `python gapwatch/scripts/unplaced_deaths.py gapwatch/local/ucdp/GEDEvent_v26_1.csv --from-year 2021 --to-year 2025 --out gapwatch/ledger/conflict/unplaced.csv`; rerun 2026-12-26: The same file, byte for byte
- **Source:** [UCDP Georeferenced Event Dataset, version 26.1](https://ucdp.uu.se/downloads/ged/ged261-csv.zip), read 2026-12-26 (file GEDEvent_v26_1.csv, downloaded from UCDP on 23 December 2026 and counted again today; SHA-256 61c3bf0a86374778343ba30c28a18b1fe739e2c33a76055504427eded4f8be27)
- **Source:** [UCDP GED codebook, version 26.1](https://ucdp.uu.se/downloads/ged/ged261.pdf), read 2026-12-26 (downloaded from UCDP; the entry where_prec says what each level of place means)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Insecurity Insight incident data: health care, education, aid workers, camps, explosive weapons](https://data.humdata.org/organization/insecurity-insight), read 2026-12-26 (the five worldwide incident files, downloaded from HDX; licence CC BY-SA; exact places are hidden by the publisher, the state is given)
- **Source:** [Sudan's state outlines, UN OCHA](https://data.humdata.org/dataset/cod-ab-sdn), read 2026-12-26 (file sdn_admin1.geojson, downloaded from HDX; licence CC BY-IGO)
- **Second, separate check:** none; one method only. Not confirmed by a separate method. All 103,143 placed events were counted again with new code and gave 1.2%, 2.3%, 5.7% and 3.9%, but from the same list and the same archive. A second list, of incidents and not deaths, gives 3.5%, 3.0%, 2.5% and 0.7% outside Sudan for 2022 to 2025. We had said at most 3% would count as agreement, so 2022 failed. The rough step was using whole-country shares: with seven more countries split by state, which we did not plan, 2022 falls to 2.7%. With Sudan included, 4% to 11% of that list's incidents were dark each year, because it records more of Sudan.
- **What else would give this number?** The dark places could be the ones nobody reports from. **Open.** This count can't tell. It holds only deaths that were reported and placed.
- **A share of what?** war deaths tied to a known place. Left out: 52% of recorded deaths, which are tied only to a region, a country or a vague area; they have their own record.
- **Still uncertain:** 52% of the deaths UCDP recorded from 2021 to 2025 are not in this share, because it ties them only to a region, a country or a vague area. They were counted on their own on 28 December 2026: see the record on all recorded deaths.
- **Still uncertain:** UCDP lists only what its sources reported. A place nobody reported from has no deaths in the list, and such places may be the dark ones.
- **Still uncertain:** Known place is generous. It includes events placed within 25 km, and events placed at the centre of a district.
- **Still uncertain:** No script was kept for two small steps: cutting UCDP's file to 2021 to 2025, and joining in the events the coarse map left out. The new count needs neither.
- **Still uncertain:** Dark means fewer than three passes in the quarter. Pictures from paid satellites, and free photos, are not counted.

### Counting every war death UCDP recorded, with a known place or not, at least 6 in 10 happened where free radar was looking, in every year from 2022 to 2025.

**Holds.** Checked 2026-12-28: Rules and pass marks written and committed first (gapwatch/docs/preregistration_unplaced.md). For deaths UCDP can place, the place was hidden and the true share fell between the lowest and highest in 161 of 161 country-years.

- **Where we say it:** [conflict-dark](../site/views/conflict-dark.json) page, [README.md](../README.md), [gapwatch/ledger/conflict/unplaced/README.md](../gapwatch/ledger/conflict/unplaced/README.md)
- **6 in 10, the rest being at most 38% dark in the worst year, 2024:** [`gapwatch/ledger/conflict/unplaced/bounds.csv`](../gapwatch/ledger/conflict/unplaced/bounds.csv), max of `share_high`
- **at most 13% of all deaths dark in 2022:** [`gapwatch/ledger/conflict/unplaced/bounds.csv`](../gapwatch/ledger/conflict/unplaced/bounds.csv), `share_high` where rule wide, area World, period 2022
- **at most 20% of all deaths dark in 2023:** [`gapwatch/ledger/conflict/unplaced/bounds.csv`](../gapwatch/ledger/conflict/unplaced/bounds.csv), `share_high` where rule wide, area World, period 2023
- **at most 38% of all deaths dark in 2024:** [`gapwatch/ledger/conflict/unplaced/bounds.csv`](../gapwatch/ledger/conflict/unplaced/bounds.csv), `share_high` where rule wide, area World, period 2024
- **at most 10% of all deaths dark in 2025:** [`gapwatch/ledger/conflict/unplaced/bounds.csv`](../gapwatch/ledger/conflict/unplaced/bounds.csv), `share_high` where rule wide, area World, period 2025
- **no dark square over any of Ukraine's 195,179 unplaced deaths in NASA's copy:** [`gapwatch/ledger/conflict/unplaced/nasa.csv`](../gapwatch/ledger/conflict/unplaced/nasa.csv), sum of `could_be_dark` where archive_copy NASA, area Ukraine
- **nor over Ethiopia's 162,742:** [`gapwatch/ledger/conflict/unplaced/nasa.csv`](../gapwatch/ledger/conflict/unplaced/nasa.csv), sum of `could_be_dark` where archive_copy NASA, area Ethiopia
- **195,179 deaths in Ukraine:** [`gapwatch/ledger/conflict/unplaced/nasa.csv`](../gapwatch/ledger/conflict/unplaced/nasa.csv), sum of `deaths_unplaced` where archive_copy NASA, area Ukraine
- **162,742 deaths in Ethiopia:** [`gapwatch/ledger/conflict/unplaced/nasa.csv`](../gapwatch/ledger/conflict/unplaced/nasa.csv), sum of `deaths_unplaced` where archive_copy NASA, area Ethiopia
- **File** [`gapwatch/ledger/conflict/unplaced/bounds.csv`](../gapwatch/ledger/conflict/unplaced/bounds.csv): made 2026-12-28 with `python gapwatch/scripts/unplaced_bounds.py gapwatch/local/ucdp/GEDEvent_v26_1.csv --regions gapwatch/local/ne_10m_admin_1_states_provinces.geojson --cache gapwatch/local/recount --out gapwatch/ledger/conflict/unplaced`; rerun 2026-12-28: Run again the same day from the same download: every number the same
- **File** [`gapwatch/ledger/conflict/unplaced/nasa.csv`](../gapwatch/ledger/conflict/unplaced/nasa.csv): made 2026-12-28 with `python gapwatch/scripts/unplaced_nasa.py gapwatch/local/ucdp/GEDEvent_v26_1.csv --out gapwatch/ledger/conflict/unplaced/nasa.csv`; rerun 2026-12-28: Run again the same day from the same download: every number the same
- **Source:** [UCDP Georeferenced Event Dataset, version 26.1](https://ucdp.uu.se/downloads/ged/ged261-csv.zip), read 2026-12-26 (file GEDEvent_v26_1.csv, downloaded from UCDP on 23 December 2026 and counted again today; SHA-256 61c3bf0a86374778343ba30c28a18b1fe739e2c33a76055504427eded4f8be27)
- **Source:** [UCDP GED codebook, version 26.1](https://ucdp.uu.se/downloads/ged/ged261.pdf), read 2026-12-26 (downloaded from UCDP; the entry where_prec says what each level of place means)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** yes. NASA's copy of the archive, by whole countries, with other outlines and no shared counting code: at most 1.0%, 2.5%, 8.9% and 4.8% of all recorded deaths could have been dark in 2022 to 2025. That count keeps each death inside the country UCDP names, so it is tighter. The event list is the same one.
- **What else would give this number?** All the deaths with no exact place could have been in the few dark corners. **Ruled out.** That is what the 6 in 10 already assumes. Every such death is counted as dark if any square it could have been in was dark.
- **A share of what?** all war deaths UCDP recorded that year, placed or not. Left out: deaths no source reported.
- **Still uncertain:** UCDP lists only what its sources reported. A place with no radar and no reporters shows nothing here.
- **Still uncertain:** "At least 6 in 10" is the worst case. It is probably more than 9 in 10, but that rests on a rule added after the count was seen, and on UCDP being right that a death happened in Ukraine and not just over the border.
- **Still uncertain:** One UCDP entry holds 121,848 deaths in northern Ethiopia in 2022. If that number is wrong, the shares for 2022 change.
- **Still uncertain:** Free radar passing over does not mean that its pictures showed the harm.

### In 2024, 90% of the war deaths recorded at a known place in Sudan happened where free radar was dark. It was 17% in 2023 and 8% in 2025.

**Holds.** Checked 2026-12-26: Matched every placed Sudan event of 2021 to 2025 to every live radar image with new code, and ran the repository's own command again for Sudan; both gave the saved counts. Then tested with a second event list (gapwatch/scripts/second_list.py).

- **Where we say it:** [conflict-dark](../site/views/conflict-dark.json) page, [README.md](../README.md), [gapwatch/ledger/conflict/README.md](../gapwatch/ledger/conflict/README.md)
- **90%:** [`gapwatch/ledger/conflict/exposure.csv`](../gapwatch/ledger/conflict/exposure.csv), `share_weight_dark` where iso3 SDN, year 2024
- **17%:** [`gapwatch/ledger/conflict/exposure.csv`](../gapwatch/ledger/conflict/exposure.csv), `share_weight_dark` where iso3 SDN, year 2023
- **8%:** [`gapwatch/ledger/conflict/exposure.csv`](../gapwatch/ledger/conflict/exposure.csv), `share_weight_dark` where iso3 SDN, year 2025
- **89% in the new count, by UCDP's own country name:** [`gapwatch/ledger/conflict/recount.csv`](../gapwatch/ledger/conflict/recount.csv), `share_deaths_dark` where scope Sudan, period 2024
- **89% with no pass at all:** [`gapwatch/ledger/conflict/recount.csv`](../gapwatch/ledger/conflict/recount.csv), `share_deaths_no_pass` where scope Sudan, period 2024
- **92% with exact places only:** [`gapwatch/ledger/conflict/recount.csv`](../gapwatch/ledger/conflict/recount.csv), `share_deaths_dark` where scope Sudan, exact place only, period 2024
- **47% over the war's first two years:** [`gapwatch/ledger/conflict/recount.csv`](../gapwatch/ledger/conflict/recount.csv), `share_deaths_dark` where scope Sudan, period 15 April 2023 to 31 March 2025
- **84% in the lowest quarter of 2024:** [`gapwatch/ledger/conflict/sudan_by_quarter.csv`](../gapwatch/ledger/conflict/sudan_by_quarter.csv), `share` where year 2024, group Q4
- **87% of the second list's incidents, 2024:** [`gapwatch/ledger/conflict/second_list/sudan.csv`](../gapwatch/ledger/conflict/second_list/sudan.csv), `middle` where list Insecurity Insight, measure incidents, period 2024
- **71% in 2023:** [`gapwatch/ledger/conflict/second_list/sudan.csv`](../gapwatch/ledger/conflict/second_list/sudan.csv), `middle` where list Insecurity Insight, measure incidents, period 2023
- **36% in 2025:** [`gapwatch/ledger/conflict/second_list/sudan.csv`](../gapwatch/ledger/conflict/second_list/sudan.csv), `middle` where list Insecurity Insight, measure incidents, period 2025
- **42%, the lowest it could be in 2024:** [`gapwatch/ledger/conflict/second_list/sudan.csv`](../gapwatch/ledger/conflict/second_list/sudan.csv), `low` where list Insecurity Insight, measure incidents, period 2024
- **97%, the highest it could be in 2024:** [`gapwatch/ledger/conflict/second_list/sudan.csv`](../gapwatch/ledger/conflict/second_list/sudan.csv), `high` where list Insecurity Insight, measure incidents, period 2024
- **89% of the people the second list names as killed, 2024:** [`gapwatch/ledger/conflict/second_list/sudan.csv`](../gapwatch/ledger/conflict/second_list/sudan.csv), `middle` where list Insecurity Insight, measure named groups killed, period 2024
- **91% of UCDP's events by the same method, 2024:** [`gapwatch/ledger/conflict/second_list/sudan.csv`](../gapwatch/ledger/conflict/second_list/sudan.csv), `middle` where list UCDP, same method, measure events, period 2024
- **File** [`gapwatch/ledger/conflict/by_type.csv`](../gapwatch/ledger/conflict/by_type.csv): made 2026-12-17 with `the same command with --column type_of_violence --labels 1=state-based,2=non-state,3=one-sided, for 21 countries`; rerun 2026-12-26: Sudan's rows the same; the other 20 countries were not run again
- **File** [`gapwatch/ledger/conflict/exposure.csv`](../gapwatch/ledger/conflict/exposure.csv): made 2026-12-17 with `gapwatch exposure --events gapwatch/local/ucdp/ged_2021_2025.csv --from-year 2021 --to-year 2025 --at point --part N/6 (six parts), then gapwatch exposure-merge`; rerun 2026-12-26: Sudan, 2021 to 2025: the same five rows. The other countries were counted with separate code (recount.csv)
- **File** [`gapwatch/ledger/conflict/recount.csv`](../gapwatch/ledger/conflict/recount.csv): made 2026-12-26 with `python tools/recount.py deaths --events GEDEvent_v26_1.csv --cache local/recount`; never rerun since
- **File** [`gapwatch/ledger/conflict/second_list/sudan.csv`](../gapwatch/ledger/conflict/second_list/sudan.csv): made 2026-12-26 with `python gapwatch/scripts/second_list.py count --cache local/second_list --states sdn_admin1.geojson --ucdp GEDEvent_v26_1.csv --out gapwatch/ledger/conflict/second_list (after its fetch, radar and more steps)`; never rerun since
- **File** [`gapwatch/ledger/conflict/sudan_by_quarter.csv`](../gapwatch/ledger/conflict/sudan_by_quarter.csv): made 2026-12-17 with `python gapwatch/scripts/exposure_split.py EVENTS VERDICTS --column quarter --out FILE, on Sudan's verdicts from gapwatch exposure --verdicts`; rerun 2026-12-26: The same file, byte for byte
- **File** [`gapwatch/ledger/conflict/sudan_by_quarter_exact_place.csv`](../gapwatch/ledger/conflict/sudan_by_quarter_exact_place.csv): made 2026-12-17 with `the same command with --max-precision 1`; rerun 2026-12-26: The same file, byte for byte
- **Source:** [UCDP Georeferenced Event Dataset, version 26.1](https://ucdp.uu.se/downloads/ged/ged261-csv.zip), read 2026-12-26 (file GEDEvent_v26_1.csv, downloaded from UCDP on 23 December 2026 and counted again today; SHA-256 61c3bf0a86374778343ba30c28a18b1fe739e2c33a76055504427eded4f8be27)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Insecurity Insight incident data: health care, education, aid workers, camps, explosive weapons](https://data.humdata.org/organization/insecurity-insight), read 2026-12-26 (the five worldwide incident files, downloaded from HDX; licence CC BY-SA; exact places are hidden by the publisher, the state is given)
- **Source:** [Sudan's state outlines, UN OCHA](https://data.humdata.org/dataset/cod-ab-sdn), read 2026-12-26 (file sdn_admin1.geojson, downloaded from HDX; licence CC BY-IGO)
- **Source:** [UN Human Rights Office, Situation of human rights in the Sudan, A/HRC/58/29](https://documents.un.org/doc/undoc/gen/g25/001/95/pdf/g2500195.pdf), read 2026-12-26 (paragraph 7: 3,933 civilians killed from 16 December 2023 to 15 November 2024, and the states most affected)
- **Second, separate check:** yes. A second event list, from another publisher (Insecurity Insight: attacks on hospitals, schools, aid workers and camps). 87% of its 2024 incidents in Sudan were in the dark, against 91% of UCDP's events. It was 71% in 2023 and 36% in 2025, against 63% and 37%. We wrote the pass marks down before counting, and all four for Sudan were met. It tests where the violence was, not the number of deaths: it names only 441 people killed in 2024, 89% of them in the dark. It gives the state, not the exact place, so the true share for 2024 lies between 42% and 97%. The UN's own count of civilian deaths names Gezira, North Darfur and Khartoum as the worst-hit states, and at least 93% of each was dark. The radar side of both counts is Microsoft's copy. NASA's copy agrees that 82% of Sudan's land was dark in every quarter of 2024.
- **What else would give this number?** One long entry, or one list's habits, could make the share. **Ruled out.** A second list from another publisher puts 87% of its 2024 incidents in the dark. The one big entry falls in 2023, not 2024.
- **A share of what?** war deaths in Sudan tied to a known place, in 2024 alone. Left out: 12% of that year's recorded deaths, which have no usable place. Over the war's first two years it was 47%.
- **Still uncertain:** The 90% is one year. Over the war's first two years it was 47%, because radar still covered West Darfur, where the deadliest months of 2023 were recorded. It must not be used for the whole war.
- **Still uncertain:** One UCDP entry of 6,407 deaths in West Darfur makes most of the low 2023 figure. It runs from April to November 2023 and is counted at its start.
- **Still uncertain:** It is 89%, not 90%, if three events near the border are counted as Sudan's, as UCDP does.
- **Still uncertain:** 12% of Sudan's recorded 2024 deaths have no usable place and are left out.
- **Still uncertain:** UCDP lists only what its sources reported, so killings nobody reported are missing.
- **Still uncertain:** No second list of all war deaths has been used. ACLED keeps one, but its user agreement says software may read its data only through its own sign-in service, so we did not count it.
- **Still uncertain:** Both lists read news reports, so some incidents will be on both. They are separate publishers, not separate witnesses.

### Of the war deaths UCDP could tie to a known place, Sudan holds 85% of those from 2022 to 2024 that fell where free radar was dark.

**Corrected.** Checked 2026-12-28: Added up the saved table by hand-written code, then compared with a new count of every placed event in every country. On 28 December 2026 the deaths with no exact place were counted at their lowest and highest. That showed the claim needs the words "known place", which it did not have.

- **Where we say it:** [conflict-dark](../site/views/conflict-dark.json) page, [EDITORIAL.md](../EDITORIAL.md), [gapwatch/ledger/conflict/README.md](../gapwatch/ledger/conflict/README.md)
- **8,294 dark deaths in Sudan:** [`gapwatch/ledger/conflict/exposure.csv`](../gapwatch/ledger/conflict/exposure.csv), sum of `weight_dark` where iso3 SDN
- **9,702 dark deaths in the world:** [`gapwatch/ledger/conflict/exposure.csv`](../gapwatch/ledger/conflict/exposure.csv), sum of `weight_dark`
- **85%:** [`gapwatch/ledger/conflict/exposure.csv`](../gapwatch/ledger/conflict/exposure.csv), sum of `weight_dark` where iso3 SDN
- **the most that any year reaches without Sudan is under 1%:** [`gapwatch/ledger/conflict/recount.csv`](../gapwatch/ledger/conflict/recount.csv), max of `share_deaths_dark` where scope World without Sudan
- **72% of the second list's dark incidents, 2022 to 2024:** [`gapwatch/ledger/conflict/second_list/world.csv`](../gapwatch/ledger/conflict/second_list/world.csv), `dark_incidents` where method as planned, area SDN, period 2022 to 2024
- **8,352 deaths, the fewest of all recorded dark deaths that could be Sudan's:** [`gapwatch/ledger/conflict/unplaced/bounds.csv`](../gapwatch/ledger/conflict/unplaced/bounds.csv), `unplaced_dark_low` where rule wide, area Sudan, period 2022 to 2024. 58 of the unplaced deaths, added to the 8,294 with a known place
- **137,665 deaths, the most that could be everyone else's:** [`gapwatch/ledger/conflict/unplaced/bounds.csv`](../gapwatch/ledger/conflict/unplaced/bounds.csv), `unplaced_dark_high` where rule wide, area World without Sudan, period 2022 to 2024. added to 1,411 with a known place
- **File** [`gapwatch/ledger/conflict/exposure.csv`](../gapwatch/ledger/conflict/exposure.csv): made 2026-12-17 with `gapwatch exposure --events gapwatch/local/ucdp/ged_2021_2025.csv --from-year 2021 --to-year 2025 --at point --part N/6 (six parts), then gapwatch exposure-merge`; rerun 2026-12-26: Sudan, 2021 to 2025: the same five rows. The other countries were counted with separate code (recount.csv)
- **File** [`gapwatch/ledger/conflict/recount.csv`](../gapwatch/ledger/conflict/recount.csv): made 2026-12-26 with `python tools/recount.py deaths --events GEDEvent_v26_1.csv --cache local/recount`; never rerun since
- **File** [`gapwatch/ledger/conflict/second_list/world.csv`](../gapwatch/ledger/conflict/second_list/world.csv): made 2026-12-26 with `written by the same second_list.py count command`; never rerun since
- **File** [`gapwatch/ledger/conflict/unplaced/bounds.csv`](../gapwatch/ledger/conflict/unplaced/bounds.csv): made 2026-12-28 with `python gapwatch/scripts/unplaced_bounds.py gapwatch/local/ucdp/GEDEvent_v26_1.csv --regions gapwatch/local/ne_10m_admin_1_states_provinces.geojson --cache gapwatch/local/recount --out gapwatch/ledger/conflict/unplaced`; rerun 2026-12-28: Run again the same day from the same download: every number the same
- **Source:** [UCDP Georeferenced Event Dataset, version 26.1](https://ucdp.uu.se/downloads/ged/ged261-csv.zip), read 2026-12-26 (file GEDEvent_v26_1.csv, downloaded from UCDP on 23 December 2026 and counted again today; SHA-256 61c3bf0a86374778343ba30c28a18b1fe739e2c33a76055504427eded4f8be27)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Insecurity Insight incident data: health care, education, aid workers, camps, explosive weapons](https://data.humdata.org/organization/insecurity-insight), read 2026-12-26 (the five worldwide incident files, downloaded from HDX; licence CC BY-SA; exact places are hidden by the publisher, the state is given)
- **Source:** [Sudan's state outlines, UN OCHA](https://data.humdata.org/dataset/cod-ab-sdn), read 2026-12-26 (file sdn_admin1.geojson, downloaded from HDX; licence CC BY-IGO)
- **Second, separate check:** none; one method only. The 85% has no separate check. A second list, from another publisher, agrees with the weaker point that it was mostly Sudan: Sudan holds 72% of its dark incidents from 2022 to 2024. We had said at least half would count as agreement. That list counts incidents, not deaths.
- **What else would give this number?** Sudan could lead only because its deaths are easier to place than Ethiopia's or Ukraine's. **Open.** It can't be ruled out. Counting the deaths with no exact place at their worst case, Sudan's share could be as low as 6% or as high as 87%. A second list agrees only that it was mostly Sudan.
- **A share of what?** placed war deaths that fell where radar was dark. Left out: deaths with no known place.
- **Still uncertain:** Sudan is the only large war with a big dark share, but not the only country with one: Argentina 85% (one gang in one city), the Central African Republic 26% and Chad 21% of their own placed deaths.
- **Still uncertain:** Only deaths with a known place are counted. Most of Ethiopia's and more than half of Ukraine's are not placed. Counting every recorded death, Sudan's share of the dark ones could be anywhere from 6% to 87%.

### From 2022 to 2025, 53% of Sudan's 1,411 recorded single-day events had no free radar image of their place within 120 days. In 2024 it was 88%.

**Holds.** Checked 2026-12-26: Picked the events from UCDP's file and measured every wait again with new code against the live archive. The whole command was also run again for all four countries, and gave the same table.

- **Where we say it:** [first-image](../site/views/first-image.json) page, [gapwatch/ledger/latency/README.md](../gapwatch/ledger/latency/README.md)
- **53%:** [`gapwatch/ledger/latency/tests.json`](../gapwatch/ledger/latency/tests.json), `share_censored`
- **1,411:** [`gapwatch/ledger/latency/tests.json`](../gapwatch/ledger/latency/tests.json), `events`
- **120:** not worked out again: this is the waiting limit fixed in the plan before the count, not a result
- **88%:** [`gapwatch/ledger/latency/latency.csv`](../gapwatch/ledger/latency/latency.csv), `share_censored` where iso3 SDN, year 2024, sensor sentinel-1
- **53% in the new count:** [`gapwatch/ledger/latency/recount.csv`](../gapwatch/ledger/latency/recount.csv), `share_none_in_120_days` where country Sudan, sensor radar, period 2022 to 2025
- **88% in the new count:** [`gapwatch/ledger/latency/recount.csv`](../gapwatch/ledger/latency/recount.csv), `share_none_in_120_days` where country Sudan, sensor radar, period 2024
- **File** [`gapwatch/docs/preregistration_latency.md`](../gapwatch/docs/preregistration_latency.md): made 2026-12-19 with `written by hand before any event was matched to an image`; never rerun since
- **File** [`gapwatch/ledger/latency/latency.csv`](../gapwatch/ledger/latency/latency.csv): made 2026-12-19 with `python gapwatch/scripts/latency.py --events local/ucdp/GEDEvent_v26_1.csv --areas SDN,UKR,MMR,PHL --from-year 2019 --to-year 2025 --local gapwatch/local --out gapwatch/local/latency`; rerun 2026-12-26: Run again whole, with the pictures searched fresh. latency.csv came out the same, byte for byte.
- **File** [`gapwatch/ledger/latency/recount.csv`](../gapwatch/ledger/latency/recount.csv): made 2026-12-26 with `python tools/recount.py wait --events GEDEvent_v26_1.csv --cache local/recount`; never rerun since
- **File** [`gapwatch/ledger/latency/tests.json`](../gapwatch/ledger/latency/tests.json): made 2026-12-19 with `written by the same latency.py command`; rerun 2026-12-26: Run again whole, with the pictures searched fresh. Every number came out the same. Only the time of the run differs.
- **Source:** [UCDP Georeferenced Event Dataset, version 26.1](https://ucdp.uu.se/downloads/ged/ged261-csv.zip), read 2026-12-26 (file GEDEvent_v26_1.csv, downloaded from UCDP on 23 December 2026 and counted again today; SHA-256 61c3bf0a86374778343ba30c28a18b1fe739e2c33a76055504427eded4f8be27)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** none; one method only. No separate method. Every Sudan event was matched again to every live radar image with new code. Both counts use Microsoft's copy of the archive and UCDP's list, so a mistake in either would be in both.
- **What else would give this number?** Sudan could have had thin radar even before the gap. **Partly.** It did: the wait was already 6 days against Ukraine's 1. In 2024 most places had no image at all.
- **A share of what?** reported single-day events placed within 25 km. Left out: longer events and events with no known place.
- **Still uncertain:** One of the checks written down before the count failed. Sudan was meant to look like Ukraine before the gap, but it already waited 6 days against Ukraine's 1. So Sudan had thinner radar even with both satellites working.
- **Still uncertain:** Only reported events with a place known to 25 km count. The events sit at 244 places, so busy places count many times. Counting each place once gives 52%.
- **Still uncertain:** An image whose outline holds the place may still not show what happened there.
- **Still uncertain:** NASA's copy could not be searched for these events.

### Among 36 crisis countries there were seven spells when at least 25% of a country's land was dark. Sudan, Chad, Libya and South Sudan each had one from 2022 Q1 to 2025 Q1. Sudan's worst quarter was 91% dark.

**Holds.** Checked 2026-12-26: Worked out the spells again from both saved tables with new code, ran the ledger command again for the seven countries, and counted Sudan separately with tools/recount.py.

- **Where we say it:** [radar-crisis](../site/views/radar-crisis.json) page, [gapwatch/ledger/README.md](../gapwatch/ledger/README.md)
- **91%:** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv), max of `share_below_minimum` where iso3 SDN
- **seven:** [`gapwatch/ledger/spells.csv`](../gapwatch/ledger/spells.csv), number of rows with `quarters`
- **36:** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv), count_distinct of `iso3`
- **25%:** not worked out again: this is the line we chose for calling a country dark, not a result
- **four spells of 13 quarters:** [`gapwatch/ledger/spells.csv`](../gapwatch/ledger/spells.csv), number of rows with `name` where quarters 13, to 2025 Q1
- **90% in NASA's copy:** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv), max of `share_below_minimum` where iso3 SDN
- **1 of 1,116 country-quarters differs by over 10 points:** [`gapwatch/ledger/second_archive/compare.csv`](../gapwatch/ledger/second_archive/compare.csv), `differ_by_over_10_points` where ledger crisis, share share_below_minimum
- **File** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv): made 2026-12-19 with `gapwatch ledger --watchlist gapwatch/data/watchlist.csv --from-year 2019 --local gapwatch/local --out gapwatch/ledger`; rerun 2026-12-26: Seven countries with a dark spell (Sudan, Chad, Libya, South Sudan, Colombia, Central African Republic, Eritrea), 2019 to 2025, 196 country-quarters: every share, median and square count the same. The other 29 countries were not run again
- **File** [`gapwatch/ledger/provenance.json`](../gapwatch/ledger/provenance.json): made 2026-12-16 with `written by the same gapwatch ledger command`; never rerun since
- **File** [`gapwatch/ledger/second_archive/compare.csv`](../gapwatch/ledger/second_archive/compare.csv): made 2026-12-26 with `python gapwatch/scripts/second_archive.py compare`; never rerun since
- **File** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job ledger (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437463372/gapwatch-ledger-50437463372 --out gapwatch/ledger/second_archive/crisis.csv`; never rerun since
- **File** [`gapwatch/ledger/spells.csv`](../gapwatch/ledger/spells.csv): made 2026-12-16 with `written by the same gapwatch ledger command`; rerun 2026-12-26: Same seven countries: the same seven spells
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [INFORM Severity Index, June 2026](https://drmkc.jrc.ec.europa.eu/inform-index/InDepth/Severity), read 2026-12-16 (the list of countries rated High or Very High was taken from it; not opened again)
- **Source:** [ESA, Mission ends for Copernicus Sentinel-1B satellite, 3 August 2022](https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Mission_ends_for_Copernicus_Sentinel-1B_satellite), read 2026-12-26 (web page opened through a page reader (a copy stored the day before))
- **Source:** [Copernicus, Sentinel-1C user data opening](https://sentinels.copernicus.eu/-/sentinel-1c-user-data-opening), read 2026-12-26 (web page opened; it says data opens from 26 March)
- **Second, separate check:** yes. NASA keeps its own copy of the archive. Counted there, the seven spells are the same, quarter for quarter. The same program did both counts, so a mistake in the program would be in both. A separate count of Sudan alone, with new code, agrees within 2 points.
- **What else would give this number?** Images could be missing from the copy we counted. **Ruled out.** NASA's copy gives the same seven spells, quarter for quarter.
- **A share of what?** each country's land. Left out: countries whose crisis ended before June 2026.
- **Still uncertain:** Went dark is too strong for whole countries. About 30% of South Sudan and 46% of Chad was dark; the rest was still covered.
- **Still uncertain:** The share with no pass at all is less sure than the share with fewer than three. In 2025 Q1 the two copies disagree: Libya 36% and 70%, Sudan 67% and 82%. The site's finding does not use that figure.
- **Still uncertain:** The list of countries is from June 2026, so a country whose crisis ended earlier is missing.
- **Still uncertain:** Eritrea's spell in 2019 Q1 came before the satellite failed. Its cause was not checked.

### In 2023 and 2024 free radar took 0 images of Khartoum. The same archive holds 222 images of Kyiv from those two years.

**Corrected.** Checked 2026-12-26: Searched the live archive at each city's listed centre with new code, and counted squares with no image inside Sudan's and Darfur's outlines. The old shares were for 2023 only and used a box; they are corrected.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md), [sudan_radar/docs/radar_blind_spot.md](../sudan_radar/docs/radar_blind_spot.md)
- **0:** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv), sum of `images` where city Khartoum, year 2023 or 2024
- **222:** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv), sum of `images` where city Kyiv, year 2023 or 2024
- **0 for Wad Madani, El Obeid and El Fasher too:** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv), sum of `images` where city Wad Madani or El Obeid or El Fasher, year 2023 or 2024
- **77% of Sudan had no image in either year:** [`sudan_radar/results/recount/land_without_image.csv`](../sudan_radar/results/recount/land_without_image.csv), `share_with_no_image` where area Sudan, period 2023 and 2024
- **66% of Darfur had no image in either year:** [`sudan_radar/results/recount/land_without_image.csv`](../sudan_radar/results/recount/land_without_image.csv), `share_with_no_image` where area Darfur, period 2023 and 2024
- **82% of Sudan had no pass, in a quarter of 2023 in NASA's copy:** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv), `share_with_none` where iso3 SDN, year 2023, quarter 3
- **9,788,663 of Sudan's city-dwellers in the dark in NASA's copy, average quarter of 2023:** [`gapwatch/ledger/people/second_archive.csv`](../gapwatch/ledger/people/second_archive.csv), sum of `asf_dark` where iso3 SDN, year 2023
- **File** [`gapwatch/ledger/people/second_archive.csv`](../gapwatch/ledger/people/second_archive.csv): made 2026-12-16 with `GitHub workflow gapwatch.yml, job people (gapwatch exposure --archive asf over Natural Earth's towns), joined with gapwatch/ledger/people/countries.csv (no script was kept for the join)`; rerun 2026-12-26: Only Sudan's rows were checked. The logs of runs 49869443987 and 49919878997 on GitHub still show them for 2021 to 2023: 39,154,652 of 44,904,116 city-dweller-quarters dark in 2023, which is the 9,788,663 a quarter saved here.
- **File** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job ledger (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437463372/gapwatch-ledger-50437463372 --out gapwatch/ledger/second_archive/crisis.csv`; never rerun since
- **File** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv): made 2026-12-26 with `python tools/recount.py cities --places ne_10m_populated_places.geojson`; never rerun since
- **File** [`sudan_radar/results/recount/land_without_image.csv`](../sudan_radar/results/recount/land_without_image.csv): made 2026-12-26 with `python tools/recount.py land --countries ne_110m_admin_0_countries.geojson --states ne_10m_admin_1_states_provinces.geojson`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [NASA's Alaska Satellite Facility search, single cities](https://api.daac.asf.alaska.edu/services/search/param), read 2026-12-16 (single-city searches read by hand; the answers were not saved, and the site can't be reached from this machine to repeat them)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** yes. NASA keeps its own copy, and two saved tables from it fit. 82% of Sudan's land had no image in every quarter of 2023. And 9,788,663 of the 11,226,029 people in Sudan's listed cities were in the dark in an average quarter of 2023. Khartoum has 4,754,000 of them, so it must have been dark in at least three of the four quarters. That shows fewer than three passes, not zero. The zero in NASA's copy was read by hand on 16 December 2026 and not saved. We looked for it in the run logs and the file history and it is not there.
- **Still uncertain:** Images are counted, not passes. The 222 for Kyiv is one image a pass in those years.
- **Still uncertain:** Khartoum was not unseen: free photos and paid satellites covered it.
- **Still uncertain:** West Darfur and the Red Sea coast kept their radar, so the whole war was not in the dark.
- **Still uncertain:** NASA's count for Khartoum alone has no saved file, and its archive can't be reached from here to repeat it. The saved tables cover 2023 by city-dwellers and 2024 by land only.

### In 2024, while El Fasher was under siege, Microsoft's copy of the archive got no free radar image of the city.

**Corrected.** Checked 2026-12-26: Searched the live archive over El Fasher: nothing in 2024, then seven days with images from 2 July to 18 October 2025. NASA's archive refused the connection.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md)
- **0 images in Microsoft's copy in 2024:** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv), `images` where city El Fasher, year 2024
- **the siege was still going on in August 2025:** from [Al Jazeera with UNICEF, El Fasher after 500 days of siege, 27 August 2025](https://www.aljazeera.com/news/2025/8/27/children-in-sudans-el-fasher-starving-after-500-days-of-siege-unicef)
- **82% of Sudan with no image in 2024 Q4 in Microsoft's copy:** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv), `share_with_none` where iso3 SDN, year 2024, quarter 4
- **78% in NASA's copy:** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv), `share_with_none` where iso3 SDN, year 2024, quarter 4
- **File** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv): made 2026-12-19 with `gapwatch ledger --watchlist gapwatch/data/watchlist.csv --from-year 2019 --local gapwatch/local --out gapwatch/ledger`; rerun 2026-12-26: Seven countries with a dark spell (Sudan, Chad, Libya, South Sudan, Colombia, Central African Republic, Eritrea), 2019 to 2025, 196 country-quarters: every share, median and square count the same. The other 29 countries were not run again
- **File** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job ledger (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437463372/gapwatch-ledger-50437463372 --out gapwatch/ledger/second_archive/crisis.csv`; never rerun since
- **File** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv): made 2026-12-26 with `python tools/recount.py cities --places ne_10m_populated_places.geojson`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Al Jazeera with UNICEF, El Fasher after 500 days of siege, 27 August 2025](https://www.aljazeera.com/news/2025/8/27/children-in-sudans-el-fasher-starving-after-500-days-of-siege-unicef), read 2026-12-26 (web page opened; it dates the start to April 2024 (others say May))
- **Second, separate check:** none; one method only. The date has no saved record. It was read by hand from NASA's copy on 16 December 2026. We looked in every run log, committed file and earlier version, and nothing holds it. One saved table fits it: from October to December 2024, 78% of Sudan had no image in NASA's copy against 82% in Microsoft's. So NASA held at least one pass over part of Sudan that Microsoft lacks. The table does not say where or on which day.
- **Still uncertain:** We used to say radar imaged the city once, on 5 October 2024, from a search of NASA's copy. That search was read by hand and never saved, so the claim was withdrawn. NASA's copy may hold an image that Microsoft's lacks.

### Withdrawn: one row of the access ledger, because it rested on a leaked document.

**Withdrawn.** Checked 2026-12-26: The rule here is public data only, nothing leaked, even when a news outlet has reported it. A test stops the row from coming back.

- **the reason:** from [This project's access ledger, on the rows it withdrew](https://github.com/VaishGajaraj/nightjar/blob/main/access_ledger/README.md)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [This project's access ledger, on the rows it withdrew](https://github.com/VaishGajaraj/nightjar/blob/main/access_ledger/README.md), read 2026-12-26 (written here)
- **Second, separate check:** none; one method only. None needed. The row is gone.
- **Still uncertain:** Nothing replaces it: no public official statement was found that says the same.

### Withdrawn: a row repeating a claim that the 2026 hold was enforced through shutter control.

**Withdrawn.** Checked 2026-12-26: Opened the copy again. It gives no document for the claim, and CJR (11 May 2026) says the power was never formally used. The row was removed and the reason written in the README. A test stops it from coming back.

- **Where we said it:** [access_ledger/README.md](../access_ledger/README.md), [access_ledger/data/entries.csv](../access_ledger/data/entries.csv)
- **never formally invoked:** from [Columbia Journalism Review, "Blind Spots", 11 May 2026](https://cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php)
- **File** [`access_ledger/data/entries.csv`](../access_ledger/data/entries.csv): made 2026-12-26 with `written by hand from the sources in each row; then python access_ledger/scripts/ledger_tool.py check and render`; rerun 2026-12-26: check and render --check pass on 39 rows, after second sources were added
- **Source:** [Columbia Journalism Review, "Blind Spots", 11 May 2026](https://cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** none; one method only. A longer, signed report from the same month says the opposite.
- **Still uncertain:** The original article could not be opened, only another site's copy of its summary.


## The rest

### New US aid promises to 26 Asia-Pacific countries fell 39% in the 2025 budget year, to $2,011M from an average of $3,299M in the two years before.

**Holds.** Checked 2026-12-26: Downloaded both ForeignAssistance.gov files again (same fingerprint as recorded), added up the raw rows with separate code, and got the same totals. Rebuilt every table with the committed scripts: identical. Read USAspending.gov and CGD for a separate view.

- **Where we say it:** [aid-asia-pacific](../site/views/aid-asia-pacific.json) page, [README.md](../README.md), [aid_rebuild/README.md](../aid_rebuild/README.md)
- **39%:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), `change`
- **two fifths:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), `change`
- **$2,011M:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), sum of `obl_2025`
- **$3,299M:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), sum of `obl_base`
- **26 countries:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), count_distinct of `country_code`
- **File** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv): made 2026-12-23 with `python aid_rebuild/fa_ledger/measure.py`; rerun 2026-12-26: identical to the saved file
- **File** [`aid_rebuild/fa_ledger/partners.csv`](../aid_rebuild/fa_ledger/partners.csv): made 2026-12-19 with `curl -s https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv | python aid_rebuild/fa_ledger/extract_complete.py -`; rerun 2026-12-26: downloaded the 3.7 GB file again and ran the script: identical to the saved file
- **Source:** [ForeignAssistance.gov, complete activity file (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv), read 2026-12-26 (downloaded in full; SHA-256 db909dd0..., the same as on 19 December. The website itself could not be reached; this is the server behind its download page)
- **Source:** [ForeignAssistance.gov, summary by country and kind of aid (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_usg_sector.csv), read 2026-12-26 (downloaded in full; SHA-256 462c27b5..., the same as on 19 December. It agrees with the complete file to the dollar)
- **Source:** [USAspending.gov, USAID's budget by year](https://api.usaspending.gov/api/v2/agency/072/budgetary_resources/), read 2026-12-26 (read through a page-reading tool)
- **Source:** [Center for Global Development, using the budget office's SF-133 reports (31 October 2025)](https://www.cgdev.org/blog/reports-us-aids-death-have-been-somewhat-exaggerated), read 2026-12-26 (read through a page-reading tool)
- **Second, separate check:** none; one method only. None for this region. The size is roughly backed up worldwide: USAspending.gov is filled in by agencies from their own budget accounts, not from ForeignAssistance.gov. For USAID alone, worldwide, it shows new promises falling 50% (from $31.8B a year to $15.8B); ForeignAssistance.gov shows 56% for the same agency's money. CGD, using the budget office's own reports, also finds health fell least of the accounts it lists. Neither source could be read for the Asia-Pacific alone, so the exact 39% rests on ForeignAssistance.gov.
- **What else would give this number?** The two years before could have been unusually high, or 2025 could still be missing late reports. **Partly.** Counted from 2023 alone the fall is 26%, from 2024 alone 48%. If this file missed as much here as it does for USAID worldwide, the fall would be about 37%.
- **A share of what?** all new promises to 26 Asia-Pacific countries, in 2025 dollars. Left out: the Millennium Challenge Corporation; with it the fall would be 48%.
- **Still uncertain:** The size depends on the starting year: 26% from FY2023, 48% from FY2024.
- **Still uncertain:** ForeignAssistance.gov may still be missing some of FY2025. For USAID worldwide it shows $13.7B, against $15.8B on USAspending.gov. If the same share were missing in this region, the fall would be about 37%. The FY2025 world total for money paid out also grew 0.9% between the July and September 2026 versions of the file.
- **Still uncertain:** It counts promises (obligations), minus old promises taken back, not money paid out. Money paid out fell about 25% by the same measure, and lags behind.
- **Still uncertain:** It leaves out the Millennium Challenge Corporation, which promises five years of money on one day. With it the fall would be 48%.
- **Still uncertain:** Another estimate for Southeast Asia is deeper than our 52%. It is not quoted here, because it was built from a list of ended awards that reached the public only through news reports.
- **Still uncertain:** Amounts are in 2025 dollars. In plain dollars the fall is 37%.

### Without the three Compact states (Micronesia, the Marshall Islands and Palau), new US aid promises to the region fell 54%.

**Holds.** Checked 2026-12-26: Added up the raw rows again without the three states, with separate code: $2,644M to $1,226M.

- **Where we say it:** [aid-asia-pacific](../site/views/aid-asia-pacific.json) page, [aid_rebuild/README.md](../aid_rebuild/README.md)
- **54%:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), `change`
- **File** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv): made 2026-12-23 with `python aid_rebuild/fa_ledger/measure.py`; rerun 2026-12-26: identical to the saved file
- **File** [`aid_rebuild/fa_ledger/partners.csv`](../aid_rebuild/fa_ledger/partners.csv): made 2026-12-19 with `curl -s https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv | python aid_rebuild/fa_ledger/extract_complete.py -`; rerun 2026-12-26: downloaded the 3.7 GB file again and ran the script: identical to the saved file
- **Source:** [ForeignAssistance.gov, complete activity file (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv), read 2026-12-26 (downloaded in full; SHA-256 db909dd0..., the same as on 19 December. The website itself could not be reached; this is the server behind its download page)
- **Source:** [ForeignAssistance.gov, summary by country and kind of aid (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_usg_sector.csv), read 2026-12-26 (downloaded in full; SHA-256 462c27b5..., the same as on 19 December. It agrees with the complete file to the dollar)
- **Second, separate check:** none; one method only. No separate source gives the region without these states. Both files come from the same system.
- **What else would give this number?** The same two: high years before, or late reports for 2025. **Partly.** Nobody else publishes the region without these states, so it leans on the check made for the whole region.
- **A share of what?** new promises to the same countries without those three. Left out: the Millennium Challenge Corporation and the three Compact states.
- **Still uncertain:** The exact figure is 53.6%.
- **Still uncertain:** ForeignAssistance.gov may still be missing some of FY2025. For USAID worldwide it shows $13.7B, against $15.8B on USAspending.gov. If the same share were missing in this region, the fall would be about 37%. The FY2025 world total for money paid out also grew 0.9% between the July and September 2026 versions of the file.

### Among the named kinds of aid to the region, health fell least (13%), while environment (88%), democracy and governance (81%) and education (77%) fell most.

**Holds.** Checked 2026-12-26: Added up the raw rows by kind with separate code. All four match.

- **Where we say it:** [aid-asia-pacific](../site/views/aid-asia-pacific.json) page, [aid_rebuild/README.md](../aid_rebuild/README.md)
- **13%:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), `change` where us_category health
- **88%:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), `change` where us_category environment
- **81%:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), `change` where us_category democracy_governance
- **77%:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), `change` where us_category education_social
- **File** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv): made 2026-12-23 with `python aid_rebuild/fa_ledger/measure.py`; rerun 2026-12-26: identical to the saved file
- **File** [`aid_rebuild/fa_ledger/partners.csv`](../aid_rebuild/fa_ledger/partners.csv): made 2026-12-19 with `curl -s https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv | python aid_rebuild/fa_ledger/extract_complete.py -`; rerun 2026-12-26: downloaded the 3.7 GB file again and ran the script: identical to the saved file
- **Source:** [ForeignAssistance.gov, complete activity file (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv), read 2026-12-26 (downloaded in full; SHA-256 db909dd0..., the same as on 19 December. The website itself could not be reached; this is the server behind its download page)
- **Source:** [ForeignAssistance.gov, summary by country and kind of aid (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_usg_sector.csv), read 2026-12-26 (downloaded in full; SHA-256 462c27b5..., the same as on 19 December. It agrees with the complete file to the dollar)
- **Source:** [Center for Global Development, using the budget office's SF-133 reports (31 October 2025)](https://www.cgdev.org/blog/reports-us-aids-death-have-been-somewhat-exaggerated), read 2026-12-26 (read through a page-reading tool)
- **Second, separate check:** none; one method only. None for this region. Worldwide the order is backed up: CGD, using the budget office's reports, finds FY2025 promises down 34% for global health, 49% for refugees, 67.5% for disaster relief and 82% for development. That also puts health least.
- **What else would give this number?** The order could come from how the government sorts programs into kinds. **Partly.** Worldwide, a separate count from the budget office's reports also puts health least. The order inside this region has no separate check.
- **A share of what?** new promises of each kind, against its own average in 2023 and 2024. Left out: "multi-sector", which rose 23% and is almost all payments to the Compact states.
- **Still uncertain:** "Multi-sector" rose 23%. It is almost all payments to the Compact states, so it is not counted as a named kind.
- **Still uncertain:** The environment budget was only $14M a year before.
- **Still uncertain:** The government sorts programs into kinds itself. One program can carry several kinds, split by its own rules.

### For the 2026 budget year, agencies had reported $71M of new promises to these countries, in entries that run to June 2026 at the latest.

**Corrected.** Checked 2026-12-26: Added up the raw rows again ($70.8M) and looked at the date on every FY2026 row in the full file.

- **Where we say it:** [aid-asia-pacific](../site/views/aid-asia-pacific.json) page, [aid_rebuild/README.md](../aid_rebuild/README.md)
- **$71M:** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv), sum of `obl_2026_to_date`
- **File** [`aid_rebuild/fa_ledger/obligations.csv`](../aid_rebuild/fa_ledger/obligations.csv): made 2026-12-23 with `python aid_rebuild/fa_ledger/measure.py`; rerun 2026-12-26: identical to the saved file
- **File** [`aid_rebuild/fa_ledger/partners.csv`](../aid_rebuild/fa_ledger/partners.csv): made 2026-12-19 with `curl -s https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv | python aid_rebuild/fa_ledger/extract_complete.py -`; rerun 2026-12-26: downloaded the 3.7 GB file again and ran the script: identical to the saved file
- **Source:** [ForeignAssistance.gov, complete activity file (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv), read 2026-12-26 (downloaded in full; SHA-256 db909dd0..., the same as on 19 December. The website itself could not be reached; this is the server behind its download page)
- **Source:** [ForeignAssistance.gov, summary by country and kind of aid (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_usg_sector.csv), read 2026-12-26 (downloaded in full; SHA-256 462c27b5..., the same as on 19 December. It agrees with the complete file to the dollar)
- **Source:** [USAspending.gov, USAID's budget by year](https://api.usaspending.gov/api/v2/agency/072/budgetary_resources/), read 2026-12-26 (read through a page-reading tool)
- **Second, separate check:** none; one method only. None for the region. Worldwide, USAspending.gov shows USAID alone promising $10.8B in FY2026; ForeignAssistance.gov shows $4.6B for the same agency's money. So the $71M is far from complete.
- **What else would give this number?** The amount could be small because reports are late, not because little was promised. **Open.** Worldwide the same file shows $4.6B for USAID where another government site shows $10.8B, so reports are clearly late.
- **Still uncertain:** We used to say "to about August". That was a guess from the day the file was changed. The newest dated entry for any country is June 2026 (USAID and State); the Peace Corps and Interior Department stop in December 2025 and MCC in January 2026.
- **Still uncertain:** Late reports will raise it. It can't be compared with a full year.

### In ForeignAssistance.gov's own data, USAID's new obligations in the 2025 budget year, against the average of the two years before, fell 98% in Nepal, 92% in Burma, 88% in the Philippines, 81% in Laos and Papua New Guinea, 77% in Sri Lanka, 66% in Cambodia, 64% in Indonesia, 54% in Bangladesh and 25% in Vietnam.

**Corrected.** Checked 2026-12-27: Rebuilt the falls from ForeignAssistance.gov's complete activity file (rows with USAID as managing agency) with aid_rebuild/fa_ledger/usaid_country.py.

- **Where we say it:** [aid_rebuild/README.md](../aid_rebuild/README.md)
- **98%:** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv), sum of `change` where country_code NPL
- **92%:** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv), sum of `change` where country_code MMR
- **88%:** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv), sum of `change` where country_code PHL
- **81%:** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv), sum of `change` where country_code LAO
- **81%:** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv), sum of `change` where country_code PNG
- **77%:** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv), sum of `change` where country_code LKA
- **66%:** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv), sum of `change` where country_code KHM
- **64%:** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv), sum of `change` where country_code IDN
- **54%:** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv), sum of `change` where country_code BGD
- **25%:** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv), sum of `change` where country_code VNM
- **File** [`aid_rebuild/fa_ledger/usaid_country.csv`](../aid_rebuild/fa_ledger/usaid_country.csv): made 2026-12-27 with `python aid_rebuild/fa_ledger/usaid_country.py`; never rerun since
- **Source:** [ForeignAssistance.gov, complete activity file (US Department of State), changed 2 September 2026](https://s3.amazonaws.com/files.explorer.devtechlab.com/us_foreign_aid_complete.csv), read 2026-12-26 (downloaded in full; SHA-256 db909dd0..., the same as on 19 December. The website itself could not be reached; this is the server behind its download page)
- **Second, separate check:** none; one method only. Summed again from partners.csv with separate code on 27 December 2026; the same falls. Estimates of ended awards by CGD and Lowy were not used, because they rest on a list that reached the public only through news reports.
- **Still uncertain:** This counts new promises of money, not ended awards; a program can lose most new money while old awards keep running.
- **Still uncertain:** FY2025 may still be incomplete in ForeignAssistance.gov. Worldwide, USAspending.gov shows more USAID money promised in FY2025 than this file does.
- **Still uncertain:** Until 27 December this record rested on CGD's estimates of cancelled awards, built from a list described as shared with Congress after earlier leaked copies. Those claims were withdrawn.

### GAO counted about 13,600 USAID staff in January 2025 and 241 in April 2026, and about 6,780 of 7,510 awards ended, while Congress kept foreign aid money for 2026 near the old level ($35.0B, down 3.6%).

**Holds.** Checked 2026-12-26: Read the GAO product page and the table in the CRS report.

- **Where we say it:** [aid_rebuild/README.md](../aid_rebuild/README.md)
- **13,600; 241; 6,780 of 7,510:** from [US Government Accountability Office, GAO-26-108607 (30 September 2026)](https://www.gao.gov/products/gao-26-108607)
- **$35.0B, down 3.6%:** from [Congressional Research Service, R48624 (15 July 2026 version)](https://www.everycrsreport.com/files/2026-07-15_R48624_48cf729af75f7e8e8c710d63e39078520bd54f59.html)
- **File** [`aid_rebuild/data/claims.jsonl`](../aid_rebuild/data/claims.jsonl): made 2026-12-26 with `written by hand: one line per claim, with its web address and the words it rests on`; rerun 2026-12-26: opened the pages behind all 298 claims; 242 matched, 61 were rewritten (5 opened twice)
- **Source:** [US Government Accountability Office, GAO-26-108607 (30 September 2026)](https://www.gao.gov/products/gao-26-108607), read 2026-12-26 (read through a page-reading tool)
- **Source:** [Congressional Research Service, R48624 (15 July 2026 version)](https://www.everycrsreport.com/files/2026-07-15_R48624_48cf729af75f7e8e8c710d63e39078520bd54f59.html), read 2026-12-26 (read through a page-reading tool)
- **Second, separate check:** none; one method only. One official source for each number. Other counts of ended awards differ by date and by what is counted (from 5,200 to 6,780).
- **Still uncertain:** $35.0B is the foreign operations line in a table. The whole act is $50.07B, down 3.5%.

### After the coups in Thailand (2006 and 2014) and Fiji (2006), US military aid came back once the State Department certified an elected government.

**Corrected.** Checked 2026-12-26: Read the Fiji notice and the CRS pages again, and compared each of the seven cases in our file with the old sentence.

- **Where we say it:** [aid_rebuild/README.md](../aid_rebuild/README.md)
- **certified:** from [Federal Register notice on Fiji (25 November 2014)](https://regulations.justia.com/regulations/fedreg/2014/11/25/2014-27933.html)
- **File** [`aid_rebuild/data/cases.json`](../aid_rebuild/data/cases.json): made 2026-12-26 with `written by hand from the claims it names`; never rerun since
- **File** [`aid_rebuild/data/claims.jsonl`](../aid_rebuild/data/claims.jsonl): made 2026-12-26 with `written by hand: one line per claim, with its web address and the words it rests on`; rerun 2026-12-26: opened the pages behind all 298 claims; 242 matched, 61 were rewritten (5 opened twice)
- **Source:** [Federal Register notice on Fiji (25 November 2014)](https://regulations.justia.com/regulations/fedreg/2014/11/25/2014-27933.html), read 2026-12-26 (read through a page-reading tool)
- **Source:** [Congressional Research Service, Thailand report RL32593 (24 July 2008 version)](https://www.everycrsreport.com/files/20080724_RL32593_5812770810e02c68935acb1c6f4dae07ccb431a5.html), read 2026-12-26 (read through a page-reading tool)
- **Source:** [Congressional Research Service, Thailand brief IF10253 (11 September 2019 version)](https://www.everycrsreport.com/files/2019-09-11_IF10253_fc07f94fe192a5a384de8bb24d50916aab041821.html), read 2026-12-26 (read through a page-reading tool)
- **Second, separate check:** none; one method only. One official record for each case. Nobody has checked whether other cases fit the pattern.
- **Still uncertain:** Three cases can't show a rule. We used to say all restarts after coups came this way; Cambodia, Indonesia and Pakistan did not, and aid to Myanmar's government has not come back.
- **Still uncertain:** We picked the cases ourselves.

### From 2022 to early 2025, 21% to 25% of the world's land outside Antarctica got fewer than three free radar passes a quarter, against 0.7% to 2.9% in 2019 to 2021.

**Corrected.** Checked 2026-12-26: Worked out the share again from the country rows, by square and by land, with my own code. Did the same from NASA's rows. Counted every scene of 31 quarters again from the live archive. The land-mode words were corrected: "28 to 29% in both archives" is the average, and by quarter it runs from 26% to 30%.

- **Where we say it:** [radar-world](../site/views/radar-world.json) page, [EDITORIAL.md](../EDITORIAL.md), [README.md](../README.md), [gapwatch/ledger/world/README.md](../gapwatch/ledger/world/README.md)
- **21%:** [`gapwatch/ledger/world/global.csv`](../gapwatch/ledger/world/global.csv), min of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **25%:** [`gapwatch/ledger/world/global.csv`](../gapwatch/ledger/world/global.csv), max of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **0.7%:** [`gapwatch/ledger/world/global.csv`](../gapwatch/ledger/world/global.csv), min of `share_dark` where period 2019 Q1 to 2021 Q4 (12 in all)
- **2.9%:** [`gapwatch/ledger/world/global.csv`](../gapwatch/ledger/world/global.csv), max of `share_dark` where period 2019 Q1 to 2021 Q4 (12 in all)
- **3% or less before:** [`gapwatch/ledger/world/global.csv`](../gapwatch/ledger/world/global.csv), max of `share_dark` where period 2019 Q1 to 2021 Q4 (12 in all)
- **22%, weighing by land:** [`gapwatch/ledger/world/global_by_area.csv`](../gapwatch/ledger/world/global_by_area.csv), min of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **27%, weighing by land:** [`gapwatch/ledger/world/global_by_area.csv`](../gapwatch/ledger/world/global_by_area.csv), max of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **nearly a quarter, the average quarter:** [`gapwatch/ledger/world/global.csv`](../gapwatch/ledger/world/global.csv), mean of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **25%, lowest quarter in NASA's copy:** [`gapwatch/ledger/second_archive/global.csv`](../gapwatch/ledger/second_archive/global.csv), min of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **28%, highest quarter in NASA's copy:** [`gapwatch/ledger/second_archive/global.csv`](../gapwatch/ledger/second_archive/global.csv), max of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **0.8%, lowest quarter before 2022 in NASA's copy:** [`gapwatch/ledger/second_archive/global.csv`](../gapwatch/ledger/second_archive/global.csv), min of `share_dark` where period 2019 Q1 to 2021 Q4 (12 in all)
- **3.9%, highest quarter before 2022 in NASA's copy:** [`gapwatch/ledger/second_archive/global.csv`](../gapwatch/ledger/second_archive/global.csv), max of `share_dark` where period 2019 Q1 to 2021 Q4 (12 in all)
- **28% on average in the land mode, NASA's copy:** [`gapwatch/ledger/world/land_mode_global.csv`](../gapwatch/ledger/world/land_mode_global.csv), mean of `asf_land_mode` where period 2022 Q1 to 2025 Q1 (13 in all)
- **29% on average in the land mode, Microsoft's copy:** [`gapwatch/ledger/world/land_mode_global.csv`](../gapwatch/ledger/world/land_mode_global.csv), mean of `planetary_land_mode` where period 2022 Q1 to 2025 Q1 (13 in all)
- **26%, lowest quarter in the land mode:** [`gapwatch/ledger/world/land_mode_global.csv`](../gapwatch/ledger/world/land_mode_global.csv), min of `planetary_land_mode` where period 2022 Q1 to 2025 Q1 (13 in all)
- **30%, highest quarter in the land mode:** [`gapwatch/ledger/world/land_mode_global.csv`](../gapwatch/ledger/world/land_mode_global.csv), max of `planetary_land_mode` where period 2022 Q1 to 2025 Q1 (13 in all)
- **22% by a separate count, lowest quarter:** [`gapwatch/ledger/world/recount.csv`](../gapwatch/ledger/world/recount.csv), min of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **27% by a separate count, highest quarter:** [`gapwatch/ledger/world/recount.csv`](../gapwatch/ledger/world/recount.csv), max of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **25%, in NASA's copy:** [`gapwatch/ledger/second_archive/global.csv`](../gapwatch/ledger/second_archive/global.csv), min of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **28%, in NASA's copy:** [`gapwatch/ledger/second_archive/global.csv`](../gapwatch/ledger/second_archive/global.csv), max of `share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **24% of land left out of ESA's plan, 28 January to 15 February 2023:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place WORLD, from 2023-01-28
- **24% of land with no picture in the same days:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture` where place WORLD, from 2023-01-28
- **97% of the land with no picture had no pass planned:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture_and_not_planned` where place WORLD, from 2023-01-28
- **File** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv): made 2026-12-26 with `python gapwatch/scripts/plan_check.py --cache gapwatch/local/plan_check --outlines gapwatch/local/ne_10m_admin_0_countries.geojson --zones gapwatch/data/sea_zones.csv --out gapwatch/ledger/plans/past_plans.csv --lost 1B.kml --window 2022-01-15:2022-02-02:A:1B.kml --window 2023-01-28:2023-02-15:A:1A_2023.kml --window 2026-02-11:2026-03-01:A:1A_2026.kml (full file names at the top of the script)`; rerun 2026-12-26: Run again the same day, plan files and live archive both read again: the file came out identical, byte for byte.
- **File** [`gapwatch/ledger/second_archive/compare.csv`](../gapwatch/ledger/second_archive/compare.csv): made 2026-12-26 with `python gapwatch/scripts/second_archive.py compare`; never rerun since
- **File** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job ledger (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437463372/gapwatch-ledger-50437463372 --out gapwatch/ledger/second_archive/crisis.csv`; never rerun since
- **File** [`gapwatch/ledger/second_archive/global.csv`](../gapwatch/ledger/second_archive/global.csv): made 2026-12-26 with `python gapwatch/scripts/global_share.py local/ne_110m_admin_0_countries.geojson gapwatch/ledger/second_archive/global.csv gapwatch/ledger/second_archive/crisis.csv gapwatch/ledger/second_archive/world.csv`; never rerun since
- **File** [`gapwatch/ledger/second_archive/world.csv`](../gapwatch/ledger/second_archive/world.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job world (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437461357/gapwatch-world-joined-50437461357 --out gapwatch/ledger/second_archive/world.csv`; never rerun since
- **File** [`gapwatch/ledger/world/global.csv`](../gapwatch/ledger/world/global.csv): made 2026-12-16 with `python gapwatch/scripts/global_share.py local/ne_110m_admin_0_countries.geojson gapwatch/ledger/world/global.csv gapwatch/ledger/ledger.csv gapwatch/ledger/world/ledger.csv`; rerun 2026-12-26: Same command: the file came out identical, byte for byte.
- **File** [`gapwatch/ledger/world/global_by_area.csv`](../gapwatch/ledger/world/global_by_area.csv): made 2026-12-19 with `python gapwatch/scripts/global_share.py local/ne_110m_admin_0_countries.geojson gapwatch/ledger/world/global_by_area.csv gapwatch/ledger/ledger.csv gapwatch/ledger/world/ledger.csv --column area_share_below_minimum`; rerun 2026-12-26: Same command: the file came out identical, byte for byte.
- **File** [`gapwatch/ledger/world/land_mode_global.csv`](../gapwatch/ledger/world/land_mode_global.csv): made 2026-12-16 with `gapwatch ledger --source sentinel-1-iw (Planetary Computer) and --archive asf (NASA), then both weighed by country area with gapwatch/src/gapwatch/weigh.py`; never rerun since
- **File** [`gapwatch/ledger/world/ledger.csv`](../gapwatch/ledger/world/ledger.csv): made 2026-12-19 with `gapwatch ledger --watchlist gapwatch/data/world_watchlist.csv --from-year 2019 --local gapwatch/local --out gapwatch/ledger/world`; rerun 2026-12-26: compared with the full run of 19 December (GitHub run 50437461357): every share for all 4,340 country-quarters is the same. All 31 quarters were also counted again with separate code: recount.csv
- **File** [`gapwatch/ledger/world/recount.csv`](../gapwatch/ledger/world/recount.csv): made 2026-12-26 with `python gapwatch/scripts/world_recount.py count --outlines local/ne_10m_admin_0_countries.geojson --cache local/recount 2019Q1 ... 2026Q3, then: python gapwatch/scripts/world_recount.py shares --cache local/recount --out gapwatch/ledger/world/recount.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Sentinel-1A acquisition plan, 27 January to 16 February 2023 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4866447/S1A_MP_USER_20230127T160000_20230216T180000.kml), read 2026-12-26 (file downloaded from ESA's site; found through a web search, because the plans page no longer links it. SHA-256 9fd657dd8e09fa9a5f196aed3fc8b302f90fe435b67d967b2134caed14b1d2e0)
- **Second, separate check:** yes. Two. First, ESA's plan of what the satellite was told to take: for 28 January to 15 February 2023 it left 24% of the land without a pass, the archive has no picture of 24%, and 97% of the land with no picture had no pass planned. So the gap was planned, not lost in an archive. Second, NASA keeps its own list of the same European pictures. Counted there for 175 countries, 25% to 28% of the land was dark in the same 13 quarters. It reads higher mainly because that search leaves out the coarse sea-ice mode. On 26 December 2026 every scene of all 31 quarters was also counted again from Microsoft's list with separate code and finer outlines.
- **What else would give this number?** Images could have been taken and be missing from the copy of the archive we counted. **Ruled out.** NASA's own list gives 25% to 28%, and ESA's plan for 19 days in 2023 left out the same 24% of land.
- **A share of what?** the world's land outside Antarctica. Left out: Antarctica; NASA's list also leaves out North Korea.
- **Still uncertain:** Both lists hold what Europe released. Neither can show a picture that was taken and never released. For one 19-day window the plan says there was hardly any.
- **Still uncertain:** In 49 of 4,309 country-quarters outside the crisis list the two archives differ by more than 10 points. Most are in the far north. The French Southern Lands are unexplained.
- **Still uncertain:** The three-pass line was our choice. Counting only land with no pass at all, the share is about a point and a half lower on average.
- **Still uncertain:** "Counting map squares equally" is loose: squares count equally inside a country, and countries count by their size. If every square on Earth counted the same, it would be 23% to 26%.
- **Still uncertain:** North Korea is not in NASA's count.
- **Still uncertain:** "Unwatched" is too strong. Free camera satellites, commercial radar and military satellites kept working.
- **Still uncertain:** ESA's own plan files could be tested for 19 days of January and February 2023 and 19 days of early 2022 only. The older files are on another ESA site that this machine can't open.

### Most of the land that was dark from 2022 to early 2025 got no free radar image at all in the quarter, not just one or two.

**Holds.** Checked 2026-12-26: Worked it out from the country rows of both archives, and again from my own count of every scene.

- **Where we say it:** [radar-world](../site/views/radar-world.json) page, [gapwatch/ledger/world/README.md](../gapwatch/ledger/world/README.md)
- **more than half in every quarter:** [`gapwatch/ledger/world/recount.csv`](../gapwatch/ledger/world/recount.csv), min of `share_none / share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **about nine tenths in the average quarter:** [`gapwatch/ledger/world/recount.csv`](../gapwatch/ledger/world/recount.csv), mean of `share_none / share_dark` where period 2022 Q1 to 2025 Q1 (13 in all)
- **File** [`gapwatch/ledger/second_archive/global.csv`](../gapwatch/ledger/second_archive/global.csv): made 2026-12-26 with `python gapwatch/scripts/global_share.py local/ne_110m_admin_0_countries.geojson gapwatch/ledger/second_archive/global.csv gapwatch/ledger/second_archive/crisis.csv gapwatch/ledger/second_archive/world.csv`; never rerun since
- **File** [`gapwatch/ledger/second_archive/world.csv`](../gapwatch/ledger/second_archive/world.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job world (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437461357/gapwatch-world-joined-50437461357 --out gapwatch/ledger/second_archive/world.csv`; never rerun since
- **File** [`gapwatch/ledger/world/recount.csv`](../gapwatch/ledger/world/recount.csv): made 2026-12-26 with `python gapwatch/scripts/world_recount.py count --outlines local/ne_10m_admin_0_countries.geojson --cache local/recount 2019Q1 ... 2026Q3, then: python gapwatch/scripts/world_recount.py shares --cache local/recount --out gapwatch/ledger/world/recount.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** yes. NASA's rows for 175 countries give the same: 25% of the land had no pass and 26% had fewer than three, in the average quarter.
- **What else would give this number?** The same: images missing from the copy we counted. **Ruled out.** NASA's list gives the same: 25% of land with no pass, 26% with fewer than three.
- **Still uncertain:** In the first quarter of 2025 it was only about seven tenths, because the first pictures from Sentinel-1C were arriving.

### Of the land that was dark in July to September 2023, 92% had been covered in the same months of 2021 only with the help of Sentinel-1B, the satellite that failed on 23 December 2021.

**Holds.** Checked 2026-12-26: Counted every scene of both quarters for the whole world, split by satellite, with new code. Read ESA's notice of the end of Sentinel-1B.

- **Where we say it:** [radar-world](../site/views/radar-world.json) page, [EDITORIAL.md](../EDITORIAL.md), [README.md](../README.md), [gapwatch/ledger/world/README.md](../gapwatch/ledger/world/README.md)
- **92%:** [`gapwatch/ledger/world/who_covered.csv`](../gapwatch/ledger/world/who_covered.csv), `dark_that_needed_1b` where iso3 WORLD
- **6% was land the working satellite had covered and then dropped:** [`gapwatch/ledger/world/who_covered.csv`](../gapwatch/ledger/world/who_covered.csv), `dark_that_1a_had_covered` where iso3 WORLD
- **failed on 23 December 2021:** from [ESA, Mission ends for Copernicus Sentinel-1B satellite, 3 August 2022](https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Mission_ends_for_Copernicus_Sentinel-1B_satellite)
- **97% of the land with no picture in late January 2022 was on Sentinel-1B's last plan:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture_but_on_lost_plan` where place WORLD, from 2022-01-15
- **96% of the land with no picture in early 2023 was on it too:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture_but_on_lost_plan` where place WORLD, from 2023-01-28
- **File** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv): made 2026-12-26 with `python gapwatch/scripts/plan_check.py --cache gapwatch/local/plan_check --outlines gapwatch/local/ne_10m_admin_0_countries.geojson --zones gapwatch/data/sea_zones.csv --out gapwatch/ledger/plans/past_plans.csv --lost 1B.kml --window 2022-01-15:2022-02-02:A:1B.kml --window 2023-01-28:2023-02-15:A:1A_2023.kml --window 2026-02-11:2026-03-01:A:1A_2026.kml (full file names at the top of the script)`; rerun 2026-12-26: Run again the same day, plan files and live archive both read again: the file came out identical, byte for byte.
- **File** [`gapwatch/ledger/world/which_satellite.csv`](../gapwatch/ledger/world/which_satellite.csv): made 2026-12-23 with `python gapwatch/scripts/which_satellite.py --areas SDN,TCD,AGO,VEN,KAZ,AUS,COL,RUS --local gapwatch/local --out gapwatch/ledger/world/which_satellite.csv`; rerun 2026-12-26: Not run again for these eight. The same script was run for North Korea, China, Mongolia and Brazil. It gave the same answers as who_covered.csv: 35%, 65%, 90% and 80% of their dark land had not been covered by 1A alone.
- **File** [`gapwatch/ledger/world/who_covered.csv`](../gapwatch/ledger/world/who_covered.csv): made 2026-12-26 with `python gapwatch/scripts/world_recount.py who --cache local/recount --out gapwatch/ledger/world/who_covered.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [ESA, Mission ends for Copernicus Sentinel-1B satellite, 3 August 2022](https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Mission_ends_for_Copernicus_Sentinel-1B_satellite), read 2026-12-26 (web page opened through a page reader (a copy stored the day before))
- **Source:** [Copernicus, Sentinel-1C user data opening](https://sentinels.copernicus.eu/-/sentinel-1c-user-data-opening), read 2026-12-26 (web page opened; it says data opens from 26 March)
- **Source:** [Sentinel-1 mission status report 389, 11 to 17 January 2022, European Space Agency](https://sentinels.copernicus.eu/documents/247904/4742744/Sentinel-1-Mission_Status_Report_389-Period-11-17_Jan_2022.pdf), read 2026-12-26 (PDF read in full; it says the plan was being reviewed to fill, to some extent, some gaps)
- **Source:** [Sentinel-1B acquisition plan, 14 January to 3 February 2022 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4742709/Sentinel-1B_MP_20220114T160000_20220203T180000.kml), read 2026-12-26 (file downloaded from ESA's plans page. SHA-256 f46f5595f7860a48b84fa85c247f995fcda5ccb5f4e95b2004050c133b17c58b)
- **Source:** [Sentinel-1A acquisition plan, 27 January to 16 February 2023 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4866447/S1A_MP_USER_20230127T160000_20230216T180000.kml), read 2026-12-26 (file downloaded from ESA's site; found through a web search, because the plans page no longer links it. SHA-256 9fd657dd8e09fa9a5f196aed3fc8b302f90fe435b67d967b2134caed14b1d2e0)
- **Second, separate check:** yes. ESA's orders, not pictures. Sentinel-1B's last plan, for 14 January to 3 February 2022, was never carried out. 97% of the land Sentinel-1A did not photograph in those days was on it. The method and the dates differ from the 92%, so the two numbers need not match. An older script also counts eight countries in another way and agrees: all of the dark land in seven, 93% in Russia.
- **What else would give this number?** The other satellite could have been pointed somewhere else, so that the loss of 1B only looks like the cause. **Partly.** That is half of the cause: ESA chose to put Europe first. North Korea is the clearest exception.
- **A share of what?** land dark in July to September 2023. Left out: land that was already dark in the same months of 2021.
- **Still uncertain:** The lost satellite is only half of the cause. The European Space Agency chose where to point the one that was left, and put Europe first.
- **Still uncertain:** The test compares one quarter of 2021 with one quarter of 2023.
- **Still uncertain:** It does not hold everywhere: see North Korea and China.
- **Still uncertain:** Of the land that only had enough passes thanks to 1B in 2021, about a quarter was still covered in 2023. So losing 1B made a place likely to go dark, not certain.
- **Still uncertain:** ESA's own plan files could be tested for 19 days of January and February 2023 and 19 days of early 2022 only. The older files are on another ESA site that this machine can't open.

### In 30 European countries, not one map square went dark in any quarter from 2022 to early 2025.

**Holds.** Checked 2026-12-26: Read all 390 country-quarters in both archives.

- **Where we say it:** [gapwatch/ledger/world/README.md](../gapwatch/ledger/world/README.md)
- **not one:** [`gapwatch/ledger/world/ledger.csv`](../gapwatch/ledger/world/ledger.csv), max of `share_below_minimum` where period 2022 Q1 to 2025 Q1 (13 in all), iso3 AUT to CHE (30 in all)
- **30:** not worked out again: the length of the list of countries, counted by hand: 26 of the 27 EU members (Malta is too small for the outline file), Norway, Iceland, Britain and Switzerland
- **File** [`gapwatch/ledger/second_archive/world.csv`](../gapwatch/ledger/second_archive/world.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job world (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437461357/gapwatch-world-joined-50437461357 --out gapwatch/ledger/second_archive/world.csv`; never rerun since
- **File** [`gapwatch/ledger/world/ledger.csv`](../gapwatch/ledger/world/ledger.csv): made 2026-12-19 with `gapwatch ledger --watchlist gapwatch/data/world_watchlist.csv --from-year 2019 --local gapwatch/local --out gapwatch/ledger/world`; rerun 2026-12-26: compared with the full run of 19 December (GitHub run 50437461357): every share for all 4,340 country-quarters is the same. All 31 quarters were also counted again with separate code: recount.csv
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** yes. NASA's copy also shows none in all 390 country-quarters.
- **Still uncertain:** Far-off territories of these countries are counted on their own or with the outline file's borders, and some of those did go dark.

### From 2022 to 2024, 352 million to 383 million people in an average quarter, 4.5% to 4.9% of everyone, lived where free radar took fewer than three pictures. In early 2025 it was 3.9%, and by the second half of 2025 it was 0.5%.

**Holds.** Checked 2026-12-26: Added the country rows up again: the same totals. Counted again with Kontur's map over every scene of 2022 to 2025.

- **Where we say it:** [people-dark](../site/views/people-dark.json) page, [README.md](../README.md), [gapwatch/ledger/people/README.md](../gapwatch/ledger/people/README.md)
- **352 million:** [`gapwatch/ledger/people/ghsl_global.csv`](../gapwatch/ledger/people/ghsl_global.csv), min of `people_dark_per_quarter` where year 2022 or 2023 or 2024
- **383 million:** [`gapwatch/ledger/people/ghsl_global.csv`](../gapwatch/ledger/people/ghsl_global.csv), max of `people_dark_per_quarter` where year 2022 or 2023 or 2024
- **4.5%:** [`gapwatch/ledger/people/ghsl_global.csv`](../gapwatch/ledger/people/ghsl_global.csv), min of `share_people_dark` where year 2022 or 2023 or 2024
- **4.9%:** [`gapwatch/ledger/people/ghsl_global.csv`](../gapwatch/ledger/people/ghsl_global.csv), max of `share_people_dark` where year 2022 or 2023 or 2024
- **3.9%:** [`gapwatch/ledger/people/ghsl_2025_quarters.csv`](../gapwatch/ledger/people/ghsl_2025_quarters.csv), `share_people_dark` where period 2025 Q1
- **0.5%:** [`gapwatch/ledger/people/ghsl_2025_quarters.csv`](../gapwatch/ledger/people/ghsl_2025_quarters.csv), max of `share_people_dark` where period 2025 Q3 or 2025 Q4
- **about one person in twenty:** [`gapwatch/ledger/people/ghsl_global.csv`](../gapwatch/ledger/people/ghsl_global.csv), mean of `share_people_dark` where year 2022 or 2023 or 2024
- **346 million on a second population map, lowest year:** [`gapwatch/ledger/people/second_map.csv`](../gapwatch/ledger/people/second_map.csv), mean of `people_dark` where iso3 WORLD, year 2023
- **382 million on a second population map, highest year:** [`gapwatch/ledger/people/second_map.csv`](../gapwatch/ledger/people/second_map.csv), mean of `people_dark` where iso3 WORLD, year 2022
- **File** [`gapwatch/ledger/people/ghsl_2025_quarters.csv`](../gapwatch/ledger/people/ghsl_2025_quarters.csv): made 2026-12-19 with `python gapwatch/scripts/ghsl_cells.py local/ghsl 2022,2023,2024,2025, then gapwatch exposure --events local/ghsl/quarters.csv --from-year 2022 --to-year 2025 --at point --part N/6 for N from 1 to 6, then gapwatch exposure-merge, run once per quarter of 2025 with an events file holding that quarter only, then the last step: python gapwatch/scripts/ghsl_tables.py quarters`; rerun 2026-12-26: Partly. ghsl_tables.py check added the country rows up again: they match the world rows to within 3 people in every year and exactly in every quarter of 2025, and the four quarters of 2025 match the year in all 175 countries. The count itself was not run again.
- **File** [`gapwatch/ledger/people/ghsl_countries.csv`](../gapwatch/ledger/people/ghsl_countries.csv): made 2026-12-19 with `python gapwatch/scripts/ghsl_cells.py local/ghsl 2022,2023,2024,2025, then gapwatch exposure --events local/ghsl/quarters.csv --from-year 2022 --to-year 2025 --at point --part N/6 for N from 1 to 6, then gapwatch exposure-merge, then the last step: python gapwatch/scripts/ghsl_tables.py years`; rerun 2026-12-26: Partly. ghsl_tables.py check added the country rows up again: they match the world rows to within 3 people in every year and exactly in every quarter of 2025, and the four quarters of 2025 match the year in all 175 countries. The count itself was not run again.
- **File** [`gapwatch/ledger/people/ghsl_global.csv`](../gapwatch/ledger/people/ghsl_global.csv): made 2026-12-19 with `python gapwatch/scripts/ghsl_cells.py local/ghsl 2022,2023,2024,2025, then gapwatch exposure --events local/ghsl/quarters.csv --from-year 2022 --to-year 2025 --at point --part N/6 for N from 1 to 6, then gapwatch exposure-merge, then the last step: python gapwatch/scripts/ghsl_tables.py years`; rerun 2026-12-26: Partly. ghsl_tables.py check added the country rows up again: they match the world rows to within 3 people in every year and exactly in every quarter of 2025, and the four quarters of 2025 match the year in all 175 countries. The count itself was not run again.
- **File** [`gapwatch/ledger/people/second_map.csv`](../gapwatch/ledger/people/second_map.csv): made 2026-12-26 with `python gapwatch/scripts/world_recount.py people --cache local/recount --population local/kontur_population_20220630_r6.gpkg --out gapwatch/ledger/people/second_map.csv`; never rerun since
- **Source:** [GHSL population grid GHS-POP R2023A, European Commission Joint Research Centre](https://human-settlement.emergency.copernicus.eu/ghs_pop2023.php), read 2026-12-19 (2020 and 2025 grids downloaded from the Joint Research Centre's server; the server and page could not be opened on 26 December 2026)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Kontur Population, 3 km hexagons, June 2022 release, on the UN's Humanitarian Data Exchange](https://data.humdata.org/dataset/kontur-population-dataset-3km), read 2026-12-23 (kontur_population_20220630_r6.gpkg downloaded; the page's listing was read again on 26 December 2026)
- **Second, separate check:** yes. Kontur's population map, a different map, laid over a separate count of every scene: 382 million in 2022, 346 million in 2023, 359 million in 2024, against 383, 352 and 370 million here.
- **What else would give this number?** The population map could be wrong about who lives where. **Ruled out.** A second map, Kontur, gives 382, 346 and 359 million against 383, 352 and 370 million.
- **A share of what?** everyone on the population map. Left out: about 2% of people, in squares outside the country outlines.
- **Still uncertain:** The count with the EU's map could not be run again: its server was closed on 23 and 26 December 2026.
- **Still uncertain:** Both population maps show where people lived before recent wars. They do not follow people who fled.
- **Still uncertain:** About 2% of people live in squares that fall outside the rough country outlines, and are left out.
- **Still uncertain:** Both population maps are laid over the same European archive.

### Rio de Janeiro got no free radar picture from 14 April 2022 to 10 October 2024, two and a half years.

**Corrected.** Checked 2026-12-26: Asked the live archive for every scene over the city from 2021 to 2025. The heading said "for a year". The gap was longer. The folder's text also said 13 to 16 passes a quarter in 2021; both archives give 7 or 8.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md), [gapwatch/ledger/people/README.md](../gapwatch/ledger/people/README.md)
- **none in 2023:** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv), `q1` where city Rio de Janeiro, year 2023
- **none in 2023:** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv), `q2` where city Rio de Janeiro, year 2023
- **none in 2023:** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv), `q3` where city Rio de Janeiro, year 2023
- **none in 2023:** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv), `q4` where city Rio de Janeiro, year 2023
- **none in the first three quarters of 2024:** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv), `q1` where city Rio de Janeiro, year 2024
- **none in the first three quarters of 2024:** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv), `q2` where city Rio de Janeiro, year 2024
- **none in the first three quarters of 2024:** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv), `q3` where city Rio de Janeiro, year 2024
- **none in the second half of 2022:** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv), `q3` where city Rio de Janeiro, year 2022
- **none in the second half of 2022:** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv), `q4` where city Rio de Janeiro, year 2022
- **none in 2023 in NASA's copy:** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv), `passes` where place Rio de Janeiro, year 2023
- **File** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv): made 2026-12-26 with `python gapwatch/scripts/city_check.py local/ne_places.geojson --names "Rio de Janeiro,Pyongyang,Luanda,Harare,Novosibirsk,São Paulo,Los Angeles,Shanghai,Naha,Tokyo,Seoul,Capitol Hill" --year 2021,2022,2023,2024,2025 > gapwatch/ledger/people/city_passes.csv`; never rerun since
- **File** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv): made 2026-12-26 with `gh api repos/VaishGajaraj/nightjar/actions/jobs/JOB/logs > logs/JOB.log for jobs 153798874505, 153804337953, 153865466581, 153869588285, 159275597331, 159277972958, 159278028900 and 160792574291, then: python gapwatch/scripts/second_archive_places.py logs/*.log --out gapwatch/ledger/second_archive/places.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth populated places](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-populated-places/), read 2026-12-23 (downloaded from the project's own GitHub copy)
- **Second, separate check:** yes. NASA's copy gives the same counts for every quarter of 2021 to 2023. It was not asked about 2024.
- **Still uncertain:** One point stands for the city: the centre of its map square, and the city's listed position. Both give the same dates. Other parts of a large city can differ.
- **Still uncertain:** Free camera satellites kept photographing Rio in clear weather.

### Five Pacific states, the Marshall Islands, Tuvalu, Nauru, Niue and the Cook Islands, got no free radar pictures in almost any quarter since 2019.

**Holds.** Checked 2026-12-26: Asked the live archive again for all five in 16 quarters each: two scenes over the Marshall Islands in early 2024, three nearby in 2026, and nothing else. Read NASA's counts from the job's log.

- **Where we say it:** [pacific-allies](../site/views/pacific-allies.json) page, [gapwatch/ledger/indopacific/README.md](../gapwatch/ledger/indopacific/README.md)
- **155 quarters for the five together:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), number of rows with `passes` where iso3 MHL to COK (5 in all)
- **1 pass in all of them:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), sum of `passes` where iso3 MHL to COK (5 in all)
- **always 100% dark:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), min of `area_share_below_minimum` where iso3 MHL to COK (5 in all)
- **no pass at all over Majuro, Funafuti, Alofi and Avarua in NASA's copy, 2019 to 2026:** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv), max of `passes` where place Majuro or Funafuti or Alofi or Avarua
- **File** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv): made 2026-12-26 with `gapwatch ledger --watchlist gapwatch/data/indo_pacific_watchlist.csv --from-year 2019 --outlines 10m --local gapwatch/local --shard K/6 --out gapwatch/local/ipK for K from 1 to 6, then all areas/*.json files copied into gapwatch/local/ip/areas and the same command run once with --out gapwatch/local/ip and no --shard`; rerun 2026-12-26: All 44 places searched again on the live archive and set beside the first run of 19 December: squares, shares and medians are the same in all 1,364 rows. The passes column was too high in 314 rows (13 places) and the list of satellites was wrong in 21, because the old code also counted passes over the neighbours. This file is the new run. Also, 161 place-quarters for 13 places were counted with separate code and random points: 154 were within 5 points. The 7 others are 5 for Micronesia (40% against 35%) and 2 for the Northern Mariana Islands (8% against 19%, 49% against 35%).
- **File** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv): made 2026-12-26 with `gh api repos/VaishGajaraj/nightjar/actions/jobs/JOB/logs > logs/JOB.log for jobs 153798874505, 153804337953, 153865466581, 153869588285, 159275597331, 159277972958, 159278028900 and 160792574291, then: python gapwatch/scripts/second_archive_places.py logs/*.log --out gapwatch/ledger/second_archive/places.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Natural Earth populated places](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-populated-places/), read 2026-12-23 (downloaded from the project's own GitHub copy)
- **Second, separate check:** yes. NASA's copy, in every imaging mode, has no pass over the main towns of four of the five from 2019 to 26 December 2026. Suva in Fiji, the control, has 86 to 94 a year. Nauru was not asked for there.
- **What else would give this number?** Images could exist in another mode or another copy. **Ruled out.** NASA's copy, in every mode, has none for the main towns of four of the five. Suva in Fiji, asked the same way, has 86 to 94 a year.
- **Still uncertain:** This counts Europe's radar on Sentinel-1 only. Free camera satellites do photograph these islands.
- **Still uncertain:** The Marshall Islands did get one pass, in early 2024, over about a third of the land. A few scenes near Tuvalu and the Cook Islands appeared in the last quarter of 2026, after the table ends.

### Guam went from 75% dark in 2019 to 2021 to 100% in 2022 to 2024, Micronesia from 33% to 100%, and the Northern Mariana Islands from 9% to 69%.

**Corrected.** Checked 2026-12-26: Counted Guam, Micronesia, the Northern Marianas, Palau and the Solomon Islands again live. "US territories and Compact states went dark too" was wrong as a general statement and is corrected in the folder.

- **Where we say it:** [pacific-allies](../site/views/pacific-allies.json) page, [gapwatch/ledger/indopacific/README.md](../gapwatch/ledger/indopacific/README.md)
- **75%:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 GUM, year 2019 or 2020 or 2021
- **100%, Guam:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 GUM, year 2022 or 2023 or 2024
- **33%:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 FSM, year 2019 or 2020 or 2021
- **100%, Micronesia:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 FSM, year 2022 or 2023 or 2024
- **9%:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 MNP, year 2019 or 2020 or 2021
- **69%:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 MNP, year 2022 or 2023 or 2024
- **27%, American Samoa before:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 ASM, year 2019 or 2020 or 2021
- **27%, American Samoa after:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 ASM, year 2022 or 2023 or 2024
- **100%, Palau before:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 PLW, year 2019 or 2020 or 2021
- **30%, Palau after:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 PLW, year 2022 or 2023 or 2024
- **File** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv): made 2026-12-26 with `gapwatch ledger --watchlist gapwatch/data/indo_pacific_watchlist.csv --from-year 2019 --outlines 10m --local gapwatch/local --shard K/6 --out gapwatch/local/ipK for K from 1 to 6, then all areas/*.json files copied into gapwatch/local/ip/areas and the same command run once with --out gapwatch/local/ip and no --shard`; rerun 2026-12-26: All 44 places searched again on the live archive and set beside the first run of 19 December: squares, shares and medians are the same in all 1,364 rows. The passes column was too high in 314 rows (13 places) and the list of satellites was wrong in 21, because the old code also counted passes over the neighbours. This file is the new run. Also, 161 place-quarters for 13 places were counted with separate code and random points: 154 were within 5 points. The 7 others are 5 for Micronesia (40% against 35%) and 2 for the Northern Mariana Islands (8% against 19%, 49% against 35%).
- **File** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv): made 2026-12-26 with `gh api repos/VaishGajaraj/nightjar/actions/jobs/JOB/logs > logs/JOB.log for jobs 153798874505, 153804337953, 153865466581, 153869588285, 159275597331, 159277972958, 159278028900 and 160792574291, then: python gapwatch/scripts/second_archive_places.py logs/*.log --out gapwatch/ledger/second_archive/places.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Natural Earth populated places](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-populated-places/), read 2026-12-23 (downloaded from the project's own GitHub copy)
- **Source:** [ESA, Mission ends for Copernicus Sentinel-1B satellite, 3 August 2022](https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Mission_ends_for_Copernicus_Sentinel-1B_satellite), read 2026-12-26 (web page opened through a page reader (a copy stored the day before))
- **Source:** [The Freely Associated States and the Compacts, US Department of the Interior (testimony of 29 March 2022 and the Compacts page)](https://www.doi.gov/ocl/freely-associated-states-0), read 2026-12-26 (both pages opened; they name Micronesia, the Marshall Islands and Palau, US funding, and US defence rights)
- **Second, separate check:** yes. NASA's copy, in every mode: Palikir in Micronesia had 30, 30 and 33 passes in 2019 to 2021 and none in 2022 to 2024. Capitol Hill in the Northern Marianas had 29 in 2021, then 0, 0 and 1. Guam was not asked for there.
- **What else would give this number?** These islands could have been dark before the satellite failed too. **Partly.** Guam was, in 9 of the 12 quarters before. Micronesia was not: 30 or more passes a year, then none.
- **A share of what?** the map squares over each territory; Guam has only four. Left out: American Samoa, which did not change, and Palau, which got better.
- **Still uncertain:** Guam sits on four map squares, and was dark in 9 of the 12 quarters before the failure too, with both satellites flying. So the failure ended six months of good coverage, not years of it.
- **Still uncertain:** It is not true of every US territory or Compact state. American Samoa did not change. Palau got better.
- **Still uncertain:** Counted with fine outlines and random points, Micronesia was 40% dark before, not 33%.

### In 2022 to 2024 an average of 1% of Japan and 7% of South Korea got fewer than three free radar passes a quarter. The averages hide Okinawa, where the main city got 5 passes in those three years, and one quarter when South Korea was 31% dark.

**Corrected.** Checked 2026-12-27: Counted Japan and South Korea again live in seven quarters: within 2 points. Counted Naha, Tokyo and Seoul pass by pass.

- **Where we say it:** [pacific-allies](../site/views/pacific-allies.json) page, [gapwatch/ledger/indopacific/README.md](../gapwatch/ledger/indopacific/README.md)
- **1%:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 JPN, year 2022 or 2023 or 2024
- **7%:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), mean of `area_share_below_minimum` where iso3 KOR, year 2022 or 2023 or 2024
- **31%, South Korea at the end of 2023:** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv), max of `area_share_below_minimum` where iso3 KOR, year 2023
- **27 passes over Naha in 2021, NASA's copy:** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv), `passes` where place Naha, year 2021
- **5 passes over Naha in 2022 to 2024, NASA's copy:** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv), sum of `passes` where place Naha, year 2022 or 2023 or 2024
- **File** [`gapwatch/ledger/indopacific/ledger.csv`](../gapwatch/ledger/indopacific/ledger.csv): made 2026-12-26 with `gapwatch ledger --watchlist gapwatch/data/indo_pacific_watchlist.csv --from-year 2019 --outlines 10m --local gapwatch/local --shard K/6 --out gapwatch/local/ipK for K from 1 to 6, then all areas/*.json files copied into gapwatch/local/ip/areas and the same command run once with --out gapwatch/local/ip and no --shard`; rerun 2026-12-26: All 44 places searched again on the live archive and set beside the first run of 19 December: squares, shares and medians are the same in all 1,364 rows. The passes column was too high in 314 rows (13 places) and the list of satellites was wrong in 21, because the old code also counted passes over the neighbours. This file is the new run. Also, 161 place-quarters for 13 places were counted with separate code and random points: 154 were within 5 points. The 7 others are 5 for Micronesia (40% against 35%) and 2 for the Northern Mariana Islands (8% against 19%, 49% against 35%).
- **File** [`gapwatch/ledger/people/city_passes.csv`](../gapwatch/ledger/people/city_passes.csv): made 2026-12-26 with `python gapwatch/scripts/city_check.py local/ne_places.geojson --names "Rio de Janeiro,Pyongyang,Luanda,Harare,Novosibirsk,São Paulo,Los Angeles,Shanghai,Naha,Tokyo,Seoul,Capitol Hill" --year 2021,2022,2023,2024,2025 > gapwatch/ledger/people/city_passes.csv`; never rerun since
- **File** [`gapwatch/ledger/second_archive/places.csv`](../gapwatch/ledger/second_archive/places.csv): made 2026-12-26 with `gh api repos/VaishGajaraj/nightjar/actions/jobs/JOB/logs > logs/JOB.log for jobs 153798874505, 153804337953, 153865466581, 153869588285, 159275597331, 159277972958, 159278028900 and 160792574291, then: python gapwatch/scripts/second_archive_places.py logs/*.log --out gapwatch/ledger/second_archive/places.csv`; never rerun since
- **File** [`gapwatch/ledger/second_archive/world.csv`](../gapwatch/ledger/second_archive/world.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job world (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437461357/gapwatch-world-joined-50437461357 --out gapwatch/ledger/second_archive/world.csv`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [Natural Earth populated places](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-populated-places/), read 2026-12-23 (downloaded from the project's own GitHub copy)
- **Second, separate check:** yes. In NASA's copy, with coarser outlines, the averages are 0.1% for Japan and 3.4% for South Korea, against 0.1% and 5.0% in Microsoft's copy with the same outlines.
- **What else would give this number?** A low average could hide places that lost everything. **Open.** It does: Okinawa's main city got 5 passes in three years. That is why the finding names it.
- **A share of what?** each country's land, averaged over 12 quarters. Left out: free photos and paid satellites.
- **Still uncertain:** Until 27 December 2026 this said the gap "barely touched" the allies. The numbers were right and the words were not, so the hidden gaps are now in the finding itself.
- **Still uncertain:** The Tokyo, Seoul and South Korea counts come from one archive.

### When Sentinel-1B failed, the waters around the Solomon Islands lost the most, from 54% dark to 99%. Around Guam it went from 73% to 90%.

**Holds.** Checked 2026-12-26: Ranked the change in all 17 zones: Solomon Islands +45 points, then Korea Strait +37, Sea of Japan +33, East China Sea +20, Guam +18. Counted the zones again live.

- **Where we say it:** [sea-indo-pacific](../site/views/sea-indo-pacific.json) page, [gapwatch/ledger/sea/README.md](../gapwatch/ledger/sea/README.md)
- **54%:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), mean of `share_below_minimum` where iso3 Z-SLB, year 2019 or 2020 or 2021
- **99%:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), mean of `share_below_minimum` where iso3 Z-SLB, year 2022 or 2023 or 2024
- **73%:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), mean of `share_below_minimum` where iso3 Z-GUM, year 2019 or 2020 or 2021
- **90%:** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv), mean of `share_below_minimum` where iso3 Z-GUM, year 2022 or 2023 or 2024
- **43% of the empty Solomon Islands sea was on Sentinel-1B's last plan:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture_but_on_lost_plan` where place Z-SLB, from 2022-01-15
- **23% around Guam:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_picture_but_on_lost_plan` where place Z-GUM, from 2022-01-15
- **99% of the Solomon Islands sea with no pass planned, early 2023:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place Z-SLB, from 2023-01-28
- **90% around Guam:** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv), `no_planned_pass` where place Z-GUM, from 2023-01-28
- **File** [`gapwatch/ledger/plans/past_plans.csv`](../gapwatch/ledger/plans/past_plans.csv): made 2026-12-26 with `python gapwatch/scripts/plan_check.py --cache gapwatch/local/plan_check --outlines gapwatch/local/ne_10m_admin_0_countries.geojson --zones gapwatch/data/sea_zones.csv --out gapwatch/ledger/plans/past_plans.csv --lost 1B.kml --window 2022-01-15:2022-02-02:A:1B.kml --window 2023-01-28:2023-02-15:A:1A_2023.kml --window 2026-02-11:2026-03-01:A:1A_2026.kml (full file names at the top of the script)`; rerun 2026-12-26: Run again the same day, plan files and live archive both read again: the file came out identical, byte for byte.
- **File** [`gapwatch/ledger/sea/ledger.csv`](../gapwatch/ledger/sea/ledger.csv): made 2026-12-19 with `python gapwatch/scripts/sea_ledger.py --zones gapwatch/data/sea_zones.csv --from-year 2019 --local gapwatch/local --out gapwatch/local/sea`; rerun 2026-12-26: Every zone and quarter counted again from the live archive with separate code, using squares with their centre at sea only. Every zone-quarter is within 7 points and mostly a little darker, as expected.
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [ESA, Mission ends for Copernicus Sentinel-1B satellite, 3 August 2022](https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Mission_ends_for_Copernicus_Sentinel-1B_satellite), read 2026-12-26 (web page opened through a page reader (a copy stored the day before))
- **Source:** [Sentinel-1B acquisition plan, 14 January to 3 February 2022 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4742709/Sentinel-1B_MP_20220114T160000_20220203T180000.kml), read 2026-12-26 (file downloaded from ESA's plans page. SHA-256 f46f5595f7860a48b84fa85c247f995fcda5ccb5f4e95b2004050c133b17c58b)
- **Source:** [Sentinel-1A acquisition plan, 27 January to 16 February 2023 (KML), European Space Agency](https://sentinels.copernicus.eu/documents/247904/4866447/S1A_MP_USER_20230127T160000_20230216T180000.kml), read 2026-12-26 (file downloaded from ESA's site; found through a web search, because the plans page no longer links it. SHA-256 9fd657dd8e09fa9a5f196aed3fc8b302f90fe435b67d967b2134caed14b1d2e0)
- **Second, separate check:** yes. ESA's orders. Sentinel-1B's last plan had been due to cover 43% of the empty sea around the Solomon Islands and 23% around Guam. The one satellite left was told to cover 1% and 10% in early 2023. The size of the loss fits. The order of the 17 boxes was counted in one archive only.
- **What else would give this number?** Any sea could have got darker in those years. **Partly.** Palau's waters and the Luzon Strait got lighter, so it was not everywhere. The order of the 17 boxes comes from one archive.
- **A share of what?** map squares in each of our 17 boxes. Left out: every sea outside those boxes.
- **Still uncertain:** "The most" is among our 17 boxes only, not among all seas.
- **Still uncertain:** The boxes are ours. Open ocean in a corner pushes a share up.
- **Still uncertain:** Palau's waters and the Luzon Strait got lighter in the same years, so the failure did not darken every sea.
- **Still uncertain:** ESA's own plan files could be tested for 19 days of January and February 2023 and 19 days of early 2022 only. The older files are on another ESA site that this machine can't open.

### At their worst quarter from 2022 to 2024, 56% of Guyana, 42% of Venezuela, 33% of Angola and 28% of Colombia got fewer than three free radar passes and fewer than three days with a clear Sentinel-2 photo. Counting free Landsat photos too, the worst quarters are 53%, 21%, 11% and 16%. Sudan, Chad and Libya lost radar over about half or more of their land but kept clear photos.

**Corrected.** Checked 2026-12-26: The whole command was run again, in parts: 268 of the 288 rows are done and all 268 are the same, digit for digit. That is 22 countries in full and Australia for 2024. Australia for 2022 and 2023 stopped partway when the catalogue answered with an error, and Russia had not finished after 90 minutes.

- **Where we say it:** [radar-blind](../site/views/radar-blind.json) page, [EDITORIAL.md](../EDITORIAL.md), [gapwatch/ledger/blind/README.md](../gapwatch/ledger/blind/README.md)
- **56%:** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv), max of `blind` where iso3 GUY
- **42%:** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv), max of `blind` where iso3 VEN
- **33%:** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv), max of `blind` where iso3 AGO
- **28%:** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv), max of `blind` where iso3 COL
- **about half or more:** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv), min of `radar_dark` where iso3 SDN. Sudan, its least dark quarter
- **about half or more:** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv), min of `radar_dark` where iso3 TCD. Chad, its least dark quarter
- **about half or more:** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv), min of `radar_dark` where iso3 LBY. Libya, its least dark quarter
- **kept clear photos:** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv), max of `blind` where iso3 SDN. Sudan, land short of both kinds in its worst quarter
- **kept clear photos:** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv), max of `blind` where iso3 TCD. Chad, land short of both kinds in its worst quarter
- **kept clear photos:** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv), max of `blind` where iso3 LBY. Libya, land short of both kinds in its worst quarter
- **53%:** [`gapwatch/ledger/blind/second_camera.csv`](../gapwatch/ledger/blind/second_camera.csv), max of `blind_landsat_added` where iso3 GUY. Landsat 8 and 9 counted as well
- **21%:** [`gapwatch/ledger/blind/second_camera.csv`](../gapwatch/ledger/blind/second_camera.csv), max of `blind_landsat_added` where iso3 VEN. Landsat 8 and 9 counted as well
- **11%:** [`gapwatch/ledger/blind/second_camera.csv`](../gapwatch/ledger/blind/second_camera.csv), max of `blind_landsat_added` where iso3 AGO. Landsat 8 and 9 counted as well
- **16%:** [`gapwatch/ledger/blind/second_camera.csv`](../gapwatch/ledger/blind/second_camera.csv), max of `blind_landsat_added` where iso3 COL. Landsat 8 and 9 counted as well
- **File** [`gapwatch/ledger/blind/blind.csv`](../gapwatch/ledger/blind/blind.csv): made 2026-12-16 with `gapwatch blind --watchlist gapwatch/data/world_watchlist.csv --areas AGO,AUS,BOL,BRA,BWA,DZA,EGY,GAB,GUY,KAZ,MNG,NAM,PRK,PRY,RUS,SUR,VEN,ZMB,ZWE --from-year 2022 --to-year 2024 --local gapwatch/local --out gapwatch/local/blind; the same with --watchlist gapwatch/data/watchlist.csv --areas COL,LBY,SDN,SSD,TCD`; rerun 2026-12-26: The whole command was run again, in parts: 268 of the 288 rows are done and all 268 are the same, digit for digit. That is 22 countries in full and Australia for 2024. Australia for 2022 and 2023 stopped partway when the catalogue answered with an error, and Russia had not finished after 90 minutes.
- **File** [`gapwatch/ledger/blind/cloud_figure.csv`](../gapwatch/ledger/blind/cloud_figure.csv): made 2026-12-26 with `python gapwatch/scripts/blind_cloud_figure.py --local gapwatch/local --google-index g.csv --out gapwatch/ledger/blind/cloud_figure.csv`; rerun 2026-12-26: Made twice that day, the first time with a draft of the script: the same figures.
- **File** [`gapwatch/ledger/blind/second_camera.csv`](../gapwatch/ledger/blind/second_camera.csv): made 2026-12-26 with `python gapwatch/scripts/blind_second_camera.py --local gapwatch/local --google-index g.csv --out gapwatch/ledger/blind/second_camera.csv`; rerun 2026-12-26: The columns that don't use Google's list were made twice that day, and all 48 rows were the same. The Sentinel column equals the ledger's in all 48.
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-2 L2A catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a), read 2026-12-26 (searched by script for scenes with 30% cloud or less)
- **Source:** [Landsat Collection 2 Level 2 catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2), read 2026-12-26 (by script, through the catalogue's public search address)
- **Source:** [Google's public list of ESA's original Sentinel-2 files](https://storage.googleapis.com/gcp-public-data-sentinel-2/index.csv.gz), read 2026-12-26 (the whole list (3.9 GB, sha256 d4706d3985ea5e9077ed524c131d6884953fd06efff2da7ba5b0012a2eba4148) read by script; it ends in August 2024)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** yes. Two checks, with the rule for agreement written first. Both disagree with the photo half. Counting free photos from another camera, Landsat, takes Venezuela's worst quarter from 42% to 18%, Angola's from 33% to 11% and Colombia's from 28% to 16%; Guyana's only from 56% to 50%. Google's list of the same Sentinel-2 photos holds every photo that Microsoft lists, but with ESA's other cloud figure, and gives 37%, 24%, 4% and 18%. The radar half agrees with NASA's copy of the archive.
- **What else would give this number?** The photo half could come from the cloud figure we chose. **Open.** It does. With ESA's other cloud figure Angola's 33% is about 4%. Only Guyana's is firm either way.
- **A share of what?** each country's land, in its own worst quarter. Left out: every country outside the 24 counted; Landsat photos are given separately.
- **Still uncertain:** The photo half depends on which of ESA's two cloud figures is used. With the other one, Angola's 33% is about 4%. We don't know which is closer to the truth.
- **Still uncertain:** Only Guyana's figure is firm: 53% to 56% in the second quarter of 2022, whichever way it is counted.
- **Still uncertain:** Fewer than three looks is not the same as none. Land with no look of either kind was about 48% of Guyana, 4% of Venezuela, 4% of Angola and 8% of Colombia.
- **Still uncertain:** Cloud is one figure for a whole photo, so a photo counted as clear can be cloudy over one place.
- **Still uncertain:** Only 24 countries were counted, and only these four were checked with Landsat.

### From July to September 2026, NISAR looked at almost all the land of all 36 crisis countries. No country had more than 0.2% of its land below three looks.

**Holds.** Checked 2026-12-26: I compared all 108 rows with the log GitHub kept of the run that made them: all the same. I could not ask NASA's catalogue again.

- **Where we say it:** [nisar](../site/views/nisar.json) page, [gapwatch/ledger/nisar/README.md](../gapwatch/ledger/nisar/README.md)
- **36:** [`gapwatch/ledger/nisar/countries.csv`](../gapwatch/ledger/nisar/countries.csv), count_distinct of `iso3` where quarter 3
- **0.2%:** [`gapwatch/ledger/nisar/countries.csv`](../gapwatch/ledger/nisar/countries.csv), max of `nisar_share_dark` where quarter 3
- **almost all:** [`gapwatch/ledger/nisar/countries.csv`](../gapwatch/ledger/nisar/countries.csv), mean of `nisar_share_dark` where quarter 3
- **File** [`gapwatch/ledger/nisar/countries.csv`](../gapwatch/ledger/nisar/countries.csv): made 2026-12-16 with `GitHub workflow gapwatch.yml, job nisar, then: python gapwatch/scripts/nisar_table.py *.log --out gapwatch/ledger/nisar/countries.csv`; rerun 2026-12-26: rebuilt from GitHub's log of that run: the same, byte for byte. NASA's catalogue itself was not asked again
- **Source:** [NISAR image catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-16 (searched by script on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** none; one method only. None. NASA's radar archive is the only publisher checked. NASA's general catalogue (cmr.earthdata.nasa.gov) was tried on 26 December 2026 and can't be reached from this machine either.
- **What else would give this number?** The catalogue could list looks that hold no usable picture. **Open.** No NISAR picture has been opened here, and NASA's is the only list.
- **A share of what?** each country's land. Left out: nothing known.
- **Still uncertain:** A look is a line in a catalogue. No NISAR picture has been opened here.
- **Still uncertain:** The country outlines are simple ones, so small areas at borders and coasts are approximate.
- **Still uncertain:** The step that joined the printed rows into the saved table was not kept as a script.

### Even with every clue a perfect analyst could name, a clue search over open maps left one possible site for 8% to 22% of verified events with a mapped clue, and ten or fewer for 28% to 71%, depending on the city.

**Holds.** Checked 2026-12-26: I downloaded the event table and the maps again and ran the tool for every city: the same table, byte for byte. I counted the 527 events with my own filter: 374, 108 and 45.

- **Where we say it:** [geolocate](../site/views/geolocate.json) page, [geolocate/results/README.md](../geolocate/results/README.md)
- **8%:** [`geolocate/results/rerun_17dec/all_clues.csv`](../geolocate/results/rerun_17dec/all_clues.csv), min of `share_1` where source event, vocab all. Kyiv
- **22%:** [`geolocate/results/rerun_17dec/all_clues.csv`](../geolocate/results/rerun_17dec/all_clues.csv), max of `share_1` where source event, vocab all. Mykolaiv, 10 of 45 events
- **28%:** [`geolocate/results/rerun_17dec/all_clues.csv`](../geolocate/results/rerun_17dec/all_clues.csv), min of `share_le10` where source event, vocab all. Kyiv
- **71%:** [`geolocate/results/rerun_17dec/all_clues.csv`](../geolocate/results/rerun_17dec/all_clues.csv), max of `share_le10` where source event, vocab all. Mykolaiv
- **3%:** [`geolocate/results/all_clues.csv`](../geolocate/results/all_clues.csv), min of `share_1` where source event, vocab all. the tool's first version, no longer in use
- **9%:** [`geolocate/results/all_clues.csv`](../geolocate/results/all_clues.csv), max of `share_1` where source event, vocab all. first version
- **a fifth to a half:** [`geolocate/results/all_clues.csv`](../geolocate/results/all_clues.csv), min of `share_le10` where source event, vocab all. first version, lowest city
- **a fifth to a half:** [`geolocate/results/all_clues.csv`](../geolocate/results/all_clues.csv), max of `share_le10` where source event, vocab all. first version, highest city
- **File** [`geolocate/results/all_clues.csv`](../geolocate/results/all_clues.csv): made 2026-12-16 with `at commit 67e8b4b: python geolocate/scripts/all_clues.py --events events.csv --out geolocate/results`; never rerun since
- **File** [`geolocate/results/rerun_17dec/all_clues.csv`](../geolocate/results/rerun_17dec/all_clues.csv): made 2026-12-23 with `curl -o events.csv https://raw.githubusercontent.com/mauforonda/ukraine/master/events.csv; python geolocate/scripts/all_clues.py --events events.csv --out geolocate/results/rerun_17dec`; rerun 2026-12-26: Event table and maps downloaded again and the whole table made again: all 20 rows the same, byte for byte, with the comparison cities. The event table that day had the sha256 06533b65d4090fd88f9e2732107da74b2c3c7cdc7d8df33c5fc5e8d92de848c9.
- **Source:** [Eyes on Russia event table, Bellingcat and the Centre for Information Resilience, copy kept by Mauricio Foronda](https://github.com/mauforonda/ukraine), read 2026-12-26 (events.csv downloaded and filtered with separate code: 527 events, dated 16 February to 15 November 2022. This is a copy. The original table was not checked against it)
- **Source:** [Overture Maps, release 2026-12-16.0](https://overturemaps.org/), read 2026-12-26 (map data for the three cities downloaded by script)
- **Second, separate check:** none; one method only. One data set and one method. The project's log says a second program that shares no code gave the same figures on 23 December.
- **What else would give this number?** A place picked at random could also be narrowed to one site. **Partly.** 5 of the 54 one-site results cover more than a square kilometre, so "one site" can be a whole road network.
- **A share of what?** events that had at least one clue on the map. Left out: events with no clue on the map.
- **Still uncertain:** This is a best case. Real analysts name fewer clues and get some wrong.
- **Still uncertain:** The highest shares come from Mykolaiv, which has only 45 events.
- **Still uncertain:** The event table is a copy kept on GitHub by someone else. It was not compared with the original.
- **Still uncertain:** The map is from December 2026 and the footage from 2022.
- **Still uncertain:** One site can be a whole road network: 5 of the 54 one-site results cover more than 1 square kilometre.

### Free radar could not show whether Darfur's fields were planted. From 2019 to 2021 its signal moved the same way as the harvest in 7 of 10 state-years, but nearby grass, shrub and bare ground moved with the fields in all 10.

**Corrected.** Checked 2026-12-26: The whole radar test was run again from the public archives: every figure in the result came out the same. The names of the radar images were saved this time. Then greenness and rain were worked out for the same places and years.

- **Where we say it:** [planted-area](../site/views/planted-area.json) page, [planted_area/README.md](../planted_area/README.md)
- **7:** [`planted_area/results/h2/result.json`](../planted_area/results/h2/result.json), number of rows with `state` where matched Yes
- **10:** [`planted_area/results/h2/result.json`](../planted_area/results/h2/result.json), number of rows with `state`
- **all 10:** [`planted_area/results/h2/control_exploratory.json`](../planted_area/results/h2/control_exploratory.json), number of rows with `state`. pairs compared; that fields and other land moved the same way in each was worked out by separate code from the shares in this file
- **File** [`planted_area/data/cfsam_harvested_area.csv`](../planted_area/data/cfsam_harvested_area.csv): made 2026-12-16 with `Typed from Table 12 and Table 9 of the two FAO reports by reading the text of the PDFs; no script`; never rerun since
- **File** [`planted_area/results/h2/control_exploratory.json`](../planted_area/results/h2/control_exploratory.json): made 2026-12-16 with `python planted_area/scripts/run_h2.py (a second run the same day, after the comparison land was added to the script); its result.json was then renamed by hand`; rerun 2026-12-26: Run again: four states the same, digit for digit. North Darfur differs a little (into 2020, fields -0.005 and other land -0.030, not -0.020 and -0.036), because the square that failed then loaded this time. Fields and other land still move the same way in all 10.
- **File** [`planted_area/results/h2/rerun_26dec/result.json`](../planted_area/results/h2/rerun_26dec/result.json): made 2026-12-26 with `python planted_area/scripts/run_h2.py --out planted_area/results/h2/rerun_26dec`; never rerun since
- **File** [`planted_area/results/h2/rerun_26dec/scenes.csv`](../planted_area/results/h2/rerun_26dec/scenes.csv): made 2026-12-26 with `python planted_area/scripts/run_h2.py --out planted_area/results/h2/rerun_26dec`; never rerun since
- **File** [`planted_area/results/h2/result.json`](../planted_area/results/h2/result.json): made 2026-12-16 with `python planted_area/scripts/run_h2.py`; rerun 2026-12-26: The whole test run again, radar and land map included (ESA's bucket can be reached now): every state's figures the same, digit for digit.
- **File** [`planted_area/results/h2/second_signals.csv`](../planted_area/results/h2/second_signals.csv): made 2026-12-26 with `python planted_area/scripts/second_signals.py --out planted_area/results/h2/second_signals.csv`; rerun 2026-12-26: Made twice that day: the same table.
- **File** [`planted_area/results/h2/second_signals.json`](../planted_area/results/h2/second_signals.json): made 2026-12-26 with `python planted_area/scripts/second_signals.py --out planted_area/results/h2/second_signals.csv`; rerun 2026-12-26: Made twice that day: the same table.
- **File** [`planted_area/results/h2/second_signals_images.csv`](../planted_area/results/h2/second_signals_images.csv): made 2026-12-26 with `python planted_area/scripts/second_signals.py --out planted_area/results/h2/second_signals.csv`; never rerun since
- **Source:** [Sentinel-1 terrain-corrected radar images, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-rtc), read 2026-12-26 (small clips around each place, read by script)
- **Source:** [Sentinel-2 L2A catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a), read 2026-12-26 (searched by script for scenes with 30% cloud or less)
- **Source:** [FAO Crop and Food Supply Assessment Mission report on Sudan, 2020 mission, Table 12](https://doi.org/10.4060/cb4159en), read 2026-12-23 (read by the project on that day; not reachable on 26 December)
- **Source:** [FAO Crop and Food Supply Assessment Mission report on Sudan, 2022 mission, Table 9](https://www.fao.org/3/cc5009en/cc5009en.pdf), read 2026-12-23 (read by the project on that day; not reachable on 26 December)
- **Source:** [ESA WorldCover 2020 land cover map](https://esa-worldcover.s3.eu-central-1.amazonaws.com/), read 2026-12-26 (read by script from ESA's own open bucket on Amazon's cloud)
- **Source:** [PERSIANN-CDR daily rainfall, NOAA](https://noaa-cdr-precip-persiann-pds.s3.amazonaws.com), read 2026-12-16 (10,227 daily files read by script)
- **Source:** [CMORPH-CDR daily rainfall, NOAA](https://noaa-cdr-precip-cmorph-pds.s3.amazonaws.com), read 2026-12-16 (10,227 daily files read by script)
- **Source:** [CHIRPS v3.0 monthly rainfall, Climate Hazards Center, UC Santa Barbara](https://data.chc.ucsb.edu/products/CHIRPS/v3.0/monthly/global/netcdf/by_year/), read 2026-12-26 (28 yearly files, 1998 to 2025, read by script)
- **Second, separate check:** yes. A camera, Sentinel-2, on the same squares: greenness on fields and on the land around them moved the same way in 9 of 10. That backs the main point, with the rule written first. It does not back the reading that the signal follows the weather: total rain matched the radar's direction in 5, 7 and 2 of 10 in three rain records, where 8 was needed. That reading is now in doubt.
- **What else would give this number?** The signal could follow something that affects all land, not crops. **Open.** It does: nearby grass, shrub and bare ground moved with the fields in all 10. That is the finding.
- **Still uncertain:** Seven of ten is weak: coin flips do that well 17% of the time, and a rule that knows only the year gets 9 of 10.
- **Still uncertain:** The check on nearby land was added after the first results were seen.
- **Still uncertain:** The land map misses many small fields, so some of the comparison land may have been sown.
- **Still uncertain:** What drives the signal is not known. We used to say the season's weather. Total rain does not bear that out, and the three rain records disagree with each other.
- **Still uncertain:** FAO reports harvested land, not planted land, and two of its reports differ for 2019.

### Two free rainfall records showed no sign of disagreeing more after armed groups took hold: disagreement rose in 3 of 5 areas, with a mean change of +0.000. The tests set in advance did not pass.

**A test that failed, reported as failed.** Checked 2026-12-26: All 20,454 daily files (17 GB) were read again and the tests run again: the table and the results came out the same, byte for byte. Then CHIRPS v3 was put in place of each record in turn.

- **Where we say it:** [climate](../site/views/climate.json) page, [climate_extremism/results/tests.md](../climate_extremism/results/tests.md)
- **3:** [`climate_extremism/results/tests.json`](../climate_extremism/results/tests.json), number of rows with `did_D` where did_D over 0
- **5:** [`climate_extremism/results/tests.json`](../climate_extremism/results/tests.json), number of rows with `did_D`
- **+0.000:** [`climate_extremism/results/tests.json`](../climate_extremism/results/tests.json), mean of `did_D`
- **five pairs:** [`climate_extremism/results/tests.json`](../climate_extremism/results/tests.json), number of rows with `did_D`
- **File** [`climate_extremism/results/area_years.csv`](../climate_extremism/results/area_years.csv): made 2026-12-16 with `climex rain; climex run`; rerun 2026-12-26: All of it run again from freshly downloaded files (20,454 daily rainfall files, 17 GB, and 27 gauge files): the same, byte for byte.
- **File** [`climate_extremism/results/rain_files.csv`](../climate_extremism/results/rain_files.csv): made 2026-12-26 with `python climate_extremism/scripts/rain_file_list.py`; never rerun since
- **File** [`climate_extremism/results/rain_files_list.csv.gz`](../climate_extremism/results/rain_files_list.csv.gz): made 2026-12-26 with `python climate_extremism/scripts/rain_file_list.py`; never rerun since
- **File** [`climate_extremism/results/tests.json`](../climate_extremism/results/tests.json): made 2026-12-16 with `climex run`; rerun 2026-12-26: Run again from the freshly made table: the same, byte for byte.
- **File** [`climate_extremism/results/third_record.csv`](../climate_extremism/results/third_record.csv): made 2026-12-26 with `climex rain; python climate_extremism/scripts/third_record.py`; never rerun since
- **File** [`climate_extremism/results/third_record.json`](../climate_extremism/results/third_record.json): made 2026-12-26 with `climex rain; python climate_extremism/scripts/third_record.py`; never rerun since
- **Source:** [PERSIANN-CDR daily rainfall, NOAA](https://noaa-cdr-precip-persiann-pds.s3.amazonaws.com), read 2026-12-16 (10,227 daily files read by script)
- **Source:** [CMORPH-CDR daily rainfall, NOAA](https://noaa-cdr-precip-cmorph-pds.s3.amazonaws.com), read 2026-12-16 (10,227 daily files read by script)
- **Source:** [CHIRPS v3.0 monthly rainfall, Climate Hazards Center, UC Santa Barbara](https://data.chc.ucsb.edu/products/CHIRPS/v3.0/monthly/global/netcdf/by_year/), read 2026-12-26 (28 yearly files, 1998 to 2025, read by script)
- **Second, separate check:** yes. A third record, CHIRPS v3 from UC Santa Barbara, was set against each of the two with the same test, with the rule for agreement written first. Neither pair passed: mean change +0.008 against PERSIANN (up in 4 of 5) and +0.018 against CMORPH (up in 3 of 5), and both 95% ranges hold zero. All three lean on rain gauges, some of them shared, so none can see them all getting worse together.
- **What else would give this number?** The test could be too small to see a rise. **Open.** A rise of about a seventh would have been missed four times in ten.
- **Still uncertain:** Five pairs are few, and three share one comparison area. A rise of about a seventh would have been missed four times in ten.
- **Still uncertain:** All three records are corrected with rain gauges. If the same gauges vanish from all of them, this test can't see it.

### In central and northern Mali, the open rain-gauge record fell from about 165 gauge-days a season before 2012 to about 38 after. Five of the area's six stations stopped.

**Corrected.** Checked 2026-12-26: I read every Mali station from NOAA's archive again and counted the days with my own code: 165.1 and 37.8. The front page said most of Mali's open gauges went silent. That is wrong: it is five of six in the centre and north, and 5 of 18 in the country. Then the same area was counted in GSOD and in the CHIRPS v3 station lists. The stations stopped sending every kind of weather report, not only rain.

- **Where we say it:** [climate](../site/views/climate.json) page, [climate_extremism/README.md](../climate_extremism/README.md), [climate_extremism/results/tests.md](../climate_extremism/results/tests.md)
- **165:** [`climate_extremism/results/area_years.csv`](../climate_extremism/results/area_years.csv), mean of `station_days` where area mali_north_centre, season_year at most 2011
- **38:** [`climate_extremism/results/area_years.csv`](../climate_extremism/results/area_years.csv), mean of `station_days` where area mali_north_centre, season_year at least 2013
- **six:** [`climate_extremism/results/area_years.csv`](../climate_extremism/results/area_years.csv), `stations` where area mali_north_centre, season_year 2011
- **five:** from [GHCN-Daily rain gauge records, NOAA NCEI](https://noaa-ghcn-pds.s3.amazonaws.com)
- **7:** [`climate_extremism/results/gauges_other_archives.csv`](../climate_extremism/results/gauges_other_archives.csv), `stations` where area Central and northern Mali, archive CHIRPS v3, used, season_year 2011
- **2:** [`climate_extremism/results/gauges_other_archives.csv`](../climate_extremism/results/gauges_other_archives.csv), `stations` where area Central and northern Mali, archive CHIRPS v3, used, season_year 2012
- **File** [`climate_extremism/results/area_years.csv`](../climate_extremism/results/area_years.csv): made 2026-12-16 with `climex rain; climex run`; rerun 2026-12-26: All of it run again from freshly downloaded files (20,454 daily rainfall files, 17 GB, and 27 gauge files): the same, byte for byte.
- **File** [`climate_extremism/results/gauges_other_archives.csv`](../climate_extremism/results/gauges_other_archives.csv): made 2026-12-26 with `python climate_extremism/scripts/gauges_other_archives.py`; never rerun since
- **Source:** [GHCN-Daily rain gauge records, NOAA NCEI](https://noaa-ghcn-pds.s3.amazonaws.com), read 2026-12-26 (all 18 Mali stations with rain reports since 1998 read by script)
- **Source:** [Global Summary of the Day, NOAA](https://noaa-gsod-pds.s3.amazonaws.com/), read 2026-12-26 (every station file in Mali's number block, 1998 to 2025, read by script)
- **Source:** [CHIRPS v3.0 lists of the rain gauges used and of the public gauge readings, Climate Hazards Center, UC Santa Barbara](https://data.chc.ucsb.edu/products/CHIRPS/v3.0/diagnostics/), read 2026-12-26 (224 monthly files, June to September of 1998 to 2025, read by script)
- **Second, separate check:** yes. The gauge collection behind CHIRPS v3, which UC Santa Barbara builds from many sources, shows the same drop: 7 gauges used in the area in 2011, 2 in 2012 and 1 from 2020. The rule for agreement was written first. NOAA's other daily archive (GSOD) shows it too, but nearly all of these GHCN-Daily readings (2,640 of 2,854) were taken from GSOD, so that is not a separate check. All of these depend on what Mali's weather service sends out.
- **What else would give this number?** The gauges could still be running, with their readings kept elsewhere. **Partly.** The collection behind another rain record shows the same drop. Mali's weather service may hold readings it never sent out.
- **Still uncertain:** It rests on six stations.
- **Still uncertain:** Nobody has confirmed why they stopped. The timing fits the armed takeover, but nothing here shows the cause.
- **Still uncertain:** Mali's weather service may hold readings it never sent out. No open archive would show them.
- **Still uncertain:** It is not all of Mali: 13 of the country's 18 stations kept reporting rain after 2012.

### Adding all flown land together, 7% to 15% could be judged in the 36 crisis countries in each quarter, against 84% to 93% in the EU, Norway and Iceland.

**Holds.** Checked 2026-12-26: All 35 days were downloaded again and counted by a separate program. The ledger rebuilt from those counts is the same, byte for byte, and a second rebuild with separate code matched all 2,904 rows. Every figure was then worked out from the ledger with separate code. The crisis list was checked against the June 2026 index: the same 36 countries and scores.

- **Where we say it:** [MANIFESTO.md](../MANIFESTO.md), [adsb_ledger/results/FINDINGS.md](../adsb_ledger/results/FINDINGS.md)
- **7%:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), min of `measurable_km2 / flown_km2`
- **15%:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), max of `measurable_km2 / flown_km2`
- **84%:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), min of `measurable_km2 / flown_km2`
- **93%:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), max of `measurable_km2 / flown_km2`
- **36:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), count_distinct of `iso3`
- **File** [`adsb_ledger/results/days.csv`](../adsb_ledger/results/days.csv): made 2026-12-26 with `cd adsb_ledger; scripts/run_sample.sh; scripts/run_gaps.sh; python scripts/day_record.py`; never rerun since
- **File** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv): made 2026-12-16 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/aggregate.py`; rerun 2026-12-26: all 35 days downloaded again and counted by a separate program; the ledger rebuilt from them is the same, byte for byte
- **File** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv): made 2026-12-26 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/second_network.py EXPOSURE_FOLDER`; never rerun since
- **File** [`adsb_ledger/results/tests.md`](../adsb_ledger/results/tests.md): made 2026-12-16 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/aggregate.py`; rerun 2026-12-26: every number in it worked out again from ledger.csv with separate code: the same
- **Source:** [adsb.lol daily flight-tracking archive (Open Database License)](https://github.com/adsblol/globe_history_2026), read 2026-12-26 (all 35 sample days downloaded from the archive's release pages by script (the same address with _2024 and _2025 for earlier years))
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Source:** [INFORM Severity Index, June 2026](https://drmkc.jrc.ec.europa.eu/inform-index/Portals/0/InfoRM/Severity/2026/INFORM%20Severity%20Index%20June%202026%20-%20All%20Countires.pdf), read 2026-12-26 (the June 2026 list of all countries, read through a web fetch tool (a stored copy): 18 Very High and 18 High, the same 36 as our list)
- **Source:** [OpenSky Network, seconds of flight heard per small square on every day of 2025 (GET-25 dataset by Eugene Pik, CC BY 4.0)](https://zenodo.org/records/19557474), read 2026-12-26 (the 12 exposure_grids_2025_MM.zip files downloaded by script; their checksums match the ones Zenodo lists)
- **Second, separate check:** yes. OpenSky, a second network with its own receivers, was asked the same question for the same 12 days of 2025. Added together, OpenSky heard enough planes over 18% to 21% of flown land in the crisis countries in each quarter, and 91% to 92% in Europe. Its rule is looser (it can't check that half of all flights were heard); by that looser rule adsb.lol gives 15% to 17% and 91%.
- **Still uncertain:** Each quarter adds up a different set of countries (15 to 35 of them), so the range is weaker evidence than the middle value.

### A test written down first, that at least 90% of flown land could be judged in every Copernicus country in every quarter, failed: 66 of 345 country-quarters fell short, with Finland and Sweden short in all 12 quarters.

**A test that failed, reported as failed.** Checked 2026-12-26: Counted the shortfalls again with separate code: 66 of 345, Finland and Sweden 12 each, Norway and Iceland 9 each, Greece and Latvia 5 each.

- **Where we say it:** [adsb_ledger/results/FINDINGS.md](../adsb_ledger/results/FINDINGS.md)
- **66:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), number of rows with `share` where share under 0.9
- **345:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), number of rows with `share`
- **12:** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv), number of rows with `share` where share under 0.9
- **90%:** not worked out again: the pass mark written in adsb_ledger/README.md before any day was counted
- **File** [`adsb_ledger/results/days.csv`](../adsb_ledger/results/days.csv): made 2026-12-26 with `cd adsb_ledger; scripts/run_sample.sh; scripts/run_gaps.sh; python scripts/day_record.py`; never rerun since
- **File** [`adsb_ledger/results/ledger.csv`](../adsb_ledger/results/ledger.csv): made 2026-12-16 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/aggregate.py`; rerun 2026-12-26: all 35 days downloaded again and counted by a separate program; the ledger rebuilt from them is the same, byte for byte
- **File** [`adsb_ledger/results/second_network.csv`](../adsb_ledger/results/second_network.csv): made 2026-12-26 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/second_network.py EXPOSURE_FOLDER`; never rerun since
- **File** [`adsb_ledger/results/tests.md`](../adsb_ledger/results/tests.md): made 2026-12-16 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/aggregate.py`; rerun 2026-12-26: every number in it worked out again from ledger.csv with separate code: the same
- **Source:** [adsb.lol daily flight-tracking archive (Open Database License)](https://github.com/adsblol/globe_history_2026), read 2026-12-26 (all 35 sample days downloaded from the archive's release pages by script (the same address with _2024 and _2025 for earlier years))
- **Source:** [OpenSky Network, seconds of flight heard per small square on every day of 2025 (GET-25 dataset by Eugene Pik, CC BY 4.0)](https://zenodo.org/records/19557474), read 2026-12-26 (the 12 exposure_grids_2025_MM.zip files downloaded by script; their checksums match the ones Zenodo lists)
- **Second, separate check:** yes. OpenSky, a second network with its own receivers, was asked the same question for the same 12 days of 2025. By the simpler rule, Finland, Sweden, Norway and Iceland were below 90% in all four quarters on both networks, and 19 of 116 European country-quarters fell short on each. The other two years were not tested.
- **Still uncertain:** The heading says Europe's thin spot is the Arctic. Greece and Latvia also fell short, in 5 quarters each.
- **Still uncertain:** Why Malta went from nothing to everything is a guess (a new receiver).

### A test written down first, that jamming makes open flight tracking hear at least 2 points less of the traffic in the typical map square, failed: across 284 squares the middle difference was zero, 142 squares were lower and 108 higher.

**A test that failed, reported as failed.** Checked 2026-12-26: All 35 days were downloaded again and counted by a separate program. The report rebuilt from them is the same, byte for byte. The test was then worked out with separate code, on these counts and on the first run's public counts: same verdict both times.

- **Where we say it:** [adsb_ledger/results/FINDINGS.md](../adsb_ledger/results/FINDINGS.md)
- **2 points:** not worked out again: the pass mark written in adsb_ledger/README.md before any comparison
- **284, 142, 108:** not worked out again: printed by adsb_ledger/scripts/self_blinding.py in its report. Worked out again on 26 Dec 2026 with separate code: the same three counts (tests_recount.csv)
- **File** [`adsb_ledger/results/days.csv`](../adsb_ledger/results/days.csv): made 2026-12-26 with `cd adsb_ledger; scripts/run_sample.sh; scripts/run_gaps.sh; python scripts/day_record.py`; never rerun since
- **File** [`adsb_ledger/results/self_blinding.md`](../adsb_ledger/results/self_blinding.md): made 2026-12-17 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/self_blinding.py`; rerun 2026-12-26: rebuilt from all 35 days downloaded again: the same, byte for byte
- **File** [`adsb_ledger/results/tests_recount.csv`](../adsb_ledger/results/tests_recount.csv): made 2026-12-26 with `cd adsb_ledger; python scripts/recount_tests.py --squares cache/squares.csv --cells CELLS_FOLDER --gaps GAPS_FOLDER --name NAME`; never rerun since
- **Source:** [adsb.lol daily flight-tracking archive (Open Database License)](https://github.com/adsblol/globe_history_2026), read 2026-12-26 (all 35 sample days downloaded from the archive's release pages by script (the same address with _2024 and _2025 for earlier years))
- **Second, separate check:** none; one method only. Worked out again with separate code. Same archive.
- **Still uncertain:** The test could not see days when jamming removed nearly all positions, because a day needed 200 positions to count. So it cannot rule out blindness where jamming is worst.
- **Still uncertain:** The small p value overstates the evidence, because neighbouring squares share planes and days.
- **Still uncertain:** Losses inside the regions the air safety agency names were only described, not tested.

### A second test written down first, judging each day from the eight squares around it, also failed: across 293 squares the middle difference was zero, 138 were lower, p 0.94.

**A test that failed, reported as failed.** Checked 2026-12-26: All 35 days were downloaded again and counted by a separate program. The report rebuilt from them is the same, byte for byte. The test was then worked out with separate code, on these counts and on the first run's public counts: same verdict both times.

- **Where we say it:** [adsb_ledger/results/FINDINGS.md](../adsb_ledger/results/FINDINGS.md)
- **293, 138, 0.94:** not worked out again: printed by adsb_ledger/scripts/self_blinding_ring.py in its report. Worked out again on 26 Dec 2026 with separate code: 293, 138 and p 0.94 (tests_recount.csv)
- **File** [`adsb_ledger/results/days.csv`](../adsb_ledger/results/days.csv): made 2026-12-26 with `cd adsb_ledger; scripts/run_sample.sh; scripts/run_gaps.sh; python scripts/day_record.py`; never rerun since
- **File** [`adsb_ledger/results/self_blinding_ring.md`](../adsb_ledger/results/self_blinding_ring.md): made 2026-12-17 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; python scripts/self_blinding_ring.py`; rerun 2026-12-26: rebuilt from all 35 days downloaded again: the same, byte for byte
- **File** [`adsb_ledger/results/tests_recount.csv`](../adsb_ledger/results/tests_recount.csv): made 2026-12-26 with `cd adsb_ledger; python scripts/recount_tests.py --squares cache/squares.csv --cells CELLS_FOLDER --gaps GAPS_FOLDER --name NAME`; never rerun since
- **Source:** [adsb.lol daily flight-tracking archive (Open Database License)](https://github.com/adsblol/globe_history_2026), read 2026-12-26 (all 35 sample days downloaded from the archive's release pages by script (the same address with _2024 and _2025 for earlier years))
- **Second, separate check:** none; one method only. Worked out again with separate code. Same archive.
- **Still uncertain:** Jamming usually covers more than one square, so days that silenced the square may have silenced its neighbours and still dropped out.

### A third test written down first, that planes at cruising height drop out at least twice as often on jammed days, failed: across 269 squares the middle rate was 1.05 times as high, with 139 squares higher.

**A test that failed, reported as failed.** Checked 2026-12-26: All 35 days were downloaded again and counted by a separate program. The report rebuilt from them is the same, byte for byte. The test was then worked out with separate code: same verdict. The rule that gaps over 60 seconds are rare was checked on 4,000 traces: 0.5% of intervals.

- **Where we say it:** [adsb_ledger/results/FINDINGS.md](../adsb_ledger/results/FINDINGS.md)
- **269, 1.05, 139:** not worked out again: printed by adsb_ledger/scripts/jamming_gaps.py in its report. Worked out again on 26 Dec 2026 with separate code: 269 squares, 139 higher, and a middle difference of 0.068 on the log scale, which is 1.05 times (tests_recount.csv)
- **File** [`adsb_ledger/results/days.csv`](../adsb_ledger/results/days.csv): made 2026-12-26 with `cd adsb_ledger; scripts/run_sample.sh; scripts/run_gaps.sh; python scripts/day_record.py`; never rerun since
- **File** [`adsb_ledger/results/jamming_gaps.md`](../adsb_ledger/results/jamming_gaps.md): made 2026-12-19 with `cd adsb_ledger; python scripts/country_squares.py cache/squares.csv; scripts/run_sample.sh; scripts/run_gaps.sh; python scripts/jamming_gaps.py`; rerun 2026-12-26: rebuilt from all 35 days downloaded again: the same, byte for byte
- **File** [`adsb_ledger/results/tests_recount.csv`](../adsb_ledger/results/tests_recount.csv): made 2026-12-26 with `cd adsb_ledger; python scripts/recount_tests.py --squares cache/squares.csv --cells CELLS_FOLDER --gaps GAPS_FOLDER --name NAME`; never rerun since
- **Source:** [adsb.lol daily flight-tracking archive (Open Database License)](https://github.com/adsblol/globe_history_2026), read 2026-12-26 (all 35 sample days downloaded from the archive's release pages by script (the same address with _2024 and _2025 for earlier years))
- **Second, separate check:** none; one method only. The gaps were counted by a second program and the test worked out with separate code. Same archive.
- **Still uncertain:** A receiver going offline that day also makes a gap, and the archive does not list receivers.
- **Still uncertain:** A quarter of squares did see at least twice the rate, more often where the air safety agency warns.

### While Planet held back images of Iran and the Gulf in March and April 2026, Europe's free archives over the same box did not drop: 1,439 radar images and 10,117 camera images, against 1,176 and 10,014 a year before, on all 61 days both years.

**Holds.** Checked 2026-12-26: Asked the live catalogue for the saved counts again with separate code. Every pair of images and days matched.

- **Where we say it:** [MANIFESTO.md](../MANIFESTO.md), [access_ledger/README.md](../access_ledger/README.md)
- **1,439, 10,117, 1,176, 10,014, 61:** not worked out again: asked of the live catalogue again on 26 Dec 2026 with separate code: the same. The saved file is a list of answers the checker cannot read as a table
- **File** [`access_ledger/results/middle_east_box_mar_apr_2025_2026.jsonl`](../access_ledger/results/middle_east_box_mar_apr_2025_2026.jsonl): made 2026-12-16 with `python access_ledger/scripts/stac_count.py COLLECTION W S E N START END [MAX_CLOUD] (box 44 25 63.5 39.8, March and April; each saved line holds its own settings)`; rerun 2026-12-26: all 4 counts asked again with separate code: the same images and days
- **File** [`access_ledger/results/ukraine_box_mar_2024_2025.jsonl`](../access_ledger/results/ukraine_box_mar_2024_2025.jsonl): made 2026-12-16 with `python access_ledger/scripts/stac_count.py COLLECTION W S E N START END [MAX_CLOUD] (box 22.1 44.4 40.2 52.4 and a control box, March 2024 and 2025; each saved line holds its own settings)`; rerun 2026-12-26: all 18 counts asked again with separate code: the same images and days
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-2 L2A catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a), read 2026-12-26 (searched by script for scenes with 30% cloud or less)
- **Source:** [Columbia Journalism Review, "Blind Spots", 11 May 2026](https://cjr.org/feature/blind-spots-satellite-osint-open-source-middle-east-iran-blackout-planet-labs-vantor-maxar.php), read 2026-12-26 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** none; one method only. Two programs, one catalogue.
- **Still uncertain:** More satellites were flying in 2026, so the rise says nothing about the hold.
- **Still uncertain:** These count images, not land covered, and free images are far less sharp.
- **Still uncertain:** About 3% of the camera images are listed twice, in both years.

### A list of 36 published tests of how often a rescue search misses someone, each with its source.

**Corrected.** Checked 2026-12-27: Every source but one (row 23) was opened at least twice, by two readers.

- **Where we say it:** [README.md](../README.md)
- **36:** [`rescue_ledger/data/entries.csv`](../rescue_ledger/data/entries.csv), number of rows with `id`
- **File** [`rescue_ledger/data/entries.csv`](../rescue_ledger/data/entries.csv): made 2026-12-27 with `written by hand from the sources in each row; then python rescue_ledger/scripts/rescue_tool.py check and render`; rerun 2026-12-27: check and render --check pass on 36 rows, after two reviews
- **Source:** [US Coast Guard R&D Center, CG-D-02-06, searches by plane and helicopter](https://apps.dtic.mil/sti/pdfs/ADA454774.pdf), read 2026-12-27 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Marine Business News, MARSS and ISO 21195 phase 3, February 2026](https://www.marinebusinessnews.com.au/2026/02/marss-successfully-completes-iso-21195-phase-3-testing-for-mobtronic-man-overboard-detection-system/), read 2026-12-27 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Nilsen and others, SAVIOUR 2024 drone and helicopter search trial, 2026](https://internationaljournalofdisasterriskmanagement.com/index.php/Vol1/article/view/234), read 2026-12-27 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. A separate reviewer compared 30 of the first 31 rows with their sources, and another looked for missing tests. They led to 5 new rows and about 20 corrections, listed in rescue_ledger/VALIDATION.md.
- **Still uncertain:** Most pages were read through a tool that answers questions about a page and stops partway through long reports.
- **Still uncertain:** The list is what we found, mostly in English, not everything there is.
- **Still uncertain:** Five rows rest on what a maker says about its own product.

### Of the 13 listed tests of a camera or software looking for someone already in the water, 1 gives a wave height and 2 knew the true position without relying on the picture. Neither of those 2 says how often the person was missed.

**Corrected.** Checked 2026-12-27: Counted from the ledger by rescue_tool.py, and the source of each of the 13 rows was opened.

- **Where we say it:** [rescue_ledger/README.md](../rescue_ledger/README.md)
- **13:** [`rescue_ledger/data/entries.csv`](../rescue_ledger/data/entries.csv), number of rows with `id` where setting sea or lake or mixed, searcher camera and people or software or software and people, target_kind person in water or person on land and in water
- **1:** [`rescue_ledger/data/entries.csv`](../rescue_ledger/data/entries.csv), number of rows with `id` where setting sea or lake or mixed, searcher camera and people or software or software and people, target_kind person in water or person on land and in water, waves 1.25 to 2.5 m. the other rows say 'not stated' or 'not read'
- **2:** [`rescue_ledger/data/entries.csv`](../rescue_ledger/data/entries.csv), number of rows with `id` where setting sea or lake or mixed, searcher camera and people or software or software and people, target_kind person in water or person on land and in water, truth known
- **File** [`rescue_ledger/data/entries.csv`](../rescue_ledger/data/entries.csv): made 2026-12-27 with `written by hand from the sources in each row; then python rescue_ledger/scripts/rescue_tool.py check and render`; rerun 2026-12-27: check and render --check pass on 36 rows, after two reviews
- **Source:** [Angelis and Boukas, autonomous aerial man-overboard search, arXiv 2612.28444, 17 December 2026](https://arxiv.org/html/2612.28444v1), read 2026-12-27 (read in a browser)
- **Source:** [Medic and others, thermal drones in maritime search and rescue, Drones 2024](https://www.mdpi.com/2504-446X/8/3/76), read 2026-12-27 (read through a web fetch tool, which may give a stored copy)
- **Source:** [Hover and others, an infrared camera as a Coast Guard search sensor, OCEANS 82](https://ieeexplore.ieee.org/document/1151782/), read 2026-12-27 (abstract read in a browser; the full text is paid and was not read)
- **Source:** [Unmanned Systems Technology, ViDAR demonstration to the US Coast Guard, 3 October 2016](https://www.unmannedsystemstechnology.com/2016/10/sentient-demonstrates-uas-mounted-vidar-to-us-coast-guard/), read 2026-12-27 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. A separate reviewer was asked to find a test that breaks this claim. The first wording failed: the reviewer found one test at night with waves given (row 18) and one from 1982 whose results we could not read (row 8). The claim was rewritten.
- **Still uncertain:** The 1982 US Coast Guard test may give waves, true positions and misses. Only its abstract was read.
- **Still uncertain:** Some fields are 'not read' and not 'not stated', so a full copy of a paper could change a count.
- **Still uncertain:** Makers, navies and coast guards may hold results they have not published.

### All 7 listed tests of human eyes over water, run by the US Coast Guard between 1978 and 2005, give the wave height and publish the misses.

**Holds.** Checked 2026-12-27: The wave range and the kind of result were read in each report.

- **Where we say it:** [rescue_ledger/README.md](../rescue_ledger/README.md)
- **7:** [`rescue_ledger/data/entries.csv`](../rescue_ledger/data/entries.csv), number of rows with `id` where setting sea or lake or mixed, searcher eyes or night goggles, misses counted or by distance
- **File** [`rescue_ledger/data/entries.csv`](../rescue_ledger/data/entries.csv): made 2026-12-27 with `written by hand from the sources in each row; then python rescue_ledger/scripts/rescue_tool.py check and render`; rerun 2026-12-27: check and render --check pass on 36 rows, after two reviews
- **Source:** [US Coast Guard R&D Center, CG-D-24-80, visual detection of boats and rafts](https://apps.dtic.mil/sti/pdfs/ADA083565.pdf), read 2026-12-27 (read through a web fetch tool, which may give a stored copy)
- **Source:** [US Coast Guard R&D Center, CG-D-14-90, night vision goggles](https://apps.dtic.mil/sti/tr/pdf/ADA229392.pdf), read 2026-12-27 (read through a web fetch tool, which may give a stored copy)
- **Source:** [US Coast Guard R&D Center, CG-D-02-06, searches by plane and helicopter](https://apps.dtic.mil/sti/pdfs/ADA454774.pdf), read 2026-12-27 (read through a web fetch tool, which may give a stored copy)
- **Second, separate check:** yes. A separate reviewer opened all 7 reports. One wave range was too narrow and was corrected.
- **Still uncertain:** The ends of the long reports were not read.
- **Still uncertain:** Two of the reports share some of the same data, so the tests are not fully separate.
- **Still uncertain:** Rows 1 and 3 used boats and rafts, not people.

### In Ukraine the median wait for a free radar image was 2 days, and in Sudan the median wait for a free photo with 30% cloud or less was 2 days, from 2022 to 2025.

**Holds.** Checked 2026-12-26: Measured the waits again with new code: 21,825 Ukraine events for radar and 1,422 Sudan events for photos. The whole command was also run again for all four countries, and gave the same table.

- **Where we say it:** [first-image](../site/views/first-image.json) page, [gapwatch/ledger/latency/README.md](../gapwatch/ledger/latency/README.md)
- **2 days, radar, Ukraine:** [`gapwatch/ledger/latency/tests.json`](../gapwatch/ledger/latency/tests.json), `median`
- **2 days, photo, Sudan:** [`gapwatch/ledger/latency/tests.json`](../gapwatch/ledger/latency/tests.json), `median`
- **2 in the new count, Ukraine:** [`gapwatch/ledger/latency/recount.csv`](../gapwatch/ledger/latency/recount.csv), `median_days` where country Ukraine, sensor radar, period 2022 to 2025
- **2 in the new count, Sudan photos:** [`gapwatch/ledger/latency/recount.csv`](../gapwatch/ledger/latency/recount.csv), `median_days` where country Sudan, sensor photo, 30% cloud or less, period 2022 to 2025
- **30% cloud:** not worked out again: this is the setting chosen before the count, not a result; it is in the plan and in the script
- **File** [`gapwatch/docs/preregistration_latency.md`](../gapwatch/docs/preregistration_latency.md): made 2026-12-19 with `written by hand before any event was matched to an image`; never rerun since
- **File** [`gapwatch/ledger/latency/recount.csv`](../gapwatch/ledger/latency/recount.csv): made 2026-12-26 with `python tools/recount.py wait --events GEDEvent_v26_1.csv --cache local/recount`; never rerun since
- **File** [`gapwatch/ledger/latency/tests.json`](../gapwatch/ledger/latency/tests.json): made 2026-12-19 with `written by the same latency.py command`; rerun 2026-12-26: Run again whole, with the pictures searched fresh. Every number came out the same. Only the time of the run differs.
- **Source:** [UCDP Georeferenced Event Dataset, version 26.1](https://ucdp.uu.se/downloads/ged/ged261-csv.zip), read 2026-12-26 (file GEDEvent_v26_1.csv, downloaded from UCDP on 23 December 2026 and counted again today; SHA-256 61c3bf0a86374778343ba30c28a18b1fe739e2c33a76055504427eded4f8be27)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-2 L2A catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a), read 2026-12-26 (searched by script for scenes with 30% cloud or less)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** none; one method only. No separate method. Every Ukraine event for radar, and every Sudan event for photos, was measured again with new code. Both counts use Microsoft's copy of the archive and UCDP's list, so a mistake in either would be in both.
- **What else would give this number?** The photo could be cloudy over the place itself. **Open.** The cloud figure is for the whole picture, so this can't be ruled out.
- **A share of what?** pictures: 30% is the cloud limit. Left out: photos with more cloud than that.
- **Still uncertain:** Cloud-free means 30% cloud or less over the whole picture. The place itself may still be under cloud.
- **Still uncertain:** Ukraine's wait for photos (6 days) was run again with the first code only, not with the new code.

### Sentinel-1B stopped working on 23 December 2021 and Sentinel-1C's data opened on 26 March 2025. The four long dark spells start and end with those dates.

**Corrected.** Checked 2026-12-26: Opened ESA's pages on the end of Sentinel-1B and the opening of Sentinel-1C and its May 2022 slides, and counted images by satellite in the live archive.

- **Where we say it:** [radar-crisis](../site/views/radar-crisis.json) page, [gapwatch/ledger/README.md](../gapwatch/ledger/README.md)
- **Sentinel-1B stopped on 23 December 2021:** from [ESA, Mission ends for Copernicus Sentinel-1B satellite, 3 August 2022](https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Mission_ends_for_Copernicus_Sentinel-1B_satellite)
- **Sentinel-1C opened on 26 March 2025:** from [Copernicus, Sentinel-1C user data opening](https://sentinels.copernicus.eu/-/sentinel-1c-user-data-opening)
- **four spells that end in 2025 Q1:** [`gapwatch/ledger/spells.csv`](../gapwatch/ledger/spells.csv), number of rows with `name` where from 2022 Q1, to 2025 Q1
- **File** [`gapwatch/ledger/spells.csv`](../gapwatch/ledger/spells.csv): made 2026-12-16 with `written by the same gapwatch ledger command`; rerun 2026-12-26: Same seven countries: the same seven spells
- **File** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv): made 2026-12-26 with `python tools/recount.py cities --places ne_10m_populated_places.geojson`; never rerun since
- **Source:** [ESA, Mission ends for Copernicus Sentinel-1B satellite, 3 August 2022](https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-1/Mission_ends_for_Copernicus_Sentinel-1B_satellite), read 2026-12-26 (web page opened through a page reader (a copy stored the day before))
- **Source:** [Copernicus, Sentinel-1C user data opening](https://sentinels.copernicus.eu/-/sentinel-1c-user-data-opening), read 2026-12-26 (web page opened; it says data opens from 26 March)
- **Source:** [ESA, Sentinel-1 mission status slides, Living Planet Symposium, 25 May 2022](https://earth.esa.int/living-planet-symposium-2022-presentations/25.05.Wednesday/Bangkok/1330-1510/01_Potin.pdf), read 2026-12-26 (slides opened through a page reader: slides 4, 7, 8 and 9)
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Second, separate check:** yes. ESA's pages give the dates. The archive shows the cause: every 2021 image of Khartoum, Wad Madani, El Obeid, El Fasher and Sabha came from Sentinel-1B, and every 2025 one came from Sentinel-1C.
- **What else would give this number?** The failure could match the dates by chance, with ESA's choices as the real cause. **Partly.** Every 2021 image of five Sudanese cities came from the satellite that failed. Why the other one was not sent there is not known; ESA has not been asked.
- **Still uncertain:** The failure explains why the images stopped. It does not explain why ESA did not turn Sentinel-1A to these places for three years. ESA's slides name Europe, earthquake zones, volcanoes and Antarctica as priorities, and do not mention Sudan. We have not asked ESA.
- **Still uncertain:** An earlier version said Sentinel-1A never had central Sudan on its plan. That was wrong: it imaged these cities in 2016.

### The first free radar image of Khartoum after the war began was taken on 6 April 2025 by Sentinel-1C.

**Holds.** Checked 2026-12-26: Searched the live archive over Khartoum: two frames from one pass on 6 April 2025, then 18 April.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md)
- **6 April 2025:** not worked out again: it is a date, which this check can't compare; the column first_image_since_war_began of the saved file says 2025-04-06
- **33 images in 2025, all from Sentinel-1C:** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv), `images_1c` where city Khartoum, year 2025
- **File** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv): made 2026-12-26 with `python tools/recount.py cities --places ne_10m_populated_places.geojson`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Copernicus, Sentinel-1C user data opening](https://sentinels.copernicus.eu/-/sentinel-1c-user-data-opening), read 2026-12-26 (web page opened; it says data opens from 26 March)
- **Second, separate check:** none; one method only. None. NASA's copy gave a different day, 18 April 2025, but that search was read by hand on 16 December 2026 and never saved. We looked in every run log, committed file and earlier version, and nothing holds it. So the 18 April date should not be used. The 6 April date rests on a saved count from Microsoft's copy.
- **Still uncertain:** One copy of the archive only. NASA's copy can't be reached from here, and ESA's own catalogue was not checked.
- **Still uncertain:** A date read by hand from NASA's copy was 12 days later, 18 April 2025. Before the war's second anniversary is true in Microsoft's copy only.

### In the last quarter of 2024, 70% of Libya's land was dark to free radar. Sabha got 52 images in 2021, all from Sentinel-1B, and 0 from 2022 to 2024.

**Corrected.** Checked 2026-12-26: Read both saved tables and searched the live archive over Sabha, Tripoli and Benghazi. The old text said none of Libya was dark in 2025; 70% still was in the first quarter.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md)
- **70%:** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv), `share_below_minimum` where iso3 LBY, year 2024, quarter 4
- **70% in NASA's copy:** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv), `share_below_minimum` where iso3 LBY, year 2024, quarter 4
- **52:** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv), `images_1b` where city Sabha, year 2021
- **0:** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv), sum of `images` where city Sabha, year 2022 or 2023 or 2024
- **File** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv): made 2026-12-19 with `gapwatch ledger --watchlist gapwatch/data/watchlist.csv --from-year 2019 --local gapwatch/local --out gapwatch/ledger`; rerun 2026-12-26: Seven countries with a dark spell (Sudan, Chad, Libya, South Sudan, Colombia, Central African Republic, Eritrea), 2019 to 2025, 196 country-quarters: every share, median and square count the same. The other 29 countries were not run again
- **File** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job ledger (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437463372/gapwatch-ledger-50437463372 --out gapwatch/ledger/second_archive/crisis.csv`; never rerun since
- **File** [`sudan_radar/results/recount/city_images.csv`](../sudan_radar/results/recount/city_images.csv): made 2026-12-26 with `python tools/recount.py cities --places ne_10m_populated_places.geojson`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** yes. NASA's copy gives the same 70% for the country.
- **Still uncertain:** The files say how much of Libya was dark, not that it was the south. That comes from the towns: Sabha got nothing, while Tripoli and Benghazi kept their images (searched today, not saved).
- **Still uncertain:** NASA's count for Sabha itself was read by hand and not saved.

### For three years, about 82% of Sudan, 70% of Libya, 46% of Chad and 30% of South Sudan was dark to free radar.

**Corrected.** Checked 2026-12-26: Listed all 13 quarters for the four countries from both saved tables, and ran the ledger command again for them.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md)
- **82%, Sudan, 2024 Q2:** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv), `share_below_minimum` where iso3 SDN, year 2024, quarter 2
- **70%, Libya, 2024 Q2:** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv), `share_below_minimum` where iso3 LBY, year 2024, quarter 2
- **46%, Chad, 2024 Q2:** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv), `share_below_minimum` where iso3 TCD, year 2024, quarter 2
- **30%, South Sudan, 2024 Q1:** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv), `share_below_minimum` where iso3 SSD, year 2024, quarter 1
- **30%, South Sudan's worst quarter in NASA's copy:** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv), max of `share_below_minimum` where iso3 SSD
- **File** [`gapwatch/ledger/ledger.csv`](../gapwatch/ledger/ledger.csv): made 2026-12-19 with `gapwatch ledger --watchlist gapwatch/data/watchlist.csv --from-year 2019 --local gapwatch/local --out gapwatch/ledger`; rerun 2026-12-26: Seven countries with a dark spell (Sudan, Chad, Libya, South Sudan, Colombia, Central African Republic, Eritrea), 2019 to 2025, 196 country-quarters: every share, median and square count the same. The other 29 countries were not run again
- **File** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job ledger (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437463372/gapwatch-ledger-50437463372 --out gapwatch/ledger/second_archive/crisis.csv`; never rerun since
- **File** [`gapwatch/ledger/spells.csv`](../gapwatch/ledger/spells.csv): made 2026-12-16 with `written by the same gapwatch ledger command`; rerun 2026-12-26: Same seven countries: the same seven spells
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** yes. NASA's copy gives the same shares within 2 points in every one of the 13 quarters, except one for South Sudan (40% against 30%).
- **Still uncertain:** The heading used to say a third or more for all four. South Sudan was about 30%, so that was wrong.
- **Still uncertain:** The first quarter of 2022 was darker in Sudan and Chad, likely because the plan for the one satellite was still changing.

### In the first half of 2016, with one satellite, 22% of Sudan got no radar image in an average quarter. In 2023, also with one satellite, 82% got none.

**Holds.** Checked 2026-12-26: Counted both quarters of 2016 and all of 2023 over Sudan in the live archive with new code, and read NASA's saved table for 2023.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md)
- **22%:** [`gapwatch/ledger/world/one_satellite.csv`](../gapwatch/ledger/world/one_satellite.csv), `none_one_2016h1` where iso3 SDN
- **82%:** [`gapwatch/ledger/world/one_satellite.csv`](../gapwatch/ledger/world/one_satellite.csv), `none_one_2023` where iso3 SDN
- **0% in the first quarter of 2016, in the new count:** [`sudan_radar/results/recount/land_without_image.csv`](../sudan_radar/results/recount/land_without_image.csv), `share_with_no_image` where area Sudan, period 2016 Q1
- **44% in the second quarter of 2016, in the new count:** [`sudan_radar/results/recount/land_without_image.csv`](../sudan_radar/results/recount/land_without_image.csv), `share_with_no_image` where area Sudan, period 2016 Q2
- **File** [`gapwatch/ledger/second_archive/crisis.csv`](../gapwatch/ledger/second_archive/crisis.csv): made 2026-12-19 with `GitHub workflow gapwatch.yml, job ledger (gapwatch ledger --archive asf --from-year 2019), then job ledger-print, then: python gapwatch/scripts/second_archive.py save job.log --table 50437463372/gapwatch-ledger-50437463372 --out gapwatch/ledger/second_archive/crisis.csv`; never rerun since
- **File** [`gapwatch/ledger/world/one_satellite.csv`](../gapwatch/ledger/world/one_satellite.csv): made 2026-12-23 with `python gapwatch/scripts/one_satellite.py --early local/early2016/*/ledger.csv --later gapwatch/ledger/world/ledger.csv gapwatch/ledger/ledger.csv --outlines local/ne_110m_admin_0_countries.geojson --out gapwatch/ledger/world/one_satellite.csv`; never rerun since
- **File** [`sudan_radar/results/recount/land_without_image.csv`](../sudan_radar/results/recount/land_without_image.csv): made 2026-12-26 with `python tools/recount.py land --countries ne_110m_admin_0_countries.geojson --states ne_10m_admin_1_states_provinces.geojson`; never rerun since
- **Source:** [Sentinel-1 GRD catalogue, Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/sentinel-1-grd), read 2026-12-19 (every search from 2019 on, by script, through the catalogue's public search address)
- **Source:** [Sentinel-1 catalogue, NASA's Alaska Satellite Facility](https://search.asf.alaska.edu/), read 2026-12-19 (every search from 2019 on, by script, on GitHub's machines)
- **Source:** [ESA, Sentinel-1 slides, FRINGE 2023](https://fringe.esa.int/iframe-agenda/files/presentation-531.pdf), read 2026-12-16 (slides read for the access ledger, which quotes slide 8; the page could not be opened again on 26 December 2026)
- **Source:** [Natural Earth country outlines, release v5.1.2](https://www.naturalearthdata.com/), read 2026-12-26 (downloaded from the project's own GitHub copy. All four files are byte for byte the ones in release v5.1.2; the code now asks for that release and checks each file's fingerprint)
- **Second, separate check:** none; one method only. For 2023, NASA's copy also gives 82% in every quarter. For 2016 there is only Microsoft's copy, counted twice with separate code.
- **Still uncertain:** The average hides a change. All of Sudan was imaged in the first quarter of 2016 and only 56% in the second, so the 2016 record was already uneven.
- **Still uncertain:** Who chose the 2023 plan, and why Sudan was left out, is not known.
- **Still uncertain:** ESA's slides from 2023 could not be opened again today.

### We found nobody who had already counted the radar gap over Sudan's war.

**Corrected.** Checked 2026-12-26: Ran four web searches and opened the pages that mention the gap. Each notices it; none gives a count for Sudan.

- **Where we say it:** [EDITORIAL.md](../EDITORIAL.md)
- **noticed, not counted:** from [MERIP, Mapping destruction, interview with Jamon Van Den Hoek, February 2026](https://merip.org/2026/02/mapping-destruction-a-conversation-with-jamon-van-den-hoek-of-conflict-ecology/)
- **noticed, not counted:** from [CEOBS, The environmental costs of the war in Sudan, 21 May 2025](https://ceobs.org/?p=11498)
- **noticed, not counted:** from [Purdue University student poster on wartime Khartoum, 2026](https://docs.lib.purdue.edu/purduepolygradsymposium/2026fall/presentations/1)
- **Source:** [MERIP, Mapping destruction, interview with Jamon Van Den Hoek, February 2026](https://merip.org/2026/02/mapping-destruction-a-conversation-with-jamon-van-den-hoek-of-conflict-ecology/), read 2026-12-26 (web page opened; it mentions the gap and gives no count)
- **Source:** [CEOBS, The environmental costs of the war in Sudan, 21 May 2025](https://ceobs.org/?p=11498), read 2026-12-26 (web page opened; one sentence on missing Sentinel-1 data)
- **Source:** [Purdue University student poster on wartime Khartoum, 2026](https://docs.lib.purdue.edu/purduepolygradsymposium/2026fall/presentations/1), read 2026-12-26 (abstract page opened, not the poster)
- **Source:** [Copernicus Data Space forum, missing Sentinel-1 monthly mosaic coverage, February 2026](https://forum.dataspace.copernicus.eu/t/missing-sentinel-1-iw-monthly-mosaic-coverage-2022-2025/4688), read 2026-12-26 (thread opened; it does not name Sudan or count anything)
- **Second, separate check:** none; one method only. This is a claim about our own search. Someone may have counted it somewhere we did not look.
- **Still uncertain:** Four web searches today, plus the reading list of 17 December 2026. That is not a full review of the literature.
- **Still uncertain:** Others have measured the wider effect of losing Sentinel-1B on flood maps and on ports, so nobody has measured it was too broad and is corrected.
- **Still uncertain:** Only the abstract of the Purdue poster was read.
