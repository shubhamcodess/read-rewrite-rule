# Marks for the nested test, written 27 Dec 2026, 13:24 IST, before any answer exists

Model: subq-snap-1.3. Two depths, 40 files each (8 machines a depth, 4 in each invented domain, 5 files a machine, 6 steps a file). Same size as the middle rung, facts as plain fields, no notes.
- Depth 1: rules use findings, and a finding uses only the file, the event and the marks.
- Depth 2: rules use findings that use other findings.
Two forms of the same files with the same right answers. "nested": the model gets the findings as text and works them out itself. "given": code works them out and hands them over as yes or no. Two arms: next and rules. Every mark is read for each arm on its own.
Code gets 40 of 40 at both depths by design. Known before: with no findings at all, this size and plain facts, Snap got 120 of 120 in both arms.
Floor, every finding taken as no: 5 of 40 at depth 1 and 4 of 40 at depth 2. Always picking the commonest move gets under 60% of single moves on every machine.
Our guess, so that it can be wrong: "given" stays near 40, "nested" lands near 34 at depth 1 and near 26 at depth 2.

- N1 does nesting hold? "nested", per depth: HOLDS at 36 of 40 or more. BENDS from 20 to 35. BREAKS under 20.
- N2 is depth the cause? "given" against "nested" on the same files. DEPTH COSTS if "given" is at least 8 files ahead and the sign test is under 0.05. 4 to 7 files ahead, or 8 without the sign test: UNDECIDED, more files needed. Under 4: NOT SHOWN.
- N3 the control must work: "given" at 36 of 40 or more. If it doesn't, something else than depth hurts too, and N2 can't be blamed on depth alone.
- N4 does it grow with depth? GROWS if the gap in N2 is at least 8 files bigger at depth 2 than at depth 1. The two depths use different machines, and depth 2 also has 8 findings to work out instead of 4, so this is a weaker comparison than N2 and can't tell depth from number. Otherwise NOT SHOWN.
- N5 next step: four levels are built only if an arm HOLDS at depth 2. If depth 2 bends or breaks, the answer is known well enough, and money goes to more files at the depth where it turns.

## What 40 files can show
Only big gaps. If "given" is perfect, a true gap of 30 points gives DEPTH COSTS about 19 times in 20, 25 points about 4 in 5, 20 points about half the time, 10 points almost never. So NOT SHOWN never means "depth is free".
5 files share a machine, so they aren't fully independent and the sign test is a little too kind. The scores per machine are printed. If two machines carry the gap, say so.

## Changes from NESTED_PLAN.md
- Only depths 1 and 2, as T4 says, and 40 files a depth, to keep it small.
- All findings have names that say nothing (tree names and the like). With invented rules a telling name would mislead the model instead of helping it.
- The third way, asking the findings level by level with code passing each answer up, is left out. It's worth adding if depth costs.
