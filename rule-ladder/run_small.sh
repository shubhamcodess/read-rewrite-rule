#!/bin/sh
# The small run: 120 fixed files (40 easy, 40 middle, 40 with messy notes). Safe to stop and start again: finished files are skipped.
#   sh run_small.sh              on this computer: Nemotron 3.5 Decision 8B, then the rule-by-rule question for tev1:4b
#   sh run_small.sh snap-check   hosted: SubQ Snap 1.3 on 15 of the 120 files, to see that everything works. No verdict.
#   sh run_small.sh snap         hosted: SubQ Snap 1.3 on all 120 files
#   sh run_small.sh gemini       hosted: gemini-decision-2 on all 120 files (key in GEMINI_API_KEY)
#   sh run_small.sh fake         no model at all, checks the kit
# Snap's key: ~/.config/rule-ladder/key.env or DECISION_API_KEY. The local run and a hosted run can go at the same time.
set -e
C="--cells all-easy,mid,text-messy"; N=nemotron-3.5-decision:8b-nvfp4; W=${1:-local}; OUT=results_small_$W.txt
ask()   { M=$1; SET=$2; shift 2; for arm in "$@"; do python3 run.py --model $M --arm $arm --sample $SET $C; done; }
score() { python3 run.py --score --sample $1 --only "$2" > $OUT.part; mv $OUT.part $OUT; cat $OUT; }
case "$W" in
  local)      ask $N small next; score small $N; ask $N small rules facts; ask tev1:4b small rules; score small "" ;;
  snap-check) ask subq-snap-1.3 check next rules facts; score check subq ;;
  snap)       ask subq-snap-1.3 small next rules facts; score small subq ;;
  gemini)     ask gemini-decision-2 small next rules facts; score small gemini ;;
  fake)       for arm in next rules facts; do python3 run.py --fake --arm $arm --sample small $C; done; score small fake ;;
  *)          echo "Use: sh run_small.sh, or with snap-check, snap, gemini or fake"; exit 1 ;;
esac
echo "saved in $OUT"
