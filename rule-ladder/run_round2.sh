#!/bin/sh
# Round 2. Safe to stop and start again: finished files are skipped.
# First argument: a second decision model. The old model only gets the new arm, "rules".
M=${1:-nimble}; OLD=${2:-tev1:4b}
C=all-easy,mid,text-fields,text-messy,all-hard,sensible
set -e
python3 run.py --model $M --arm facts --cells $C
python3 run.py --model $M --arm next --cells $C
python3 run.py --model $M --arm rules --cells $C
python3 run.py --model $M --arm doubt
python3 run.py --model $OLD --arm rules --cells $C
python3 run.py --score | tee results2.txt
