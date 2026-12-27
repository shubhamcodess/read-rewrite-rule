# The hardest files without notes

Same machines, files, ids and right answers as the all-hard files. Only the notes are gone: each event shows its facts as a yes/no list. This folder uses the kit's own `run.py` one level up, unchanged, and writes only to `twin/runs/`.

From inside this folder, one batch at a time:

1. `python3 ../run.py --model subq-snap-1.3 --arm next`
2. `python3 ../run.py --model subq-snap-1.3 --arm rules`
3. `python3 ../run.py --score > results_twin.txt; python3 report.py >> results_twin.txt; cat results_twin.txt`

Each batch is 1,440 calls, 8 at a time. If one stops, the same line carries on. Batch 3 calls no model. In its score, the line "Today's code" must say 100%: there are no notes here, so that line is plain code with the facts given. `report.py` also reads the answers in `../runs`, without changing them, for the pairs and the scores per machine.

`MARKS_TWIN.md`: pass marks, written before any answer. `make_twin.py`: how the files were made.
