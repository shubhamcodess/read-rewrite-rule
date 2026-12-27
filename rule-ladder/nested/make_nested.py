"""Makes the nested machines and their files. Everything is invented. Run from inside nested/."""
import json, os, random, collections
from findings import *
from ladder import *
import findings as F
for k in ("holds", "say", "start", "advance", "ctx_of"): globals()[k] = getattr(F, k)
NAMES = ["Alder", "Birch", "Cedar", "Dune", "Ember", "Fjord", "Grove", "Heath"]     # say nothing about their content, on purpose
PER_PACK, FILES = 4, 5

def plain(rng, P, facts, kinds): return ladder.atom(rng, P, dict(memory=1), facts, rng.choice(kinds))
KINDS = ["num", "evnum", "enum", "kind", "fact", "fact", "mark", "mark"]

def findings(rng, P, facts, depth):
    names = NAMES[:]; rng.shuffle(names); defs = {}; low = names[:4]; used = collections.Counter()
    for n in low:
        c = []
        while len(c) < 2:
            a = plain(rng, P, facts, KINDS)
            if key(a) not in map(key, c): c.append(a)
        defs[n] = dict(level=1, how=rng.choice(["all", "any"]), checks=c)
    if depth == 2:
        for j, n in enumerate(names[4:8]):
            first = low[j]; c = [dict(t="finding", n=first, on=rng.random() < .6)]
            if rng.random() < .5: c.append(dict(t="finding", n=rng.choice([x for x in low if x != first]), on=rng.random() < .6))
            else: c.append(plain(rng, P, facts, KINDS))
            rng.shuffle(c); defs[n] = dict(level=2, how=rng.choice(["all", "any"]), checks=c)
    shown = list(defs); rng.shuffle(shown); return defs, shown

def a_rule(rng, P, cell, facts, acts, deep, tops):
    """Four rules in five hold one finding of the top level, in the condition or in the exception."""
    r = ladder.rule(rng, P, cell, facts, acts, deep)
    if rng.random() < .8:
        a = dict(t="finding", n=rng.choice(tops), on=rng.random() < .65)
        if r["unless"] and rng.random() < .3: r["unless"] = [a]
        else: r["if"][rng.randrange(len(r["if"]))] = a
    return r

def build(pack, depth, seed):
    P, cell = PACKS[pack], CELLS[f"nested-{depth}"]; rng = random.Random(f"{pack}|nested-{depth}|{seed}"); ns, steps = SIZE["mid"]
    others = [s for s in P["states"][1:] if s != P["holdname"]]
    states = [P["states"][0]] + sorted(rng.sample(others, ns - 2), key=P["states"].index) + [P["holdname"]]; facts = sorted(rng.sample(list(P["facts"]), 4))
    m = dict(id=f"{pack}-nested-{depth}-{seed}", pack=pack, cell=f"nested-{depth}", states=states, hold=P["holdname"], money=P["ev_nums"][0][0], facts=facts, steps=steps, rules={}, moves={})
    m["defs"], m["shown"] = findings(rng, P, facts, depth); tops = [n for n, d in m["defs"].items() if d["level"] == depth]; new = lambda s, i: a_rule(rng, P, cell, facts, m["moves"][s], i % 2 == 0, tops)
    for s in states:
        m["moves"][s] = actions(rng, P, cell, states, s)
        m["rules"][s] = [new(s, i) for i in range(cell["checks"] - 1)] + [{"if": [], "unless": [], "do": rng.choice(m["moves"][s])}]
    pool = [record(rng, P, facts, steps) for _ in range(900)]; bad = weak(m, pool)
    for _ in range(60):                                   # replace rules that never matter
        if not bad: break
        old = json.loads(json.dumps([m["rules"], m["moves"]])); n0 = len(bad)
        for s, i in bad:
            if i == "state":
                src = rng.choice([x for x in states if x != s]); q = rng.choice(m["rules"][src]); a = rng.choice(m["moves"][src]); a["to"] = s
                q["do"] = a
                for r in m["rules"][src]:
                    if r["do"] not in m["moves"][src]: r["do"] = a
            else:
                d = len(m["rules"][s]) - 1; j = i if i < d else rng.randrange(d)
                if i == d: m["rules"][s][i]["do"] = rng.choice(m["moves"][s])
                m["rules"][s][j] = new(s, j)
        bad = weak(m, pool)
        if len(bad) > n0 + 1: m["rules"], m["moves"] = old; bad = weak(m, pool)
    if bad: return None
    for s in states: m["moves"][s] = [a for k, a in enumerate(m["moves"][s]) if any(r["do"] == a for r in m["rules"][s]) and a not in m["moves"][s][:k]]
    return m if good(m) else None

def flipped(m, n):
    """The same machine with finding n turned to its opposite."""
    x = json.loads(json.dumps(m)); d = x["defs"][n]; x["defs"][n + "*"] = d
    x["defs"][n] = dict(level=d["level"], how="all", checks=[dict(t="finding", n=n + "*", on=False)]); return x

def good(m):
    P = PACKS[m["pack"]]; rng = random.Random("check" + m["id"]); pool = [record(rng, P, m["facts"], m["steps"]) for _ in range(3000)]
    yes = collections.Counter(); hit = collections.Counter(); mv = collections.Counter(); n = 0
    for r in pool:
        st = start(m)
        for ev in r["events"]:
            st = before(m, st, ev); c = ctx_of(st, r["fields"], ev); n += 1
            for f in m["defs"]: yes[f] += value(f, c)
            i, q = step(m, st["state"], c); hit[st["state"], i] += 1; mv[st["state"], json.dumps(q["do"])] += 1; st = advance(m, st, r["fields"], ev, q["do"])
    band = {f: yes[f] / n for f in m["defs"]}
    if any(not .15 <= v <= .85 for v in band.values()): return False
    if any((s, i) not in hit for s in m["states"] for i in range(len(m["rules"][s]))): return False
    base = [run(m, r)[1] for r in pool[:1000]]; turn = {}
    for f in m["defs"]:
        x = flipped(m, f); turn[f] = sum([(p["at"], p["move"]) for p in run(x, r)[1]] != [(p["at"], p["move"]) for p in b] for r, b in zip(pool, base)) / 1000
    if min(turn.values()) < .10: return False
    best = collections.Counter()
    for (s, k), c in mv.items(): best[s] = max(best[s], c)
    m["checks"] = dict(yes_share={k: round(v, 2) for k, v in band.items()}, files_changed_if_turned=turn, commonest_move=round(sum(best.values()) / n, 2)); return sum(best.values()) / n < .6

def files(m):
    P = PACKS[m["pack"]]; rng = random.Random("files" + m["id"]); pool = [record(rng, P, m["facts"], m["steps"]) for _ in range(400)]; paths = [run(m, r) for r in pool]; seen = collections.Counter(); left = set(range(400)); out = []
    for j in range(FILES):                               # files that touch as many different rules as they can, as in the kit
        i = max(rng.sample(sorted(left), 60), key=lambda i: sum(1 / (1 + seen[p["at"], p["rule"]]) for p in paths[i][1])); left.discard(i)
        for p in paths[i][1]: seen[p["at"], p["rule"]] += 1
        end, path = paths[i]; st = start(m); r = pool[i]
        for ev, p in zip(r["events"], path):             # the right findings at every event, for the second checker and for the form where code hands them over
            st = before(m, st, ev); c = ctx_of(st, r["fields"], ev); p["findings"] = {f: value(f, c) for f in m["shown"]}; st = advance(m, st, r["fields"], ev, p["move"])
        out.append(dict(id=f"{m['id']}#{j}", **r, path=path, end=dict(state=end["state"], marks=end["marks"])))
    return out

def one(x): return x[2], build(*x)

if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs("machines", exist_ok=True); os.makedirs("data", exist_ok=True); L = [(p, d) for d in (1, 2) for p in PACKS]
    if len(sys.argv) > 1: L = [L[int(sys.argv[1])]]
    S0, K0 = map(int, sys.argv[2:4]) if len(sys.argv) > 3 else (0, 0)    # carry on: first seed not tried yet, machines already made
    for pack, depth in L:                                # the first PER_PACK seeds that pass every check, in order
        with Pool() as pool:
            k = K0
            for seed, m in pool.imap(one, ((pack, depth, s) for s in range(S0, 2000))):
                if not m: continue
                m["id"] = f"{pack}-nested-{depth}-{k}"; m["seed"] = seed; json.dump(m, open(f"machines/{m['id']}.json", "w"), indent=1)
                json.dump(dict(test=files(m), practice=[]), open(f"data/{m['id']}.json", "w"), indent=0)
                print(m["id"], "seed", seed, "rules", sum(map(len, m["rules"].values())), m["checks"]["commonest_move"], min(m["checks"]["files_changed_if_turned"].values()), flush=True); k += 1
                if k == PER_PACK: break
            pool.terminate()
