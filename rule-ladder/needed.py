"""How good must one step be? Wrong moves are thrown in at random; no model is used."""
import json, glob, random
from ladder import *
def go(m, r, p, rng):
    st = start(m)
    for ev in r["events"]:
        st = before(m, st, ev); _, x = step(m, st["state"], ctx_of(st, r["fields"], ev)); mv = m["moves"][st["state"]]; a = x["do"]
        if rng.random() > p and len(mv) > 1: a = rng.choice([z for z in mv if z != a])
        st = advance(m, st, r["fields"], ev, a)
    return st["state"] == r["end"]["state"] and st["marks"] == r["end"]["marks"]
rng = random.Random(1); print("share of whole files right, if each step is right with chance p"); print(f"{'rung':14s}" + "".join(f"{p:>8}" for p in (.999, .99, .97, .95, .9, .84)))
for c in CELLS:
    D = [(json.load(open(f)), json.load(open(f.replace("machines", "data")))["test"]) for f in sorted(glob.glob(f"machines/*-{c}-?.json"))]
    row = []
    for p in (.999, .99, .97, .95, .9, .84):
        k = n = 0
        for m, T in D:
            for r in T:
                for _ in range(10): n += 1; k += go(m, r, p, rng)
        row.append(k / n)
    print(f"{c:14s}" + "".join(f"{x:8.0%}" for x in row))
