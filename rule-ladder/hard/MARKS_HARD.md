# Marks for the rewrite on the hardest files, written 27 Dec 2026, 14:53 IST, before any answer to the rewritten hardest rules exists

Model: subq-snap-1.3, arm next. The six all-hard machines and their 120 files. Same files, same notes, same right answers. The program of the fix test rewrites the rules, in the and/or form that won there. Two lines were added to it so that it can say "not" about the running total and the hold counter, which the first six machines didn't have. Its output for those first six is still the same, letter by letter.
- notes (the main result): the same messy notes. Old wording: 33 of 120.
- facts: every fact given as a yes/no list, nothing to read. Old wording: 52 of 120.
Other lines on the same files: "AI reads, code decides" 84, today's code 26, code with the facts 120.
Our guess, so that it can be wrong: notes about 50, facts about 74. It comes from the fix test, where about 97% of single moves were right after the rewrite. Over 12 steps, with twice the rules, that still loses many files.

- Y1 does the rewrite help? notes: new against old on the same files. HELPS if more files are saved than spoiled with chance under 0.025 (sign test, 0.05 shared with Y2). HURTS the other way round. Otherwise NOT SHOWN.
- Y2 the same for facts.
- Y3 does the fix carry over? CARRIES OVER if Y1 and Y2 both say HELPS. ONLY WITHOUT NOTES if Y2 helps and Y1 doesn't: the rewrite repairs the walking, but reading loses the files anyway. ONLY ON SMALLER RULES if neither helps. If only Y1 helps, say "unclear".
- Y4 how much of the walking does it repair? On facts, of the 68 files lost with the old wording: MOST if 34 or more are saved, SOME if fewer and Y2 says HELPS.
- Y5 the advice: notes, new wording, against "AI reads, code decides" (84). CODE SHOULD STILL DECIDE if that way is ahead with chance under 0.05. Otherwise NO CLEAR GAP, which is not "just as good".
- Y6 against today's code (26): BETTER if ahead with chance under 0.05.
- Y7 how high does it get? HOLDS at 108 of 120, BENDS from 60 to 107, BREAKS under 60, for notes and for facts. We don't expect 108. Twice the rules a state may cost a little too (102 of 120 on its own), and messy notes cost 36 files even when code does the walking. So missing 108 doesn't mean that the exceptions are still the trouble.
- Y8 is it spread? If fewer than 5 of the 6 machines go up, call that result shaky.
- Y9 is the ruler steady? 6 files are asked again in the old wording. If fewer than 68 of the 72 single picks are the same, run the old wording again in full before trusting anything here.
Also printed, with no mark: wrong moves with and without an exception in play. If the wrong moves left over are mostly without one, exceptions are no longer the trouble.

## What 120 pairs can show
If the rewrite spoils 1 in 10 of the files that were right: on notes, a net gain of about 14 files is seen 4 times in 5, about 10 half the time. On facts, about 15 is seen 4 times in 5, about 12 half the time. A smaller gain can be missed.

## Limits
Six machines, 20 files each. One model. Invented rules, notes written by an AI. The wording is ours. These six machines are not the six where the rewrite was tried first, and nothing in its wording was tuned on them.

## Note added 14:55 IST, still before any new answer. No mark is changed.
The old raw answers now score with this folder's own script: 33, 52, 84 and 26 of 120, the same as before. They also show where the old wording lost its moves. With facts given, 119 of the 126 wrong moves had an exception in play. With notes, 137 of 198. Without an exception in play only 0.8% of moves were wrong with facts given, and 6.4% with notes. So on facts the exceptions are nearly the whole trouble, and our guess of 74 may be too low. On notes, 61 wrong moves had nothing to do with exceptions, and the rewrite can't repair those.
