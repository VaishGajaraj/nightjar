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
