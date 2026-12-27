# Marks for the fix test, written 27 Dec 2026, 14:39 IST, before any answer to the new wordings exists

Model: subq-snap-1.3, arm next. The six exc-3 machines and their 120 files, clear notes, unchanged. Only the wording of the rules changes, and a program changes it (rewrite.py). The model gets no answer from code.
- old: "Exception: this rule does not apply if E1. That exception itself does not count if E2. And that last point is ignored if E3." Snap got 70 of 120 files and about 90% of single moves.
- named: every exception level is a small rule with a name, listed under the rules. The rule says "and the file does not count as 'Alder'".
- plain: the same as one condition with and/or, "at least one of (a) and (b) is true", no names.
Each form uses every condition of a chain once.
For comparison: the middle rung, with exceptions one deep, got 113 of 120. Today's code gets 79 of these 120.
Our guess, so that it can be wrong: named about 95, plain about 95.

- X1 does it help? Each form against old, pairs of the same file. HELPS if more files are saved than spoiled with chance under 0.025 (sign test, 0.05 shared over two forms). HURTS if the other way round with the same chance. Otherwise NOT SHOWN.
- X2 is it a fix? THE FIX WORKS if the form HELPS and gets 108 of 120 or more, the line for "holds" everywhere in this study. PART OF A FIX if it HELPS but stays under 108. THE FIX FAILS if it doesn't HELP.
- X3 names, or just losing the "unless"? named against plain, pairs, chance under 0.05. If neither is ahead: the words "exception to an exception" were the trouble as far as we can see, and names are not shown to add anything.
- X4 is it worth using? The better form against today's code, pairs, chance under 0.025, and only if that form HELPS.
- X5 is it spread? Files right per machine, form against old. If fewer than 5 of the 6 machines go up, call the result shaky whatever X1 says.
- X6 is the ruler steady? 12 files are asked again in the old wording. If fewer than 68 of the 72 single picks are the same as before, Snap has changed or wobbles, and X1 to X4 can't be trusted until old is run again in full.

## Smallest gap 120 pairs can show
50 files were wrong and 70 right, so the new wording can save at most 50. If it spoils none, 7 saved files are enough. If it spoils 4, it needs 15. If it spoils 8, it needs 21. A form that saves half of the wrong files and spoils 1 in 20 of the right ones (about 22 files better) is seen nearly always, 16 better 9 times in 10, 12 better 2 times in 3, 6 better 1 time in 4.

## Length
Characters in one request, on average: old 3,404, named 3,809 (12% longer), plain 3,188 (6% shorter). The score prints real tokens. If named wins although it's longer, length wasn't the trouble. If plain wins and named doesn't, length can't be ruled out for named.

## Limits
Six machines, invented rules, one model. All three wordings are ours. A good result means "these wordings", not every way to write a rule. The old answers are from an hour or more earlier, which is why X6 is here.
