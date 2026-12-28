# 6. Exercises

Ten exercises on real cases whose answers are already public. Write your answer down before you open [`answers.md`](answers.md). None of them asks you to look at violent footage or to find a person.

If you're an engineer, do 1, 2 and 3 first.

## Working with data

### 1. Was anyone looking?

**The claim:** "Radar pictures of Khartoum from 2023 and 2024 show no sign of damage."

Count the free radar images of Khartoum in those two years. Then count Kyiv, as a comparison. From the top of this repository:

```
python -m pip install -e ./common
python access_ledger/scripts/stac_count.py sentinel-1-grd WEST SOUTH EAST NORTH 2023-01-01 2024-12-31
```

Replace the four words with a small box around the city center, in degrees, about 0.02 wide. Any online map gives you a city's position. West and south are the smaller numbers.

- a. What does the claim really mean once you have the count?
- b. For Kyiv, `items` and `distinct_days` differ. Why? (Hint: the satellite's long strip of picture is cut into frames.) Which one would you print?

### 2. A share of what?

An early page here said that 1 to 6% of the world's war deaths from 2022 to 2025 happened where free radar was "dark". Dark here means fewer than three pictures in three months, not always none. The sums were right. Open [`gapwatch/ledger/conflict/unplaced.csv`](../gapwatch/ledger/conflict/unplaced.csv) and read the top of its [README](../gapwatch/ledger/conflict/README.md).

- a. What was wrong with the sentence?
- b. Rewrite it so that it's true.
- c. In 2024, 90% of Sudan's placed deaths were in the dark. Find 2023 and 2025 in the same README. What must a headline with "90%" also say?

### 3. The alarm that is usually wrong

NOAA's fire satellites flagged 23 of 41 villages that Yale researchers had confirmed burned. In the same weeks they flagged 1 of 135 other villages nearby, where no burning was known. A year later, in the same weeks, they flagged 6 of those 135 ([source](../sudan_radar/docs/fire_flags.md)).

- a. What share of burned villages did it catch? What share of the other villages did it flag, in each year?
- b. Suppose you check 10,000 villages and 1 in 100 was burned. How many flags will you get, and what share of them are real? Work it out with each year's rate.
- c. The 41 villages were partly **found** with fire satellites. Which way does that push your answer to (a)?

## Working with sources

### 4. The disturbed ground

After the killings at Srebrenica, Bosnia, in July 1995, investigators studied aerial photos of nearby Potočari. In one from 13 July there was "nothing special to notice". A second photo showed "areas of obvious disturbed soil" in the same place. Men had been reported taken behind that building.

- a. List at least three explanations.
- b. What would you do before writing "mass grave"?

Then read the answer. It is from sworn testimony.

### 5. Grade it

Give each a letter for the source and a number for the claim, using the [scale](https://en.wikipedia.org/wiki/Admiralty_code). Write one line on why.

- a. The European Space Agency says one of its own satellites failed on 23 December 2021.
- b. An account opened last week posts a video it says shows shelling today. Nobody else has it.
- c. A government accused of an attack says its army wasn't there.
- d. Four newspapers report the same death toll. All four quote one hospital official.

### 6. What went dark, and why?

From early 2022 Europe's free radar stopped covering much of Sudan. War began there in April 2023. Here are four explanations for the gap:

- **A.** Someone chose to stop watching the war.
- **B.** A satellite broke, and the one left was pointed elsewhere.
- **C.** The pictures were taken but are missing from the archive.
- **D.** Cloud or smoke blocked the view.

And six facts:

1. The gap began more than a year before the war.
2. One of the two satellites failed in December 2021.
3. Radar works through cloud and smoke.
4. A second, separate copy of the archive shows the same gap.
5. Large parts of South America and Russia went dark at the same time.
6. The agency's own flight orders for 19 days in 2023 left 24% of the world's land out of the plan. The archive had no pictures of 24%.

For each fact, say which explanations it hurts. Which one is left? What does the evidence still not tell you?

### 7. Follow one claim home

Open [`evidence/README.md`](../evidence/README.md) and pick any claim marked "Holds". Without help, find the exact cell the number comes from, the command that made the file, and the original source. Time yourself. Then write down one thing the record says is still uncertain.

## Working with law and words

### 8. Name the crime

Between about 30 June and 11 July 2012, an armed group that controlled Timbuktu, Mali, tore down nine tombs and the door of a mosque. The buildings weren't military targets. There was a war in the country, though no battle was going on in the city. One of the men who organized it was later sent to the International Criminal Court.

- a. Can it be a war crime if nobody was killed?
- b. Can it be an "attack" if there was no battle?
- c. Is it genocide?

### 9. Fix the sentence

Each of these has something wrong with it. Rewrite it.

- a. "The UN used only paid imagery to assess damage in Sudan." The source is a UN report on damage to Sudan's **museums, mosques and other heritage sites**. It names only commercial satellites, and says the UN uses "open-source imagery and procured imagery when possible".
- b. "Satellite images prove the army committed a war crime." You have before and after pictures of a destroyed market.
- c. "The UN has proven genocide in Myanmar", written in September 2018.
- d. "We have high confidence that it is likely the strike came from the north."

### 10. Date a photo by its shadow

Stand something upright on flat ground on a sunny day, such as a broom. Take a photo with the whole shadow in it. Wait a week, so you forget the time.

Measure the object and the shadow in the photo, and note the place and date and which way the shadow points, and follow Bellingcat's [method](https://bellingcat.com/resources/2021/05/18/unsure-when-a-video-or-photo-was-taken-how-to-tell-by-measuring-the-length-of-shadows) to work out the time. The true answer is in the photo's details on your phone. How far off were you? What would have made it worse?

## Your first small piece of work

Pick one public claim that rests on a satellite picture or a map. Choose something with no victim's name in it. Check whether the source could have seen what it says it saw. Write 300 words: the claim, what you did, what you found, how sure you are, and what you couldn't check. Ask someone to try to prove you wrong before you show it to anyone else.
