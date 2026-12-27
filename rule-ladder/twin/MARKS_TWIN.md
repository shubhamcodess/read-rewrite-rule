# Marks for the hardest files without notes ("twins"), written 27 Dec 2026, 12:46 IST, before any answer exists

Model: subq-snap-1.3. Files: the same 120 all-hard files, the same 6 machines, the same ids and right answers. The only change: every event shows its facts as a yes/no list, and the note is gone. Arms: next and rules. "plain" below means the twin, "notes" the all-hard file.
Code given the facts gets 120 of 120 by design.
Already known (27 Dec): with notes, next 28%, rules 35%, model reads and code walks 70%, today's code 22%, floor 18%. Plain facts on the middle rung: both arms 100%.
Our guess, so that it can be wrong: the twin lands in BENDS.

- T1 walking alone on the hardest rules, judged for each arm on its own, never the better of two: HOLDS at 108 of 120 or more. BENDS from 60 to 107. BREAKS under 60.
- T2 where the all-hard loss comes from, for each arm, on pairs of the same file: saved by plain facts, divided by lost with notes. Two thirds or more = MOSTLY THE NOTES. One third or less = MOSTLY THE WALKING. In between = BOTH.
- T3 the pairs must make sense: files right with notes and wrong with plain facts are luck. If there are more than 12 of 120 in an arm, T2 for that arm is reported as UNSTABLE.
- T4 nested rules: built if at least one arm HOLDS. If the better arm BENDS, only the two shallowest depths are built. If both BREAK, no nested rung, because a harder one would teach nothing new.

## How to read the pairs
1. Lost with notes = all files wrong on all-hard. Still lost with plain facts = walking. The rest = the notes.
2. The split depends on the order, so the report gives the other order too: lost by reading alone (code walks) is 36 of 120 already, and what is lost on top when the model walks as well.
3. If the notes cost more when the model also walks than when code walks, the two problems feed each other: one misread fact sends the file down a wrong path. Say it that way, not as a sum.
4. The twin separates notes from rules. It does not say which part of the hardest rules is to blame (number of rules, 12 steps, 3-deep exceptions, counters), because all-hard changes them together. The report's table of misjudged rules only gives a hint.
5. 6 machines with 20 files each: give the score per machine, and say so if one or two machines carry the result.
