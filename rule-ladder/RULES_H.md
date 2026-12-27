# The rule ladder: pass marks, written before any test (26 Dec 2026)

Question: how far can the decision step of a big, chained, stateful rule program be handed to a decision model before it stops being worth it, and what then catches the unsure cases?

Program shape: a record has fixed fields and a list of events with a short note. Code keeps the state and the marks. At each event the rules of the current state are read top down; the first that fits decides the next state and which marks change.

Ladder, one thing changed at a time from the middle rung:
- steps in a row: 3 / 6 / 12
- checks per decision: 3 / 8 / 16
- memory: only this step / marks from earlier steps / marks plus counters
- exceptions, nested: 0 / 1 / 3
- where facts come from: fields / clear notes / messy notes
plus "all easy" and "all hard".

Arms
A today's code: rules in code, facts in notes found by word lists written from practice notes only
B code an AI wrote from the prose rules
C model alone: whole record and all rules, one answer
D state machine + current state + model picks the next move
E code does the exact checks, model only answers yes/no about facts in the note
F D or E with a net for unsure answers: old code / second model / safe default marked provisional

A decision table gives the same answers as code by construction, so it is used only for the cost of a change, not for accuracy.

Checks on the ladder itself (H0). The ladder is USABLE only if
1. two evaluators written separately agree on every record;
2. every rule and exception that can fire does fire in the test records, or is removed;
3. always choosing the commonest move gets under 60% of moves right;
4. the reference facts in notes match a blind second reader on at least 95% of clear and 85% of messy notes; the rest are dropped or moved to "unclear";
5. an AI coder reading only the prose reproduces the reference (facts given) on at least 98% of records at the middle rung, or the prose is wrong.

What can be tested here: only a large chat model (a large Claude model). It is NOT a decision model and no claim about decision models may rest on it.
H1 "one pass breaks": the starting premise is that simple cases are easy for a big model in one pass and intricate ones are not. SUPPORTED if the large chat model alone (arm C) gets at least 95% of whole records on "all easy" and at most 80% on "all hard". If "all hard" is above 80%, the ladder is not hard enough: raise it once, then report whatever comes.
H2 "facts by model, path by code": on messy notes, word-list code (A) loses to model facts + code (E) by at least 10 points of whole records. If not, the model adds nothing even on text, and the paper's best case for models is gone.
H3 for the laptop: find the rung where D drops below A. Any answer is a finding, "code wins from the first rung" included.

Amendment before any run: "every rule fires" is checked on a separate pool of 3,000 invented records per machine, because 20 test records can't touch 144 rules. The share of rules touched by the test records is reported. A second domain is built with the same shape to see whether results carry over.

## Results so far (26 Dec)
H0.1 second evaluator, written blind from FORMAT.md: 0 mismatches on 2,340 records, 15,120 moves. PASS.
H0.2 every rule and exception decides at least once in 3,000 pool files per machine (76 trims). PASS. Test files touch 67% (all-hard) to 100%.
H0.3 commonest move under 60%: PASS on 12 rungs (42 to 51%), FAILS on all-easy (64%).
H0.4 blind second reader (also the large chat model, same family as the writer): 384/384 facts, all 48 "unclear" called unclear. PASS on paper, but a person still has to check, because writer and reader are the same model family.
H1 (big chat model in one pass): all-easy 40/40, mid 40/40, all-hard 40/40 whole records. NOT SUPPORTED: the intricate machine did not break it. Raising the ladder once, as the rule says: rung "extreme" = 9 states, 30 steps, 32 checks, 3-deep exceptions, counters, messy notes.
H2: word lists + code 11/40 (28%), big model's facts + code 40/40 on messy notes. SUPPORTED for a big chat model; decision models still to be run.
H1 raised rung "extreme" (226 to 248 rules, 30 steps, messy notes): the large chat model one pass 16/16 whole records, 480 steps. The big chat model with thinking did not break on any rung (136/136 records in all). H1 stays NOT SUPPORTED; no further raising, as the rule says.
H0.5 AI-written Java from the prose alone, 4 machines (2 mid, 2 all-hard, 173 to 450 lines): 80/80 test records and 20,000/20,000 invented records right, facts given. PASS, so the prose is faithful.
H2 by rung (word lists + code, whole records): exc-0 81%, memory-0 76%, mid 69%, big 48%, messy 28%, all-hard 22%.

How good must one step be? (needed.py, no model) On all-hard, 99% right per step gives 91% of whole files, 95% gives 58%, 84% gives 19%.
Kit checked end to end with a fake model and a mock server that enforces the request shape. No decision model has been run yet.

## First small decision model: tev1:4b on a laptop (run 26 Dec 17:10 to 27 Dec 00:49 IST, exit 0)
Read from results.txt as printed in the Mac session; saved in laptop/results-tev1-4b.txt. The raw answers (runs folder) are still on the Mac, so paired tests are not done.
- Start gate (plan, 9 Jan): at least half of all-easy files right. 89%. PASS.
- H3: model picks the move (arm next) is behind code from the first rung: all-easy 89% vs 100%, middle 14% vs 69%, all-hard 2% vs 22%. With facts already given as fields it is 13% vs 100%, so reading is not the main problem, walking the rules is.
- Guess line: always taking the commonest practice move for a state gets 41% of moves on the middle rung, 41% at 16 checks, 39% on all-hard. The model from the right state gets 58%, 45%, 45%. At 16 checks and all-hard it barely beats guessing.
- H2 (model reads, code walks, 10 points better on messy notes): 33% vs 28%, +5 points, rough range -7 to +17. NOT MET for this model. All-hard 30% vs 22%, also under 10.
- Not a pass mark written before, so only a hint: on the nine rungs with clear notes, model reads + code walks averages 87% against 67% for word lists.
- Nets for unsure moves: old rule lifts the middle rung from 14% to 32%, still under half of what code alone gets. Parking leaves 11 of 120 files finished, and 36% of those are right. Guess "parking helps" is WRONG here.
- Confidence: of the moves it was sure about (0.8 or more), 35% were wrong on the middle rung, 55% on all-hard. Unclear notes: sure on 60%.
- Prompts for "next" were at most about 6,000 characters (roughly 1,500 tokens), so they fit its 2,000 token limit. "alone" on the middle rung did not fit (120 files left out).
One model, one prompt wording. Nothing here is a claim about decision models in general.

## Round 2: pass marks, written 27 Dec before any run
New arm "rules": the model answers yes or no for every rule of the current state, code keeps the order and takes the first yes. It is a fairer try for the design where the model picks the step. A reference check gives every sampled file right when the answers are the truth.
Second model: nimble (9.5 GB), run with run_round2.sh; tev1:4b gets only the new arm.
- R2.1 "the model can walk rules": SUPPORTED for a model if next or rules gets within 10 points of code on whole files on the middle rung (69%), and on text-fields (100%). Otherwise the drop is reported for that model too.
- R2.2 "the model can read messy notes": facts beats word lists by 10 points or more on text-messy. If neither model does, the claim "AI reads, code walks" is limited to clear notes and big chat models.
- R2.3 if rules beats next by 10 points or more on the middle rung, asking rule by rule becomes the main version of the design.

Correction, 27 Dec, after adding a floor (nobody reads the note, every fact is "no", code walks the rules): the floor gets 35% of whole files on the middle rung, 26% on messy notes and 18% on all-hard. So on messy notes word lists (28%) and tev1:4b (33%) are both close to not reading at all, and the 28% word-list figure must never be shown without the floor. On clear notes both clearly read (69% and 86% against 35%).

## The small run: pass marks, written 27 Dec before any answer from Nemotron, Gemini or the rule-by-rule question
Second model is now Nemotron 3.5 Decision 8B (Ollama tag nemotron-3.5-decision:8b-nvfp4), not nimble. Round 2 marks R2.1 to R2.3 stay for a full run; the small run uses the marks below.
Files: 120 fixed files in sample_small.json, 40 each from all-easy, mid and text-messy, 6 or 7 per machine, picked by a fixed seed from file names only (pick_small.py). Code is scored on the same files: 40, 28 and 9 of 40. Floor: 13 of 40 on mid, 9 of 40 on messy.
Models: Nemotron on the laptop and the hosted SubQ Snap 1.3 (pinned as subq-snap-1.3) with next, rules and facts. gemini-decision-2 stays an unused option. tev1:4b gets rules; its next and facts answers from 26 Dec are scored again on these files.
A "clear" gap = at least 8 of 40 files AND a sign test on the files where only one side is right under 0.05.
- S0 start: a model gets at least 20 of 40 all-easy files with next or rules. If not, its harder rungs are reported but not discussed.
- S1 the model walks the rules (next, rules), middle rung: BEHIND CODE if code has a clear lead. STILL ALIVE if it is at most 4 files short of code; then the full middle rung (120 files) is run before anything is claimed. Otherwise UNDECIDED.
- S2 the model reads, code walks (facts), messy notes: READS BETTER if it has a clear lead over word lists. 4 to 7 files ahead, or 8 or more without the sign test: run all 120 messy files. Fewer than 4: NOT SHOWN.
- S3 rule by rule against asking for the move, middle rung: BETTER if it has a clear lead.
What 40 files can show: only big gaps. If the true gap is 20 points, a clear result comes about 1 time in 3; at 30 points about 7 in 10; at 40 points about 9 in 10 (simulated, answers treated as independent, no model used). So "no clear gap" never means "as good as code".
Size question (a suggestion, not a mark): how big must the model be before it matches code? tev1:4b and Nemotron 8B can only hint at it, because they come from different makers. Snap can't answer it at all: its size isn't published.
Background, seen in a public 40-case test by someone else and not checked by us: Nemotron got 6 of 6 rule-exception cases and 2 of 6 time-limit sums.
Files that a model refuses or can't fit are left out of its line and counted.

Working check for Snap: 15 of the 120 files (sample_check.json, 5 a rung, fixed seed), all three questions, then tokens and cost. It only shows that the connection, the answers and the bill work. It has NO VERDICT, whatever the numbers say. Its answers stay part of the 120 if nothing is changed afterwards. If the wording or the kit's logic changes, all of Snap's answers are asked again.
The local run prints Nemotron's score for "next" before the other questions are done. That early look changes no mark and stops nothing.
Seen before the local run began: only that 5 middle files took Nemotron 131 seconds. Its answers on those 5 files were not scored by us.

## Small run: verdict for SubQ Snap 1.3 (run 27 Dec, 120 fixed files, all answered, no errors)
Scores checked against the printout in the laptop session: laptop/results-small-snap.txt. Whole files right of 40: next 40 easy, 38 middle, 32 messy; rules 40, 39, 34; facts 40 middle, 36 messy; code with word lists 40, 28, 9; floor 13, 9.
- S0 start: MET (40 of 40 with next and with rules).
- S1 walks the rules, middle rung: STILL ALIVE. It isn't short of today's code, it is 10 and 11 files ahead (sign test 0.002 and 0.003). By the mark, all 120 middle files must be run before anything is claimed. Still to do: 80 files.
- S2 reads messy notes: READS BETTER. 36 against 9, 27 files only the model got right, none only code got right.
- S3 rule by rule against asking for the move: NOT BETTER (+1 file on middle, +2 on messy).
How to read S1: code lost through its word lists, not its rules. Given the facts as fields, code gets 100% by design. Against that line Snap is 2 files short (next) and 1 short (rules) on the middle rung. So the finding is not "AI walks rules better than code". It is "AI that reads and walks beats code that reads with word lists".
Not a mark, only seen: sure (0.8 or more) but wrong was 0 of 235 moves on middle and about 2% of 231 on messy, against 35% on middle for tev1:4b. facts is 4 files ahead of next on messy: too close to call.
Not shown: anything about harder rungs. On all-hard, 99% right per step would give about 91% of whole files and 95% about 58% (needed.py), so 96% to 97% on messy steps is not safe for long chains.
A fair test of walking alone is text-fields, where nothing has to be read. Snap hasn't had it.
Limits: one hosted model of unknown size, one wording, notes written by an AI.

## Big Snap run: marks, written 27 Dec 2026, 12:33 IST, before any of these answers exist
Copied unchanged from MARKS_BIG_SNAP.md at 27 Dec 2026, 12:32 IST.
Model: subq-snap-1.3. Files: all 120 all-hard, the other 80 middle files, all 120 text-fields (plain facts, no notes). Arms: next, rules, facts (no facts on text-fields).
Whole files right decides. Two lines to compare with: today's code (word lists + rules) and code given the facts (100% by design).
- B1 hardest (all-hard, best of next and rules): HOLDS at 108 of 120 or more. BENDS from 60 to 107. BREAKS under 60. Taking the best of two arms favours the model, so report both.
- B2 middle, all 120 files (closes S1): next or rules ahead of or within 10 points of today's code on the same files = the model can do the whole job on this rung. That is reading and walking together.
- B3 text-fields: within 10 points of code (108 of 120 or more) = the model can walk rules with nothing to read. Under that = walking itself costs files.
- B4 hardest, reading against walking: facts ahead of next by a clear lead (sign test under 0.05 and at least 12 files) = the advice "AI reads, code decides" stands for long chains.
The nested-rules rung and "extreme" are only built or run after these results.

### Notes beside the marks, written 27 Dec 2026, 12:32 IST, before any of these scores were seen by the note's writer. No mark is changed.
- B1: all-hard has messy notes, so a file can be lost by reading, not walking. "facts" on the same files shows the reading loss. Say which one it is before calling the rules too hard.
- B2: 40 of the 120 middle files are already known (38 and 39 of 40), so this mark is nearly decided. Report the 80 new files on their own as well. The line it compares with, word lists plus rules, is a weak reader: passing means "does the whole job as well as today's code", never "walks as well as code".
- B2 and B3 say "next or rules": the better of two arms favours the model, as in B1. Report both, and name the one that passes.
- B3 is the only clean test of walking. If B1 and B3 disagree, B3 speaks for walking on middle-size rules and B1 for the whole job on the hardest.
- B4: if facts isn't clearly ahead, that is "not shown", not "the advice is wrong". Compare facts with rules too, since next may be the weaker of the two.
- All marks: 120 files come from only 6 machines (20 each), so they aren't fully independent and the sign test is a little too kind. Give the score per machine. If one machine carries a result, say so.

## Big Snap run: verdict (run 27 Dec, 7,197 calls, no errors, about $0.37)
From laptop/results-big-snap.txt. Whole files right of 120:
all-hard: next 33 (28%), rules 42 (35%), facts 84 (70%), today's code 26 (22%), floor 18%. mid: next 94%, rules 97%, facts 100%, today's code 69%, floor 35%. text-fields: next and rules 120, code 120.
- B1 hardest: BREAKS, for both arms (33 and 42, the line was 60). Single moves are right 86% and 89% of the time, which is too little for 12 steps in a row.
- B2 middle, all 120 files: MET by both arms, 25 and 28 points ahead of today's code. This closes S1: on the middle rung the model does the whole job, reading and walking. The 80 new files alone: about 75 right for next and 77 or 78 for rules (worked out from rounded percentages).
- B3 plain facts, middle size: MET by both arms, 120 of 120. The model walks middle-size rules as well as code. This is a tie, not a win.
- B4 hardest, reading against walking: MET. facts is 51 files ahead of next and 42 ahead of rules. The printout has no pairs, but even the least kind way of pairing gives a sign test under 0.001. So "the model reads, code decides" stands for the hardest rung. It still loses 30% of the files there, all of them by misreading.
Seen, not a mark: sure but wrong moves are 9% and 7% on all-hard, against about 1% on middle. A confidence cut-off protects least where the rules are hardest.
Open: per-machine scores. The printout has none. Needed from the laptop: `python3 report.py` inside twin/ (rule-ladder-twin.zip). It calls no model and prints them from the saved answers, with the pairs.
Open: is it the long rules or the messy notes? The twins answer that. Marks T1 to T4 are in twin/MARKS_TWIN.md, written before any answer.

## Hardest files without notes (twins), Snap: verdict (run 27 Dec, 2,880 calls, no errors, about $0.21)
From laptop/results-twin-snap.txt. Whole files right of 120, plain facts (with notes in brackets): next 52 (33), rules 62 (42). Code with the facts 120. Single moves right 91% and 93%.
- T1 walking alone on the hardest rules: next BREAKS (52, the line was 60), rules BENDS (62). Our guess, BENDS, was right for rules and wrong for next. Both sit near the line of 60.
- T2 where the loss comes from: MOSTLY THE WALKING in both arms, but right on the line. On pairs of the same file, plain facts save 29 of the 87 files next lost with notes, and 26 of the 78 rules lost: exactly one third each time, and the mark says "one third or less". One more saved file would have read BOTH. The first report.py printed the net gain instead (19 and 20 files, 22% and 26%). That is not the mark's definition. The text is fixed.
- T3 the pairs make sense: 10 and 6 files go the other way, under the limit of 12.
- T4 nested rules: the better arm bends, so only the two shallowest depths are built.
The other order says the same: letting the model only read costs 36 of 120 files. Letting it only walk, with perfect facts, costs 68 (next) or 58 (rules). On the hardest rules, walking is the bigger risk.
Per machine (20 files each), as the marks ask: with plain facts next got 4, 5, 13, 11, 8, 11 and rules 8, 6, 15, 12, 8, 13. No machine is near 20. But two machines (coldchain 2 and gensets 2) give 13 of the 19 and 14 of the 20 net saved files, so "the notes cost this much" rests mainly on them. On gensets 1 plain facts didn't help at all.
B4 again, now with pairs: reads+code against next 57 to 6, against rules 51 to 9. It holds on five of the six machines. On coldchain 2 reads+code got 8 and rules also 8.
Seen afterwards, not a mark: single rules with an exception were misjudged 4.3% of the time with plain facts, rules without one 0.7%. Rules that should have applied were missed more often (5.7%) than others were wrongly applied (1.7%). Rules with exceptions may also differ in other ways, so this is a hint for the next test and not a cause.

## Nested rules on Snap: verdict (run 27 Dec, 1,920 calls, no errors, about $0.08)
From laptop/results-nested-snap.txt, against nested/MARKS_NESTED.md. Files right of 40, next / rules: depth 1 nested 38 / 38, given 39 / 39. Depth 2 nested 36 / 35, given 40 / 40. Code 40.
- N1 does nesting hold? Depth 1: both arms HOLD. Depth 2: next HOLDS, exactly on the line of 36, and rules BENDS, one file under it. Treat depth 2 as "on the line", not as a difference between the arms.
- N2 is depth the cause? Depth 1: NOT SHOWN (gap 1 and 1). Depth 2: UNDECIDED (gap 4 and 5, chance .13 and .06), so more files are needed.
- N3 the control works: 39, 39, 40, 40. Met everywhere.
- N4 does it grow with depth? NOT SHOWN (the gap is 3 and 4 files bigger, the mark asks for 8).
- N5 next step: next HOLDS at depth 2, so four levels may be built. On hold until the one-thing run is judged.
Our guess was too gloomy: we said about 34 and 26, and got 38 and 36 or 35. Shallow nesting does not break Snap.
Seen afterwards, not a mark: every lost pair points the same way (nested never wins a file that given loses: 5 to 0 for next and 6 to 0 for rules over both depths), so a small cost is likely. How big it is, 40 files can't say. Two of the four or five files lost at depth 2 come from one machine (coldchain 3).
Both arms walk the same files, so they are not two independent tests.

## Marks for the one-thing-at-a-time run, written 27 Dec 2026, 14:09 IST, before any of these answers exist
Model: subq-snap-1.3, arm next. Four rungs of the kit, 120 files each. Each is the middle rung with one thing made harder; clear notes, as on the middle rung:
- size-big: 9 states and 12 steps instead of 5 and 6
- checks-16: 16 checks a state instead of 8
- memory-2: two kinds of memory to follow instead of one
- exc-3: exceptions 3 deep instead of 1
Already known: middle rung, next, 113 of 120 files and 99% of single moves. Snap read every fact right on the middle rung.
- O1 each rung on its own: HOLDS at 108 of 120 or more. BENDS from 60 to 107. BREAKS under 60.
- O2 which thing hurts: a rung HURTS if it has fewer files right than the middle rung with chance under 0.0125 (Fisher's exact test, 0.05 shared over four rungs). Otherwise NOT SHOWN.
- O3 length alone: more steps give more chances to fail. For size-big, compare its files right with 120 times the middle rung's single-move score to the power 12. If it's not clearly below that, say "it is the number of steps", not "bigger machines are harder". Compare single moves right on all four rungs too.
- O4 together: if no rung hurts, the hardest rung breaks because the things add up, and no single one may be blamed.
Limits: different machines on each rung (6 a rung, 20 files each), so give scores per machine. One model, one question type.

### Notes beside those marks, written 27 Dec 2026, 14:10 IST, before I had seen any of these answers (the run may already have been going)
The marks above are copied unchanged. The rungs checked against packs.py, ladder.py and the machine files:
- size-big: right. It also has 72 rules in all instead of 40, still 8 a state.
- checks-16: right as a target. After rules that never matter were trimmed, the machines have 77 to 80 rules, 15.4 to 16 a state. One rule in four also has three conditions, where the middle rung stops at two. So this rung is "more and slightly longer rules".
- memory-2: a slip. "2" is a level, not a count. Level 1 is marks only. Level 2 is marks plus a running total plus a hold counter, so three kinds instead of one. It is also a weak dose: only about 4 to 13 of the 76 or so conditions a machine use the new kinds, and in gensets-memory-2-0 none uses the hold counter. NOT SHOWN here would say little about memory in general.
- exc-3: right. Half of the rules have an exception, as on the middle rung, and each of those is now a chain of three.
- Middle rung numbers: right (113 of 120, single moves 99%). "Read every fact right" is right too, 2,880 of 2,880, but that was the facts arm. In "next" the model reads and walks in one go, so a slip there can still be a reading slip.

Where the marks could mislead:
- O1 on size-big: length alone would give about 106 of 120 (113/120 squared, 12 steps for 6), already under the 108 line. So BENDS on size-big says nothing by itself. Read O3 first.
- O2 needs 99 files or fewer to say HURTS (two-sided Fisher against 113). A rung whose true score is 85% would be caught only about 1 time in 4, 80% about 4 in 5, 75% nearly always. So NOT SHOWN means "no big harm seen".
- O2 also treats 120 files as independent, but 20 share a machine. If one or two machines carry a HURTS, say so and call it shaky.
- O3 "clearly below" had no number. Fixed here: 92 files or fewer on size-big (likelihood-ratio test against the middle rung's own rate squared, chance under .05). From 93 up: "it is the number of steps".
- O4 goes too far. If no rung hurts, that fits "the things add up", but it doesn't prove it: small harms can hide under O2, and things can also make each other worse. The fair words are "no single one was shown to be enough".
- An extra reading, not a mark: add up how many points of single moves each rung loses against the middle one. The hardest rung with plain facts lost about 8 points (91% against 99%). If the four losses add up to about 8, they simply add. If the sum is under 4, the things seem to make each other worse together. The hardest rung there had no notes and these four do, so this is rough.

## One hard thing at a time, Snap: verdict (run 27 Dec, 3,600 calls, no errors, about $0.13)
From laptop/results-one-thing-snap.txt. Files right of 120, "next", middle rung 113: size-big 113, memory-2 119, checks-16 102, exc-3 70. Single moves 100, 100, 97 and 90%, middle rung 99%.
- O1: size-big HOLDS, memory-2 HOLDS, checks-16 BENDS (102), exc-3 BENDS (70, the line for BREAKS is 60).
- O2: exc-3 HURTS (chance far under .0125). checks-16 NOT SHOWN: 102 against 113 has chance .03, and the mark asks for under .0125, so 99 or fewer. It's the one to look at next, not one to clear. size-big and memory-2 NOT SHOWN, and neither lost a file.
- O3: size-big got 113, far over my line of 92 and even over the 106 that length alone would give. So neither the bigger machine nor the extra steps cost anything we can see here.
- O4 doesn't apply, because one thing hurts. The things don't need each other to do harm: long exception chains are enough.
- Extra reading, not a mark: single moves lost against the middle rung are about 0, 0, 2 and 9 points, about 11 together. The hardest rung with plain facts lost about 8. So nothing suggests the things make each other worse. Exceptions alone, over 12 steps instead of 6, would give about 41 of 120 (70/120 squared), and the hardest rung with plain facts got 52. So long exceptions plus twice the steps are enough to explain the hardest rung. This is arithmetic, not a test.
Is the exc-3 harm spread? Yes. By machine 10, 17, 12, 11, 7, 13 of 20, where the middle rung averages about 19. Five of six are at 13 or lower. Only coldchain 1 (17) is close to the middle rung. Without the worst machine it is still 63 of 100.
Against today's code: 70 to 79. Code is ahead on four of the six machines (18, 18, 16 and 10 against 10, 17, 12 and 7), Snap on two (11 and 13 against 6 and 11). Pairs weren't printed, so "behind code" isn't tested yet. The fix test prints them.
What it can't say: whether depth itself or our wording ("that exception itself does not count if") does the harm. The fix test asks that. The marks are in fix/MARKS_FIX.md.
memory-2 is a weak dose, as noted before the scores, so "memory doesn't matter" is not shown.
N5 again: four nested levels stay unbuilt. The fix test says more, for less.

## The fix test, Snap: verdict (run 27 Dec, 1,512 calls, no errors, about $0.06)
From laptop/results-fix-snap.txt, against fix/MARKS_FIX.md. Files right of 120: old 70, named 88, plain 107, today's code 79. Single moves 90.1, 93.5 and 97.1%.
- X1 does it help? Both HELP. named saves 32 files and spoils 14 (chance .011), plain saves 40 and spoils 3 (chance under .0001).
- X2 is it a fix? named: PART OF A FIX (88). plain: PART OF A FIX. It got 107 and the line is 108. One file short is short, so the mark stands.
- X3 names, or just losing the "unless"? plain is clearly ahead of named, 26 files to 7 (chance .001). So names don't add anything here, they cost. named is also the longest text (1,075 tokens a call against 924), so length may be part of why it's behind plain.
- X4 is it worth using? plain against today's code: 35 files to 7 (chance under .0001). MET. named against code isn't shown (25 to 16).
- X5 is it spread? plain goes up on 6 of 6 machines (20, 20, 16, 19, 16, 16 against 10, 17, 12, 11, 7, 13). named goes up on only 4 of 6, so by the mark its gain is shaky.
- X6 is the ruler steady? 72 of 72 single picks are the same. MET.
Our guess was about 95 for both. Too low for plain, too high for named.
Length is not the reason plain wins over old: 924 tokens a call against 919.
Where the moves go wrong: with an exception in play, old 30% of moves wrong, named 19%, plain 7%. With none in play, under 1% in all three (1, 1 and 4 wrong moves). So the harm sits in the exceptions, and the rewrite takes most of it away.
Seen afterwards, not a mark: plain's 107 is not clearly below the middle rung's 113 with exceptions one deep (other machines).
Old against today's code is now tested: 23 files to 32, chance .28. So "Snap is behind today's code on deep exceptions" is not shown. Say "no better than".
What it can't say: that this works on bigger rules or other models. Both wordings are ours.

## Verdicts on runs 10 and 11, 27 Dec 2026, 15:20 IST. Marks: MARKS_READS_EVERYWHERE.md and hard/MARKS_HARD.md
Run 10, model reads, code decides, against word lists (pairs only one side right): size-big 117 of 120 against 58 (61-2), checks-16 119 against 66 (54-1), memory-2 120 against 87 (33-0), exc-3 118 against 79 (41-2), extreme 49 of 80 against 14 (36-1).
- R1: HOLDS on the first four. Extreme BENDS. Messy 106 of 120 BENDS, two under the line.
- R2: BETTER on all five.
- R3: BETTER, 118 against 70 (50-2). Our guess of near 120 was right.
- R4: facts ahead of next, 106 against 91 (19-4, chance 0.003), and of rules, 106 against 94 (16-4, chance 0.012). Both met, so on messy notes code should decide.
- R5: a look only, 61%, above our guess of no more than 50%.
Run 11, hardest rules rewritten: Y1 HELPS (33 to 58, 33-8). Y2 HELPS (52 to 105, 54-1). Y3 CARRIES OVER. Y4 MOST (54 of 68). Y5 CODE SHOULD STILL DECIDE (58 against 84, 9-35). Y6 BETTER than word lists (40-8). Y7 notes BREAKS (58, line 60), facts BENDS (105, line 108). Y8 not shaky, six of six up in both. Y9 steady, 72 of 72. Our guesses, 50 and 74, were too low.

## Nemotron on the laptop: verdicts, 27 Dec 2026, 17:40 IST. Marks: second/MARKS_SECOND.md and last/MARKS_LAST.md
From the Mac session's printout (results_last.txt, ALL DONE 17:22 IST). Raw answers are in rule-ladder-answers-final.zip on the Mac, not scored again here yet.
- Z1 HURTS: old wording 24 of 60 (line 44). Z2 HELPS: rewritten 58 of 60, pairs 34-0. Z3 THE FINDING HOLDS ON TWO MODELS. Z4 a fix here (line 54). Z5 spread: all six machines go up. Our guesses were 32 and 50.
- N1 BETTER: reads 57 of 60 against old wording 24, pairs 33-0. Against the rewritten rules 57 and 58, no difference seen.
- N2 BETTER: messy, reads 83 of 120 against word lists 34, pairs 53-4. Level BENDS. Behind Snap as reader, 4-27.
- N3 NOT SHOWN: on 40 shared messy files reads 32, picks the move 31 (4-3).
- N1 and N2 both BETTER, so by our mark the framework is SHOWN ON TWO MODELS. Not on Nemotron: the hardest level, long chains, many rules.
