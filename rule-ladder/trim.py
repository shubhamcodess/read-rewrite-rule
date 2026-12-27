"""Drops rules that never decide and exception levels that never matter, checked on 3,000 invented files per machine."""
import json, glob, random
from multiprocessing import Pool
from ladder import *
def one(fn):
    m = json.load(open(fn)); P = PACKS[m["pack"]]; rng = random.Random("trim" + m["id"]); cut = 0
    pool = [record(rng, P, m["facts"], m["steps"]) for _ in range(3000)]
    for _ in range(4):
        hit, flip = {}, {}
        for rec in pool:
            st = start(m)
            for ev in rec["events"]:
                st = before(m, st, ev); c = ctx_of(st, rec["fields"], ev); s = st["state"]; i, r = step(m, s, c); hit[s, i] = 1
                for j, q in enumerate(m["rules"][s][:i + 1]):
                    if q["unless"] and all(holds(a, c) for a in q["if"]):
                        full = exc_true(q["unless"], c)
                        for d in range(len(q["unless"])):
                            if exc_true(q["unless"][:d], c) != full and exc_true(q["unless"][:d + 1], c) == full: flip[s, j, d] = 1
                st = advance(m, st, rec["fields"], ev, r["do"])
        n = 0
        for s in m["states"]:
            keep = []
            for i, r in enumerate(m["rules"][s]):
                if (s, i) not in hit and r["if"]: n += 1; continue
                for d in range(len(r["unless"])):
                    if (s, i, d) not in flip: r["unless"] = r["unless"][:d]; n += 1; break
                keep.append(r)
            m["rules"][s] = keep; m["moves"][s] = [a for a in m["moves"][s] if any(r["do"] == a for r in keep)]
        cut += n
        if not n: break
    m["trimmed"] = cut; m["left_weak"] = n; json.dump(m, open(fn, "w"), indent=1); return m["id"], cut, n
if __name__ == "__main__":
    with Pool(4) as p: R = p.map(one, sorted(glob.glob("machines/*.json")))
    print("machines", len(R), "cut", sum(r[1] for r in R), "still weak", sum(r[2] for r in R), [r for r in R if r[1]])
