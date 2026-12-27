# The rewrite on the hardest files

The fix test took Snap from 70 to 107 of 120 files when a program rewrote exceptions inside exceptions as plain and/or. Here the same program rewrites the hardest rules, where Snap got 33 of 120. This folder uses the kit's `run.py` one level up, unchanged, reads the old answers from `../runs/` and `../twin/runs/`, and writes only inside `hard/`.

From inside this folder, one batch at a time:

1. `python3 hard.py again --model subq-snap-1.3`
2. `python3 hard.py notes --model subq-snap-1.3`
3. `python3 hard.py facts --model subq-snap-1.3`
4. `python3 hard.py score subq-snap-1.3 | tee results_hard.txt`

If a batch stops, the same line carries on. Line 4 calls no model.

`rewrite.py`: the program, with two lines added for counters. `plain/`: what it wrote. `facts/`: the same files without notes, copied from `twin/`. `MARKS_HARD.md`: pass marks, written before any answer.
