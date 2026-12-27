# Lab book: every run in one place
Kept by the coordinator. Started 27 Dec 2026, 14:52 IST. Times are IST. RULES_H.md holds the marks and verdicts in full; this page is the index. Costs at the list price of $0.04 per million tokens.

Decision models used: tev1:4b (Ollama, laptop), nemotron-3.5-decision:8b-nvfp4 (Ollama, laptop), subq-snap-1.3 (hosted, size not published). A large chat model (a large Claude model) was tried on part of the kit; it is not a decision model.

| # | When | Model | What | Files | Calls | Cost | Marks written before? | Scores | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 26 Dec 17:10 to 27 Dec 00:49 | tev1:4b | full kit | all rungs | see file | local | yes | laptop/results-tev1-4b.txt | behind code on every rung when it picks the step |
| 2 | 27 Dec 12:23, still running | nemotron 8b | small run | 120 | - | local | yes | first question in: laptop/results-small-nemotron-next.txt | almost level with Snap on the first question (40, 37, 31 of 40) |
| 3 | 27 Dec 12:24 | snap | working check | 15 | 208 | $0.006 | no verdict by design | results-small-snap.txt (part of run 4) | works |
| 4 | 27 Dec 12:26 | snap | small run | 120 | 1,454 more | $0.041 | yes | laptop/results-small-snap.txt | reads messy notes far better than word lists |
| 5 | 27 Dec 12:31 | snap | big run: hardest, plain facts, rest of middle | 320 | 7,197 | $0.373 | yes, MARKS_BIG_SNAP.md | laptop/results-big-snap.txt | breaks on hardest, holds on middle |
| 6 | 27 Dec 12:53 | snap | hardest without notes | 120 | 2,880 | $0.209 | yes, twin/MARKS_TWIN.md | laptop/results-twin-snap.txt | mostly the rules, not the notes (on the line) |
| 7 | 27 Dec 13:40 | snap | nested rules, 1 and 2 levels | 80 | 1,920 | $0.082 | yes, nested/MARKS_NESTED.md | laptop/results-nested-snap.txt | shallow nesting doesn't break it |
| 8 | 27 Dec 14:09 | snap | one thing harder at a time | 480 | 3,600 | $0.127 | yes, MARKS_ONE_THING.md | laptop/results-one-thing-snap.txt | exceptions 3 deep hurt |
| 9 | 27 Dec 14:46 | snap | the same rules reworded by a program | 120 | 1,512 | $0.060 | yes, fix/MARKS_FIX.md | laptop/results-fix-snap.txt | plain and/or 107 of 120, part of a fix |
| 10 | 27 Dec 14:59, started | snap | AI reads, code decides, on every level (plus the other 80 messy files, all arms) | 640 | 7,479 | $0.131 | yes, MARKS_READS_EVERYWHERE.md | laptop/results-reads-and-hard-snap.txt | clear notes 98 to 100%; messy 106 of 120 BENDS; extreme 49 of 80 BENDS; better than word lists on all five levels; R4 messy: ahead of next 19-4 (0.003) and rules 16-4 (0.012), both met |
| 11 | after run 10 | snap | hardest rules rewritten by a program | 120 | 2,952 | $0.178 | yes, hard/MARKS_HARD.md | laptop/results-reads-and-hard-snap.txt | notes 33 to 58, facts 52 to 105: CARRIES OVER, MOST repaired, CODE SHOULD STILL DECIDE, notes still BREAKS |
| 12 | 27 Dec 15:40, started | nemotron 8b | deep exceptions old and plain; reads + code decides on exc-3 (60) and messy (120) | 60 to 120 | - | local | yes, second/MARKS_SECOND.md and last/MARKS_LAST.md | results_last.txt on the Mac | waiting |
| 13 | 27 Dec 15:40, started | snap | the program written by hand, all three ways | 20 | 720 | $0.023 | yes, last/MARKS_LAST.md | laptop/results-savant-and-hand-written.txt | BREAKS: reads + code decides 8 of 20, next 8, rules 9, word lists 1 |
| 14 | 27 Dec, after 13 | savant 1.4 (ordinary language model) | reads messy notes, code decides | 120 | 720 | $0.092 | yes, last/MARKS_LAST.md | laptop/results-savant-and-hand-written.txt | 100 of 120; against Snap's 106 NOT SHOWN (5-11, chance 0.21); so the advice is about models that read, not decision models only |
| 15 | 27 Dec 15:38 | no model: a small text classifier | reads notes, code decides | all with notes | 0 | 0 | yes, last/MARKS_LAST.md | messy 31 of 120, middle 43, hardest 21 | no better than word lists (34, 83, 26); little to learn from |

Snap for runs 3 to 11 and 13: 29,922 calls, about $1.23. Savant: 720 calls, $0.092.

## The story so far, in one line each
1. When facts sit in messy notes, the AI reads them far better than word lists.
2. On middle-size rules the AI can read and walk the whole chain.
3. On the hardest rules it breaks, and "AI reads, code decides" is clearly better.
4. Length, memory and shallow nesting are not what breaks it. Exceptions inside exceptions are.
5. A small program that rewrites those rules repairs most of it.
6. Being sure doesn't protect: on the hardest files 7% to 9% of sure moves were wrong.

## What went against us, kept for the paper
- The hand-written program broke Snap in every way of dividing the work (8, 8 and 9 of 20).
- An ordinary language model reads about as well as the decision model.
- The learned text reader did worse than we guessed (31, guess 45).
- tev1:4b missed its mark on messy notes (33% against 28%).
- Our guess for the nested test was too gloomy.
- The fix missed its own line by one file (107, the line was 108).
- The notes-or-rules split on the hardest files sits exactly on our line.

## Holes to close before the paper
- Raw answers for runs 1 to 9 are in laptop/rule-ladder-answers-2.zip (it holds the first zip's files too) and were scored again: same results. Runs 10 and 11 are in laptop/rule-ladder-answers-2.zip and score the same, except run 11 with plain facts (105 of 120): its raw file hard/facts/runs/ is still only on the Mac.
- Only Snap has had runs 5 to 9. One strong model isn't "decision models".
- All rules are invented and all notes were written by an AI. A person still has to check some.
- 20 real rule swaps read, about 120 planned. The 40-case sheet isn't filled in.
- Snap's terms: no ban on publishing results found, but using its name needs written consent (section 19). Ask, or write "a hosted decision model".
- Nemotron's seconds a file don't count: another model shared the laptop's memory.

## Seen afterwards: which records should a person check? (27 Dec 2026, no model call, no marks)
`fragile.py`, saved Snap facts. A fact is doubtful under a limit on confidence. Sending only records whose end changes when one doubtful fact is flipped, limit 0.95: messy 36 of 120 sent, 12 of 14 wrong ones caught, 82 of 84 of the rest right; hardest 55 sent, 31 of 36 caught, 60 of 65 right; largest 44 of 80 sent, 24 of 31 caught, 29 of 36 right. Sending every record with a doubtful fact: 101, 115 and 79 sent. Four limits tried (0.8, 0.9, 0.95, 0.99), all shown in the paper. Needs a fresh test.

## Run 12 finished: Nemotron 8B (27 Dec 2026, 17:22 IST)
Nested exceptions 24 of 60, rewritten 58, reads 57; middle, reads 40 of 40; messy, reads 83 of 120 (facts 89.4%). Verdicts in RULES_H.md. Qwen never answered anything: the reader for that test was Savant.
