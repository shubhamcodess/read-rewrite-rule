# The rule ladder

Invented business rule programs, from easy to very hard, to test one thing: how far can the decision step of a big, chained rule program be handed to a decision model before plain code is better, and who decides when the model is unsure?

Everything here is made up. No company's rules, code or names are in it.

## What's inside
- `machines/`: 83 rule programs in two invented domains (claims on chilled freight, closing generator hire jobs). 15 rungs, from 9 rules and 3 steps to about 240 rules and 30 steps. One is written by hand so that its rules make business sense.
- `data/`: 1,660 test files (12,720 decisions) and 830 practice files, each with the right path and the right end.
- `prose/`: the same rules in plain English. `changes/`: 27 change requests.
- `snips_*.json`: the note snippets, clear, messy, false and unclear. `words.py`: a developer-style word list reader, written from the practice snippets only.
- `run.py`, `score.py`, `run_all.sh`: the test and its scoring. `check2.py`: a second checker written separately from `FORMAT.md`.
- `pilot/`: the first test with a big chat model (a large Claude model). It isn't a decision model.
- `RULES_H.md`: pass marks written before the tests, and results.

## Run it on a Mac
You need Python 3.10 or newer and Ollama 0.35 or newer. No other packages.

1. Check the kit without any model: `python3 run.py --fake --arm next --limit 20`
2. Get a small decision model (about 4.5 GB): `ollama pull tev1:4b`
3. Quick look: `python3 run.py --model tev1:4b --arm next --cells mid --limit 5`. The last line shows how long 5 files (30 decisions) took. The full run asks for about 30,000 decisions, and repeated questions are remembered.
4. Everything: `sh run_all.sh tev1:4b`. You can stop it and start it again.
5. Send back `results.txt` and the `runs` folder.

## The small run
120 fixed files: 40 easy, 40 middle, 40 with messy notes.

- `sh run_small.sh`: on this computer, Nemotron 3.5 Decision 8B, then the rule-by-rule question for tev1:4b.
- `sh run_small.sh snap-check`: SubQ Snap 1.3 on 15 of the files, to see that it works. No verdict.
- `sh run_small.sh snap`: SubQ Snap 1.3 on all 120 files.

The local run and the Snap run can go at the same time. Each writes its own results file, for example `results_small_local.txt`.

**Snap's key** is read from the environment variable `DECISION_API_KEY` or from `~/.config/rule-ladder/key.env`. It is sent only to https://api.subq.ai, never to the local model, and is never printed or saved. Every hosted call asks for `store: false`. The kit shows tokens and an estimated cost at the end. `sh run_small.sh gemini` works too, with a key in `GEMINI_API_KEY`.

## The ways to decide
- today's code: rules in code, notes read by word lists (scored without a model)
- `--arm facts`: the model only reads the notes, code walks the rules
- `--arm next`: code keeps the state, the model picks the next move
- `--arm rules`: the model says yes or no for each rule, code takes the first yes
- `--arm alone`: the model gets the whole file and all rules at once
- `--unsure words`, `second` or `park`: who decides when the model's best odds are under `--cut`

## Known limits
- The rules on most rungs are random on purpose, so that a model can't guess them. They don't read like a real policy.
- The notes were written by an AI model and checked by the same kind of model. People still have to check them.
- Code is the reference, so rules in code are right by design. What can go wrong in code here is reading the notes and changing the rules.
