# Trials for the author's own idea (decision models in place of chained business rules)
All rules below were written before any result. Invented rules and public data only. No employer or client code, names or logic is used.

## G1. Exact chained rules: does a model ever need to be asked at run time?
Invented domain: a bike-hire shop billing hires in order, with a running weekly cap and loyalty state. Prose rules only.
(a) A frontier model turns the prose into code once. Hidden test: 5,000 random customers against my own reference.
(b) The same model, given the same prose, answers 40 customers directly, with no code and no tools.
(c) Three later change requests go to (a) as prose edits. Hidden test again after each, also counting customers whose result changed although the change doesn't concern them.
"Models should run exact rules" is DEAD if (a) is at least 99.9% right and (b) is not better. Limit: a frontier chat model that may think, not a one-pass decision model, so (b) is an upper bound.

## G2. Unattended batch: does the fallback choice matter?
Public answers with odds from Jev and Microsoft-Decision-1 on 400 records with 5 linked questions each (typed-decisions). Labels are the data set's own and synthetic. Split records in half: first half only for defaults, second half scored, 200 splits. Cut-off 0.8.
Ways: accept everything; fixed default when unsure; second model when unsure; hold the record when unsure; accept only when both models agree, else hold; second model, then hold if that is unsure too.
Count per 100 records: delivered fully right, delivered with an error, not delivered.
The fallback idea is DEAD if no way that delivers every record cuts records with an error by at least 20% against accepting everything, AND no holding way gets errors among delivered records under half of accept-everything while still delivering at least 50 of 100.
Also report how often a record is fully right against what five independent answers would give.

## G3. Do real apps already hand exact rules to decision models?
Read the questions in the 39 applications from E5. Mark an application if at least one question can be settled exactly by code from fields the program already has (number, date, count, list membership), which the maker of Jev says to keep in code.
Worth a study if at least 8 of 39 do it. Under 4 of 39: nobody does it, so "which rules should move" is a question about a mistake nobody makes.
G2 RESULT (Jev right on 75% of single questions here): accept everything 71 of 100 records with an error; default 82; second model 69 (3% fewer, needed 20%); hold: only 3 delivered; both agree: 36 delivered, 45% of them wrong; second then hold: 15 delivered, 34% wrong. By the rule, the fallback idea is DEAD on this data. Caution: synthetic labels, hard questions. Records fully right 29%, against 24% if errors were independent.
G3 RESULT: word search over all question texts, then reading the hits: about 3 of 39 applications ask something code could settle exactly (a numeric limit, a price floor, totals that don't match). Under 4: nobody much makes this mistake. Limit: search by words, not every question read.
G1 RESULT: code written once from prose: 5,000 of 5,000 right, and again after each of three changes, with 0 of 5,000 changed by mistake. The same model answering directly: 40 of 40 right. Direct answers are not better, so running exact rules through a model at run time is DEAD by the rule. The reference and the prose are both mine and the rules are clear, so this is a friendly test. Model: a large Claude model

## G4. Pivot: are developers already swapping hand-written rules for decision models? (written before counting)
Search public commit messages and pull requests that name a decision model and say they replace or drop regex, keyword, heuristic, if/else or rule code. Then open the change itself in the applications already cloned (E5 set) with git history.
Mark each real swap: what kind of rule left (word matching / exact condition / scoring heuristic), what happened to the old code (deleted / kept as fallback / runs first / runs beside), any before-and-after comparison.
GO if at least 100 distinct repositories show up by search and at least 14 of 20 read in random order are real swaps or additions beside a rule. STOP under 40 repositories or under 8 of 20.
G4 FIRST RESULT: the loose search is nearly all noise (1 or 2 real of 30 read). After a local filter on wording: 56 repositories; of the first 20 read in random order about 9 are real swaps or a model added beside a rule. Neither GO nor STOP. One more pass with exact phrases, same marks, before deciding.
G4 SECOND RESULT (exact phrases, not every query finished when read): 346 repositories pass the wording filter. First 20 in random order: 13 real swaps or a model placed beside a hand-written rule, one short of the 14 set for GO. All 60 read: 39 (65%). So NARROW MISS on the second bar, first bar passed (346 against 100).
Among the 39: old rule kept as the fallback 21, old rule runs first or beside 6, old rule gone 12. The searches included the word "fallback", so these shares are tilted and are not rates. Two of the 60 went the other way (back to fixed rules or away from the model). Read from titles and descriptions only, one reader.

## G5. Can the key labels be read from the code change? (rule written before opening any change)
24 changes that looked like real swaps from their descriptions. WORKABLE if at least 80% give a clear answer to "when does the old rule or other net step in: model down, model unsure, both, none"; under 60% means programs must be run or developers asked.
Result: clear in 20 of 24 (83%), passes. But on a strict definition (a hand-written rule existed BEFORE the change) only 15 of 24 are swaps; the rest are new features with a model, or a model replacing another model. So descriptions over-count: about 40% of the 60 read, not 65%.
Where the old rule is kept as the net (7): steps in only when the model is down 4, also when it is unsure 3. Tiny sample, chosen by wording, my labels only.

## G6. Can swaps be collected without searching on wording? (written before running)
Take the apps found by model use (E5), find the change that first added the model, and see whether hand-written rules for the same decision stood in the code just before.
Usable as the main source if at least 15% of the apps are strict swaps.

## G7. Is the old rule a good net for unsure cases? (written before running)
Public results in decision-flow (MIT): 500 support messages, keyword rules against models. On messages where the model is unsure (top odds under 0.8), compare model, old rule, small trained classifier, a second model, a plain LLM. No stop rule: the paper must make sense whichever wins.

G6 result: 34 of 39 histories read by script; 15 can't be judged (whole project in one commit); of 19 left at most 3 swaps (one says so itself). Not usable as the main source. Main source = neutral-word search.
G7 result (top odds under 0.8): Jev right 22/37, old rules 19/37, small trained 24/37, other model 20/37, LLM 24/37. pplx 21/45 vs rules 19/45. mercury 21/42 vs rules 28/42. Old rule is no clear rescue. Data is LLM-written with the writer's own labels.
Licences: 14 of 24 opened projects have no top-level licence file.

## G8. Neutral search and the intricate cases (26 Dec)
85 searches, 6,968 changes, 462 projects pass the filter (319 through neutral words), 140 use a hard-rule word (state machine, decision table, eligibility, underwriting...) near the model.
40 random projects opened (20 neutral, 20 from the first list): 5 strict swaps (12%, about 5 to 26%): neutral 3 of 20, first list 2 of 20. So the earlier "4 in 10" was too high, because those 24 were picked as likely. 120 swaps are out of reach; 50 to 80 is realistic.
All 20 strict swaps so far (15 + 5) replace words, patterns or small point scores. None hands over a multi-step flow or a big rule engine.
16 projects with hard-rule words opened: 0 hand a big rule engine to a decision model. What they do instead: the exact rules stay in charge and the model feeds them one signal, or rules win. One team measured both on 87 messages: rule engine 97% routed right, Jev 91%, and kept the rules (querydesk-orchestrator). One replaced an extractor and rule engine with a language model, not a decision API (jipiti-hjb).
Two more went the other way: a plan to replace the Jev router with a pattern check after the two agreed on 690 of 691 turns (wisp, from its description), and rules put ahead of the model (sortify, from its description).
