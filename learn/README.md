# Learn: reporting on war, war crimes and humanitarian crises

This is a study path for someone starting from zero. It covers what a reporter on these subjects has to know, in the order it is easiest to learn, and which skills from the defense industry carry over. It is part of Nightjar, a project that checks what free satellites and trackers could and couldn't see in wars.

Each guide explains the basics in plain words, so you can learn something without opening a link. Then it names the few best places to go deeper. Every source was opened on 27 December 2026 and is logged in [`sources.md`](sources.md), with its cost, its length and how much of it was read.

## Start with these three

1. **[Introduction to International Humanitarian Law](https://www.disasterready.org/learn-international-humanitarian-law)**, by the International Committee of the Red Cross. Free, 2.5 hours. It teaches the rules of war, which decide what you should look for.
2. **[Reporter's Guide to Investigating War Crimes](https://gijn.org/resource/gijn-reporters-guide-investigating-war-crimes/)**, by the Global Investigative Journalism Network (GIJN). Free to read online. Begin with "What Is Legal in War?" and "Interviewing Victims and Survivors".
3. **[Open Source Investigations for Human Rights](https://advocacyassembly.org/en/courses/57)**, part 1, by Amnesty International. Free, 90 minutes. It shows how to find and check online pictures and video.

We read about courses 1 and 3 but haven't taken them. We chose them for who made them and what they cover.

Read [guide 3](03-do-no-harm.md) before the third one. It tells you how to protect yourself and other people before you look at any violent footage.

## The path

The hours are our own rough guess for the core reading, not the sources' figures.

| Step | What you can do after it | Guide | Hours |
|---|---|---|---|
| 1 | Explain what makes reporting different from opinion, and how aid and war deaths are counted | [Reporting, aid and war](01-reporting-and-aid.md) | 6 |
| 2 | Tell a tragedy, a possible war crime and a proven one apart | [The law](02-law.md) | 6 |
| 3 | Work without harming a witness, a stranger or yourself | [Do no harm](03-do-no-harm.md) | 5 |
| 4 | Find where and when a picture was taken, and keep proof of it | [How to investigate](04-investigate.md) | 14 |
| 5 | Test your own conclusion and say how sure you are | [What carries over from defense](05-from-defense.md) | 6 |
| 6 | Check yourself against real cases with known answers | [Exercises](exercises.md), then [answers](answers.md) | 8 |

That is about 45 hours, or five hours a week for nine weeks.

## If you're an engineer, start here

You probably know data, code and testing already. What you may lack is the law, the people and the words. So:

1. Do steps 2 and 3 in full. Being good with data doesn't stop you from putting a witness in danger, or from writing "war crime" where you can only show damage.
2. Do exercises 1, 2 and 3. They use this repository's own data and code, and they show the mistakes that engineers make most in this work: counting the wrong thing, dropping part of the total, and trusting a detector because it scored well.
3. Skim step 4. Slow down at geolocation and at keeping a record of your evidence.
4. Read step 5 for the methods you haven't met. Testing a detector may be familiar. Grading a source and writing how sure you are may not be.
5. Go back to step 1 before you write anything for the public.

## What the finished skill looks like

You are ready to publish a small check when you can answer yes to all seven:

- Can I say in one sentence what I claim, and what would prove me wrong?
- Did I open the original source, not a post about it?
- Do I have two sources that don't depend on each other?
- Have I looked for the ordinary explanation, and written down why it fails?
- Could anyone be hurt by the name, face or place I'm about to show?
- Does each claim say how sure I am?
- Can a stranger repeat my steps from my notes?

## What this section leaves out

- **Anything that helps someone attack or find a person.** Nothing here covers using weapons, choosing targets or locating private people. The same rule holds for the whole project ([manifesto](../MANIFESTO.md)).
- **Paid courses you don't need.** Everything on the path is free unless the guide gives a price. Paid options are listed once, with the price seen, in [guide 4](04-investigate.md#paid-courses).

## Keeping it current

Links die, prices change and courts rule. When you change a guide, log any new source in `sources.md` first. A check runs on every change and fails if a guide links to a web page that isn't logged:

```
python tools/check_sources.py learn/sources.md --cited learn/*.md
```

For research papers on satellites, GPS jamming, famine and the rest, see the [research reading list](../research/2026-12-17-reading-list/README.md). That list is for people who already know the basics.
