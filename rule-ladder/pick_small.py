"""Picks the fixed sample for the small run: 40 files on each of three rungs, spread over the six machines of a rung.
The choice uses only file names and a fixed seed, never an answer."""
import json, glob, random
out = {}
for cell in ("all-easy", "mid", "text-messy"):
    ms = sorted(f for f in glob.glob("machines/*.json") if json.load(open(f))["cell"] == cell); rng = random.Random("small-" + cell)
    more = set(rng.sample(ms, 40 - 6 * len(ms))); ids = []
    for f in ms:
        test = [r["id"] for r in json.load(open("data/" + f.split("/")[1]))["test"]]; ids += sorted(rng.sample(test, 7 if f in more else 6), key=lambda x: int(x.split("#")[1]))
    out[cell] = ids
json.dump(out, open("sample_small.json", "w"), indent=1); print({c: len(v) for c, v in out.items()})
# 15 of the 120 for the working check: 5 a rung, each from another machine
check = {}
for cell, ids in out.items():
    rng = random.Random("check-" + cell); by = {}
    for i in ids: by.setdefault(i.split("#")[0], []).append(i)
    check[cell] = [rng.choice(by[m]) for m in sorted(rng.sample(sorted(by), 5))]
json.dump(check, open("sample_check.json", "w"), indent=1); print({c: len(v) for c, v in check.items()})
