# 4. How to investigate

This is **open source** work: using what anyone can see, buy or ask for. That means videos, satellite pictures, maps, flight tracks and public records. The tools change every year. The steps don't.

## The five steps

**1. Save it first.** Violent posts are often taken down by the platforms. Save the page, the file, the web address and the time you saved it. Then make a **hash**, a short code worked out from the file. If one bit of the file changes, the code changes, so you can show later that nothing was altered:

```
sha256sum video.mp4
```

Bellingcat's free [Auto Archiver](https://bellingcat.gitbook.io/toolkit/more/all-tools/auto-archiver) does all of this in bulk. As its page says, "Archiving ≠ verification." You have saved the claim, not proved it.

Two limits:

- **Never save or send a sexual image of a child, even as evidence.** Having one is a [crime in the US](https://www.justice.gov/d9/2023-06/child_sexual_abuse_material_2.pdf), and UK police [say](https://ceopeducation.co.uk/parents/articles/what-to-do-if-you-come-across-child-sexual-abuse-material) that saving one to warn others is illegal too. Report it instead: in the US, to the CyberTipline.
- **Keep the rest private.** Use a locked, encrypted folder. Don't send a clip that shows a victim to a public archive, because you can't easily take it back.

**2. Find the first copy.** Search for a frame of the video in reverse image search. Old footage passed off as new is a common trick, and this is the quickest way to catch it.

**3. Where was it?** This is **geolocation**. List what can't easily move: ridgelines, towers, road bends, minarets, signs. Match them to satellite pictures and street photos. One match is a guess. You want several that fit together from a single camera position. Before you publish the spot, read [when a place is dangerous to publish](03-do-no-harm.md#when-a-place-is-dangerous-to-publish).

**4. When was it?** This is **chronolocation**. Look for things that change: a building going up, leaves, snow, a poster, a shadow. A shadow's length and direction give the sun's position, and that gives the time. Bellingcat's [guide](https://bellingcat.com/resources/2021/05/18/unsure-when-a-video-or-photo-was-taken-how-to-tell-by-measuring-the-length-of-shadows) shows how, and says to treat the answer as good to about 15 minutes either way.

**5. What else says so?** Look for a second source that doesn't depend on the first. Two accounts sharing one video are one source. Then look for the ordinary explanation.

## Seven ways to get it wrong

Three Bellingcat researchers [listed](https://bellingcat.com/resources/2024/04/25/oshit-seven-deadly-sins-of-bad-open-source-research) the usual ones:

1. Not giving the original source.
2. Cheering for a side.
3. Not saving the material.
4. Not knowing what is normal there, so an everyday event looks suspicious.
5. Trusting a tool beyond what it can do.
6. Editing the footage.
7. Racing to be first.

Nightjar has made numbers 4 and 7. Its [retrospective](../RETRO.md) says how.

## Satellite pictures

**Optical** satellites take ordinary photos. They need daylight and a clear sky.

**Radar** satellites send out radio waves and record the echo. They work at night and through cloud. The picture shows how rough, wet or metallic a surface is, not its color, so it takes practice to read.

**Fire-spotting** satellites measure heat in large squares. NASA's [help page](https://www.earthdata.nasa.gov/faq/firms-faq) explains that a dot marks the middle of a square 375 meters wide or more, "not necessarily the coordinates of the actual fire". Short fires between passes are missed. So are fires under cloud.

Before you trust any of them, ask four questions:

- **Was it looking?** How many pictures were taken of this place in this period? Nightjar's [ledgers](../gapwatch/ledger/) answer that for free radar.
- **Could it see something this small?** On a free Sentinel-2 picture, one dot is about 10 meters across. A burned village may show. A single hut may not.
- **What does this place look like in a normal year?** Compare the same month, not just the week before.
- **What else makes this mark?** GIJN's [chapter](https://gijn.org/resource/reporters-guide-investigating-war-crimes-open-source-research/) puts it plainly: "Disturbed earth seen from space does not automatically equate to evidence of a mass grave."

To look for yourself, open a free account on the [Copernicus Browser](https://documentation.dataspace.copernicus.eu/Applications/Browser.html). It lets you view, compare and animate Europe's radar and optical pictures. Many older guides point to a tool called EO Browser, which [closed](https://community.planet.com/product-updates/important-update-sunset-of-eo-browser-and-sentinel-hub-dashboard-6426) in March 2026.

## Keep a chain of evidence

For every claim, write down:

1. the sentence you want to publish;
2. the file or page behind it, and the exact place in it;
3. how you got it, when, and with what command or search;
4. the second source;
5. what you still don't know.

This repository's [`evidence/`](../evidence/) folder is a working example with 82 records. Pick one and follow it back to the source ([exercise 7](exercises.md#7-follow-one-claim-home)).

## When you're wrong

You will be. Fix the text, say at the top or bottom what changed and when, and keep the old wording where people can see it. [Bellingcat](https://bellingcat.com/about/editorial-standards-practices) notes every correction on the article itself. Then ask what let the mistake through, and change that.

## Investigations to study

Read these for the method. Some describe killings.

| Investigation | What to learn from it |
|---|---|
| **BBC Africa Eye, *Anatomy of a Killing*, Cameroon, 2018** ([how it was done](https://www.cjr.org/hit_or_miss/a-master-class-in-how-to-verify-a-video-using-digital-tools.php)) | A ridgeline gave the place. Buildings and shadows narrowed the date to about two weeks |
| **BuzzFeed News, Xinjiang, China** ([how it was done](https://gijn.org/2021/03/17/interrogating-chinas-google-maps-to-investigate-the-xinjiang-detention-centers)) | Blank squares on a Chinese map site showed where to look. The team found 268 compounds and graded how sure it was of each |
| **Reuters, Inn Din, Myanmar, 2018** ([summary](https://www.npr.org/sections/thetwo-way/2018/02/09/584480378/reuters-publishes-story-of-myanmar-massacre-after-2-journalists-arrested)) | Photos, families, villagers who took part and police all told one story. No satellite could have done this |
| **Investigators at Srebrenica, Bosnia, 1995 onward** ([UN tribunal summary](https://icty.org/x/file/Outreach/view_from_hague/jit_srebrenica_en.pdf)) | Aerial photos, soil, bullets, fuel records and phone intercepts, each checked against the others |

The BuzzFeed team turned a hole in the map into a clue. That is the same idea as this project: when a source goes blank, ask who made it blank, and why.

## Where to learn more

| Resource | What it teaches | Cost and length |
|---|---|---|
| [Open Source Investigations for Human Rights, Part 1](https://advocacyassembly.org/en/courses/57) and [Part 2](https://advocacyassembly.org/en/courses/58) (Amnesty, 2021) | Finding, saving and checking posts. Some tools shown have changed since | Free, 90 minutes each |
| [Berkeley Protocol](https://humanrights.berkeley.edu/publications/berkeley-protocol-on-digital-open-source-investigations/) (UN and UC Berkeley) | The standard for online evidence. Read the parts on principles, preservation and verification | Free download, about 90 pages |
| [First Steps in Open Source Research](https://www.bellingcat.com/resources/how-tos/2021/11/09/first-steps-to-getting-started-in-open-source-research/) (Bellingcat, 2021) | How to find people to learn from | No price shown, 16 minutes |
| [Verification Handbook, 3rd edition](https://datajournalism.com/read/handbook/verification-3) (European Journalism Centre) | Checking accounts, images and organized deception | No price shown, 11 chapters |
| [How to get free satellite images](https://gijn.org/resource/guide-acquire-free-satellite-images/) (GIJN, 2024) | What to ask for and how to read it. Use Copernicus Browser where it says EO Browser | Free, one article |
| [Introduction to Synthetic Aperture Radar](https://www.earthdata.nasa.gov/learn/trainings/introduction-synthetic-aperture-radar) (NASA) | How radar pictures are made and what bends them | No price shown, four 1-hour recordings |

**Practice every day.** Bellingcat's free [challenge site](https://www.bellingcat.com/resources/2026/12/01/the-december-daily-test-yourself-with-our-geolocation-challenge/) has harmless photos to place on a map.

### Paid courses

You don't need these to start. Prices as shown on 27 December 2026:

- Bellingcat, [12-hour online course](https://www.bellingcat.com/workshops/introduction-to-geolocation-satellite-imagery-techniques-chronolocation-2/) on geolocation, satellites and dating footage: 1,050 euros.
- Bellingcat, [five days in person](https://www.bellingcat.com/workshops/november-16-20-2026-bellingcat-deep-dive-into-open-source-investigations-five-day-workshop-toronto-canada/): 3,200 euros.

Next: [what carries over from defense](05-from-defense.md).
