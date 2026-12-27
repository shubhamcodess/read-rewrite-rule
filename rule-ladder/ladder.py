"""Builds the rule machines, records and reference answers. Python 3.10+, no other packages."""
import json, random, sys, os, hashlib
from packs import PACKS, CELLS, SIZE

# ---------- one check ----------
def holds(a, ctx):
    t = a["t"]
    if t == "num":
        v = ctx["rec"][a["f"]] if a["src"] == "rec" else ctx["ev"][a["f"]]
        return v > a["v"] if a["op"] == ">" else v <= a["v"]
    if t == "enum": return ctx["rec"][a["f"]] == a["v"]
    if t == "kind": return ctx["ev"]["kind"] == a["v"]
    if t == "mark": return (a["m"] in ctx["marks"]) == a["on"]
    if t == "fact": return ctx["ev"]["facts"][a["f"]]
    if t == "nofact": return not ctx["ev"]["facts"][a["f"]]
    if t == "total": return ctx["total"] > a["v"]
    if t == "holds": return ctx["hold_count"] >= a["v"]
    raise ValueError(t)

def exc_true(chain, ctx):            # "unless E1, but E1 does not count if E2, ..."
    return bool(chain) and holds(chain[0], ctx) and not exc_true(chain[1:], ctx)

def fires(r, ctx): return all(holds(a, ctx) for a in r["if"]) and not exc_true(r["unless"], ctx)

def step(m, state, ctx):
    for i, r in enumerate(m["rules"][state]):
        if fires(r, ctx): return i, r
    raise AssertionError("no default")

def start(m): return dict(state=m["states"][0], marks=[], total=0, hold_count=0)

def advance(m, st, rec, ev, act):
    """New state after a move. The running total and the hold counter are kept by code."""
    marks = [x for x in st["marks"] if x not in act["clear"]]
    marks = sorted(set(marks) | set(act["set"]))
    return dict(state=act["to"], marks=marks, total=st["total"], hold_count=st["hold_count"] + (act["to"] == m["hold"]))

def before(m, st, ev):               # the event's money is added before the rules are read
    return {**st, "total": st["total"] + ev[m["money"]]}

def ctx_of(st, rec, ev): return dict(rec=rec, ev=ev, marks=st["marks"], total=st["total"], hold_count=st["hold_count"])

def run(m, record):
    st, path = start(m), []
    for ev in record["events"]:
        st = before(m, st, ev)
        i, r = step(m, st["state"], ctx_of(st, record["fields"], ev))
        path.append(dict(at=st["state"], rule=i, move=r["do"]))
        st = advance(m, st, record["fields"], ev, r["do"])
    return st, path

# ---------- making a machine ----------
def atom(rng, P, cell, facts, want=None):
    kinds = ["num","evnum","enum","kind","fact","fact","num"]
    if cell["memory"] >= 1: kinds += ["mark"] * 4
    if cell["memory"] >= 2: kinds += ["total","holds"]
    k = want or rng.choice(kinds)
    if k == "num":
        f = rng.choice(P["nums"]); return dict(t="num", src="rec", f=f[0], op=rng.choice([">","<="]), v=rng.choice(f[5]))
    if k == "evnum":
        f = rng.choice(P["ev_nums"]); return dict(t="num", src="ev", f=f[0], op=rng.choice([">","<="]), v=rng.choice(f[5]))
    if k == "enum":
        f = rng.choice(P["enums"]); return dict(t="enum", f=f[0], v=rng.choice(f[2]))
    if k == "kind": return dict(t="kind", v=rng.choice(P["ev_kind"]))
    if k == "fact": return dict(t="fact", f=rng.choice(facts))
    if k == "mark": return dict(t="mark", m=rng.choice(P["marks"]), on=rng.random() < .65)
    if k == "total": return dict(t="total", v=rng.choice([2,3,4]) * P["ev_nums"][0][5][2])
    if k == "holds": return dict(t="holds", v=rng.choice([1,2,3]))

def key(a): return json.dumps({k: v for k, v in a.items() if k not in ("op","v","on")})

def rule(rng, P, cell, facts, acts, deep):
    n = rng.choice([1,2,2] if cell['checks'] < 16 else [1,2,2,3]); used, conds = set(), []
    while len(conds) < n:
        a = atom(rng, P, cell, facts)
        if key(a) not in used: used.add(key(a)); conds.append(a)
    chain = []
    if deep:
        while len(chain) < cell["exc"]:
            a = atom(rng, P, cell, facts)
            if key(a) not in used: used.add(key(a)); chain.append(a)
    return {"if": conds, "unless": chain, "do": rng.choice(acts)}

def actions(rng, P, cell, states, s):
    out = []; n = rng.choice([3,4,5])
    others = [x for x in states if x != s]
    tos = rng.sample(others, min(len(others), n - 1)) + [s]
    while len(tos) < n: tos.append(rng.choice(others))
    for to in tos:
        a = dict(to=to, set=[], clear=[])
        if cell["memory"] >= 1 and rng.random() < .6: a["set"] = [rng.choice(P["marks"])]
        if cell["memory"] >= 1 and rng.random() < .2:
            c = rng.choice(P["marks"])
            if c not in a["set"]: a["clear"] = [c]
        if a not in out: out.append(a)
    return out

def record(rng, P, facts, steps):
    f = {x[0]: (rng.choice(x[5]) + rng.choice([0,0,1,-1]) if rng.random() < .15 else rng.randint(x[3], x[4])) for x in P["nums"]}
    f.update({x[0]: rng.choice(x[2]) for x in P["enums"]})
    evs = []
    for _ in range(steps):
        e = dict(kind=rng.choice(P["ev_kind"]))
        for x in P["ev_nums"]: e[x[0]] = rng.choice(x[5]) + rng.choice([0,0,1,-1]) if rng.random() < .15 else rng.randint(x[3], x[4])
        e["facts"] = {k: rng.random() < .4 for k in facts}
        evs.append(e)
    return dict(fields=f, events=evs)

def machine(pack, cellname, seed):
    P, cell = PACKS[pack], CELLS[cellname]
    rng = random.Random(f"{pack}|{cellname}|{seed}")
    ns, steps = SIZE[cell["size"]]
    others = [s for s in P["states"][1:] if s != P["holdname"]]
    states = [P["states"][0]] + sorted(rng.sample(others, ns - 2), key=P["states"].index) + [P["holdname"]]
    facts = sorted(rng.sample(list(P["facts"]), 4))
    m = dict(id=f"{pack}-{cellname}-{seed}", pack=pack, cell=cellname, states=states, hold=P["holdname"], money=P["ev_nums"][0][0],
             facts=facts, steps=steps, rules={}, moves={})
    for s in states:
        m["moves"][s] = actions(rng, P, cell, states, s)
        rs = [rule(rng, P, cell, facts, m["moves"][s], cell["exc"] and i % 2 == 0) for i in range(cell["checks"] - 1)]
        m["rules"][s] = rs + [{"if": [], "unless": [], "do": rng.choice(m["moves"][s])}]
    npool = {3: 1200, 5: 1500 if cell["checks"] < 16 else 3000, 9: 900 if cell["checks"] < 16 else 3000}[ns]
    pool = [record(rng, P, facts, steps) for _ in range(npool)]
    bad = weak(m, pool)
    for rnd in range(150 if cell["checks"] < 16 else 70):   # replace rules that never matter; undo a state that got worse
        if not bad: break
        old = json.loads(json.dumps(m["rules"])); cnt = lambda b: {s: sum(x[0] == s for x in b) for s in states}; c0 = cnt(bad); moved = False
        for s, i in bad:
            if i == "state":         # hard to reach: point another state's move here
                src = rng.choice([x for x in states if x != s]); q = rng.choice(m["rules"][src][:-1] or m["rules"][src]); a = rng.choice(m["moves"][src])
                a["to"] = s; a["clear"] = [x for x in a["clear"] if x not in a["set"]]; q["do"] = a; moved = True
                for r in m["rules"][src]:
                    if r["do"] not in m["moves"][src]: r["do"] = a
            else:
                d = len(m["rules"][s]) - 1; j = i if i < d else (rng.randrange(d) if d else 0)
                if i == d: m["rules"][s][i]["do"] = rng.choice(m["moves"][s])
                m["rules"][s][j] = rule(rng, P, cell, facts, m["moves"][s], cell["exc"] and j % 2 == 0)
        new = weak(m, pool); c1 = cnt(new)
        if not moved:
            for s in states:
                if c1[s] > c0[s]: m["rules"][s] = old[s]
            bad = weak(m, pool) if any(c1[s] > c0[s] for s in states) else new
        else: bad = new
    m['rebuild_rounds'] = rnd; m['left_weak'] = len(bad)
    for s in states:                 # keep only moves that rules use
        m["moves"][s] = [a for k, a in enumerate(m["moves"][s]) if any(r["do"] == a for r in m["rules"][s]) and a not in m["moves"][s][:k]]
    return m

def weak(m, pool):
    vis = {s: 0 for s in m["states"]}; hit = {}; flip = {}
    for rec in pool:
        st = start(m)
        for ev in rec["events"]:
            st = before(m, st, ev); c = ctx_of(st, rec["fields"], ev); s = st["state"]; vis[s] += 1
            i, r = step(m, s, c); hit[s, i] = hit.get((s, i), 0) + 1
            for j, q in enumerate(m["rules"][s][:i + 1]):      # does each exception level ever decide?
                if q["unless"] and all(holds(a, c) for a in q["if"]):
                    full = exc_true(q["unless"], c)
                    for d in range(len(q["unless"])):
                        if exc_true(q["unless"][:d], c) != full and exc_true(q["unless"][:d+1], c) == full: flip[s, j, d] = flip.get((s, j, d), 0) + 1
            st = advance(m, st, rec["fields"], ev, r["do"])
    tot = sum(vis.values()); bad = []
    for s in m["states"]:
        if vis[s] < .03 * tot * 3 / len(m["states"]): bad.append((s, "state")); continue
        for i, r in enumerate(m["rules"][s]):
            lo = 3 if len(m['rules'][s]) < 16 else 2
            if hit.get((s, i), 0) < lo or any(flip.get((s, i, d), 0) < 1 for d in range(len(r["unless"]))): bad.append((s, i))
    for s in m["states"]:            # no move may dominate
        c = {}
        for (q, i), n in hit.items():
            if q == s: k = json.dumps(m["rules"][s][i]["do"]); c[k] = c.get(k, 0) + n
        if vis[s] and max(c.values(), default=0) > .6 * vis[s] and not any(b[0] == s for b in bad): bad.append((s, max((n, i) for (q, i), n in hit.items() if q == s)[1]))
    return bad

# ---------- prose ----------
def say(a, P):
    lab = {x[0]: (x[1], x[2]) for x in P["nums"] + P["ev_nums"]}
    t = a["t"]
    if t == "num":
        n, u = lab[a["f"]]; v = f"{a['v']:,}" + (f" {u}" if u else "")
        return f"the {n} is more than {v}" if a["op"] == ">" else f"the {n} is {v} or less"
    if t == "enum": return f"the {[x[1] for x in P['enums'] if x[0]==a['f']][0]} is '{a['v']}'"
    if t == "kind": return f"this event is a '{a['v']}'"
    if t == "mark": return f"the file has the mark '{a['m']}'" if a["on"] else f"the file does not have the mark '{a['m']}'"
    if t == "fact": return P["facts"][a["f"]]
    if t == "nofact": return f"it is not the case that {P['facts'][a['f']]}"
    if t == "total": return f"the running total of all event amounts so far, this one included, is more than {a['v']:,} EUR"
    if t == "holds": return f"the file has been moved into {P['holdname']} at least {a['v']} time{'s' if a['v']>1 else ''} before this event"

def say_move(d, s):
    x = f"stay in {s}" if d["to"] == s else f"move to {d['to']}"
    if d["set"]: x += f" and add the mark '{d['set'][0]}'"
    if d["clear"]: x += f" and remove the mark '{d['clear'][0]}'"
    return x

def say_rule(i, r, s, P):
    if not r["if"]: return f"{i+1}. In every other case, {say_move(r['do'], s)}."
    x = f"{i+1}. If " + " and ".join(say(a, P) for a in r["if"]) + f", {say_move(r['do'], s)}."
    u = r["unless"]
    if u: x += f" Exception: this rule does not apply if {say(u[0], P)}."
    if len(u) > 1: x += f" That exception itself does not count if {say(u[1], P)}."
    if len(u) > 2: x += f" And that last point is ignored if {say(u[2], P)}."
    return x

HOW = ("How to read the rules: a file starts in {s0} with no marks. Take the events in order. For each event, read the rules of the state the file is in now, from top to bottom. "
       "The first rule that applies decides; then stop. Rules look at the marks as they were before this event. If a rule does not apply because of its exception, go on to the next rule. "
       "A statement about what happened counts as true only if this event's own note (or its fact list) says it happened. If the note is silent or says it did not happen, it is false. "
       "Marks stay until a rule removes them. Moving to {hold} from {hold} (staying there) also counts as being moved into it.")

def prose(m, only=None):
    P = PACKS[m["pack"]]; out = []
    for s in ([only] if only else m["states"]):
        out.append(f"### State {s}\n" + "\n".join(say_rule(i, r, s, P) for i, r in enumerate(m["rules"][s])))
    head = f"# {P['title']}\n{P['intro']}\n\n" + HOW.format(s0=m["states"][0], hold=m["hold"]) + "\n\n" if not only else ""
    return head + "\n\n".join(out)

def make(job):
    m = machine(*job)
    json.dump(m, open(f"machines/{m['id']}.json", "w"), indent=1)
    return m["id"], m["rebuild_rounds"], m["left_weak"], sum(map(len, m["rules"].values()))

if __name__ == "__main__":
    from multiprocessing import Pool
    os.makedirs("machines", exist_ok=True)
    with Pool(4) as pl:
        for r in pl.imap_unordered(make, [(p, c, s) for c in sorted((c for c in CELLS if c != "sensible"), key=lambda c: -CELLS[c]["checks"]) for p in PACKS for s in range(2 if c == "extreme" else 3)]): print(*r, flush=True)
