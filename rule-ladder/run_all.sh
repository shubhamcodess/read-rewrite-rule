#!/bin/sh
# Everything for one local model. Safe to stop and start again: finished files are skipped.
M=${1:-tev1:4b}
C=all-easy,mid,size-small,size-big,checks-3,checks-16,memory-0,memory-2,exc-0,exc-3,text-fields,text-messy,all-hard,sensible
set -e
python3 run.py --model $M --arm doubt
python3 run.py --model $M --arm facts --cells $C
python3 run.py --model $M --arm next --cells $C
python3 run.py --model $M --arm next --from-right --cells $C
python3 run.py --model $M --arm next --unsure words --cells mid,text-messy,all-hard
python3 run.py --model $M --arm next --unsure park --cells mid,text-messy,all-hard
python3 run.py --model $M --arm next --changed
python3 run.py --model $M --arm alone --cells all-easy,mid
python3 run.py --score | tee results.txt
