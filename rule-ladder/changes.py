"""Three change requests for some machines: a new limit, a new exception, a new rule. Each is applied on its own."""
import json, glob, random, os
from ladder import *
os.makedirs("changes", exist_ok=True); out = []
for f in sorted(glob.glob("machines/*-0.json")):
    m = json.load(open(f))
    if m["cell"] not in ("mid", "all-hard", "text-messy", "checks-16", "sensible"): continue
    P = PACKS[m["pack"]]; T = json.load(open(f"data/{m['id']}.json"))["test"]; cell = {**CELLS[m["cell"]], "exc": 0}; rng = random.Random("chg" + m["id"])
    old = [run(m, r) for r in T]
    for kind in ("limit", "exception", "rule"):
        for _ in range(4000):
            n = json.loads(json.dumps(m)); s = rng.choice(n["states"]); R = n["rules"][s]; i = rng.randrange(len(R) - 1)
            if kind == "limit":
                nums = [a for a in R[i]["if"] if a["t"] == "num"]
                if not nums: continue
                a = rng.choice(nums); v = [x[5] for x in P["nums"] + P["ev_nums"] if x[0] == a["f"]][0]; new = rng.choice([x for x in v if x != a["v"]]); a["v"] = new
            elif kind == "exception":
                if R[i]["unless"]: continue
                R[i]["unless"] = [atom(rng, P, cell, m["facts"])]
            else: R.insert(i, rule(rng, P, cell, m["facts"], n["moves"][s], False)); 
            res = [run(n, r) for r in T]; ch = sum(a[0]["state"] != b[0]["state"] or a[0]["marks"] != b[0]["marks"] for a, b in zip(old, res)); 
            if 2 <= ch <= 10: break
        else: print("none", m["id"], kind); continue
        n["id"] = f"{m['id']}~{kind}"; n["ends"] = [dict(state=r[0]["state"], marks=r[0]["marks"]) for r in res]; n["asked"] = f"State {s}, rule {i+1}. " + ("Before: " + say_rule(i, m["rules"][s][i], s, P) + " After: " if kind != "rule" else "New rule: ") + say_rule(i, R[i], s, P)
        json.dump(n, open(f"changes/{n['id']}.json", "w"), indent=1); out.append((n["id"], ch, n["asked"]))
json.dump(out, open("changes_list.json", "w"), indent=1); print(len(out), "changes; files whose right answer moves:", [o[1] for o in out]); print(out[1][2])
