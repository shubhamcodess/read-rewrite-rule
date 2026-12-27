# The nested test: rules that depend on other rules

A rule can say "if the file counts as 'Cedar'", and 'Cedar' is worked out from other checks, or from other findings. This folder uses the kit's `run.py` one level up, unchanged, and writes only to `nested/runs/`.

From inside this folder, one batch at a time:

1. `python3 nest.py nested --model subq-snap-1.3 --arm next`
2. `python3 nest.py given --model subq-snap-1.3 --arm next`
3. `python3 nest.py nested --model subq-snap-1.3 --arm rules`
4. `python3 nest.py given --model subq-snap-1.3 --arm rules`
5. `python3 nest.py score subq-snap-1.3 | tee results_nested.txt`

If a batch stops, the same line carries on. Line 5 calls no model.

`MARKS_NESTED.md`: pass marks, written before any answer. `FORMAT_NESTED.md`: how the machines are stored. `make_nested.py`: how they were made. `findings.py`: what a finding is.
