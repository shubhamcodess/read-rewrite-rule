# The fix test on a second model

Same rules, files and rewriting program as `../fix/`, now for a model that runs on this computer. Uses the kit's `run.py` one level up, unchanged, only reads `../runs/` and `../fix/runs/`, and writes only to `second/runs/`.

From inside this folder, one at a time, after the small run has ended:

1. `python3 second.py old --model nemotron-3.5-decision:8b-nvfp4`
2. `python3 second.py plain --model nemotron-3.5-decision:8b-nvfp4`
3. `python3 second.py score nemotron-3.5-decision:8b-nvfp4 | tee results_second.txt`

If a batch stops, the same line carries on. `MARKS_SECOND.md`: pass marks, written before any answer.
