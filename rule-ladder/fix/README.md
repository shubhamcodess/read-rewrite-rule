# The fix test: exceptions inside exceptions, rewritten by a program

Snap got 113 of 120 files right when rules had one exception, and 70 when exceptions had exceptions of their own. Here the same rules are written in two other ways. This folder uses the kit's `run.py` one level up, unchanged, reads the old answers from `../runs/`, and writes only to `fix/runs/`.

From inside this folder, one batch at a time:

1. `python3 fix.py again --model subq-snap-1.3`
2. `python3 fix.py named --model subq-snap-1.3`
3. `python3 fix.py plain --model subq-snap-1.3`
4. `python3 fix.py score subq-snap-1.3 | tee results_fix.txt`

If a batch stops, the same line carries on. Line 4 calls no model.

`rewrite.py`: the program that rewrites the rules, and a check that nothing changed. `named/` and `plain/`: what it wrote. `MARKS_FIX.md`: pass marks, written before any answer.
