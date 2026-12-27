# Marks for the fix test on a second model, written 27 Dec 2026, 14:56 IST, before any of its answers on these files exist

Model: nemotron-3.5-decision:8b-nvfp4 on the laptop, arm next. The exc-3 files of the fix test: exceptions inside exceptions, clear notes. 60 of the 120 files, 10 a machine, drawn by a fixed seed from file names only (sample_half.json).
- old: the first wording. plain: the and/or wording that the program wrote, the one that won on Snap.
Already known: on its own small run (27 Dec 12:55 IST, first question only) Nemotron got 37 of 40 middle files, where exceptions are one deep. Snap on these same 60 files: old 35, plain 54.
Our guess, so that it can be wrong: old about 32, plain about 50.

- Z1 do deep exceptions hurt this model too? HURTS if old is 44 of 60 or fewer (Fisher's test against its own 37 of 40, chance under 0.025). Otherwise NOT SHOWN.
- Z2 does the rewrite help it? plain against old, pairs of the same file. HELPS if more files are saved than spoiled with chance under 0.025. HURTS the other way round. Otherwise NOT SHOWN.
- Z3 is it more than Snap? THE FINDING HOLDS ON TWO MODELS only if Z1 says HURTS and Z2 says HELPS. If only one does, report which one, and keep every claim about the other half to Snap alone.
- Z4 is it a fix here? 54 of 60 or more (90%, the same line as 108 of 120).
- Z5 is it spread? If fewer than 5 of the 6 machines go up, call Z2 shaky.
Against Snap and against today's code: printed for information, no mark.

## What 60 files can show
Z1: a true score of 60% on old is caught nearly always, 70% 3 times in 4, 80% only 1 time in 8.
Z2, if old loses 25 of 60 as Snap did and the rewrite spoils 1 in 20: saving 6 of 10 lost files is seen 9 times in 10, half of them 3 times in 4, 4 of 10 half the time. If old loses only 15, even saving 8 of 10 is seen just 2 times in 3.
All 120 files double the time and see much smaller gains. Decide on --all only if Z1 or Z2 ends as NOT SHOWN, say so in the lab book, and then judge at chance under 0.01, because looking twice makes a lucky result more likely.

## Time
720 calls in all, one at a time. Nemotron took about 23 seconds for a middle file while it had the laptop to itself, so about 25 minutes a batch and 50 minutes in all. This is a guess from one run. All 120 files: about 1 hour 35. Free: nothing leaves the laptop. Start it only when the current small run has ended.
