#!/bin/sh
# The last tests, unattended, from the kit's folder: sh last/run_last.sh. Safe to stop and start again.
set -e
N=nemotron-3.5-decision:8b-nvfp4; S=subq-snap-1.3; cp second/sample_half.json sample_half.json; mkdir -p second/runs last/runs
if [ "$1" = fake ]; then F=--fake; fi
echo "== Snap on the program written by hand"; for arm in next rules facts; do python3 run.py --model $S --arm $arm --cells sensible $F; done
echo "== Nemotron: finish the small run"; for arm in rules facts; do python3 run.py --model $N --arm $arm --sample small --cells all-easy,mid,text-messy $F; done
echo "== Nemotron: deep exceptions"; (cd second; for x in old plain; do python3 second.py $x --model $N $F; done)
echo "== Nemotron reads, code decides"; python3 run.py --model $N --arm facts --sample half --cells exc-3 $F; python3 run.py --model $N --arm facts --cells text-messy $F
echo "== A learned reader, no model"; python3 last/learned.py
echo "== An ordinary chat model reads"; if [ -z "$F" ]; then ollama stop $N || true; fi; python3 last/chat_reader.py qwen3.5:9b $F || echo "THE CHAT MODEL STEP FAILED, the rest goes on"
echo "== Scores"; (python3 last/report.py; echo; cd second; python3 second.py score $N; cd ..; python3 run.py --score --sample small --only nemotron) > results_last.txt
if [ -z "$F" ]; then ollama stop qwen3.5:9b || true; rm -f answers-final.zip; zip -qr answers-final.zip runs twin/runs nested/runs fix/runs hard/runs hard/facts/runs second/runs last/runs results*.txt */results*.txt *.log -x '*fake*'; fi
echo "ALL DONE"
