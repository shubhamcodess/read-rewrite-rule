"""A small compiler for rules with exceptions inside exceptions. It reads a machine and writes the same rules without "unless".

  python3 rewrite.py          rewrites every machine in machines/ into plain/, then checks that nothing changed

A rule with the chain E1, E2, E3 applies when its conditions hold and not (E1 and not (E2 and not E3)).
  named: every level becomes a small rule with a name. 'Birch' = E2 and not E3. 'Alder' = E1 and not 'Birch'. The rule then says "and the file does not count as 'Alder'".
  plain: the same thing as one condition with and/or, no names: "not E1, or E2 and not E3".
Both use every condition of the chain once, no more and no fewer. No part of this is done by hand or by a model.
"""
import sys, os, json, glob, random, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ladder
from packs import PACKS
NAMES = ["Alder", "Birch", "Cedar", "Dune", "Ember", "Fjord", "Grove", "Heath"]     # the same names as in the nested test. They say nothing about their content

def no(a): return {"t": "not", "of": a}
def named(m):
    """New rules, plus a list of findings for each state. The names are given out in a mixed order, so the order tells the model nothing."""
    x = json.loads(json.dumps(m)); x["defs"] = {}; x["shown"] = {}
    for s, R in x["rules"].items():
        names = NAMES[:]; random.Random(f"names|{m['id']}|{s}").shuffle(names); D = {}
        def level(c):                                    # the finding "this exception stands"
            low = [c[0]]
            if len(c) == 2: low.append(no(c[1]))         # the last link needs no name of its own
            if len(c) > 2: low.append({"t": "finding", "n": level(c[1:]), "on": False})
            n = names.pop(); D[n] = low; return n
        for r in R:
            if r["unless"]: r["if"].append({"t": "finding", "n": level(r["unless"]), "on": False}); r["unless"] = []
        x["defs"][s] = D; x["shown"][s] = sorted(D)
    return x
def plain(m):
    x = json.loads(json.dumps(m))
    def stands(c): return [c[0]] + ([] if len(c) == 1 else [no(c[1])] if len(c) == 2 else [falls(c[1:])])
    def falls(c): return no(c[0]) if len(c) == 1 else {"t": "either", "a": no(c[0]), "b": stands(c[1:])}
    for R in x["rules"].values():
        for r in R:
            if r["unless"]: r["if"].append(falls(r["unless"])); r["unless"] = []
    return x

def true(a, ctx, D):
    t = a["t"]
    if t == "not": return not true(a["of"], ctx, D)
    if t == "finding": return all(true(b, ctx, D) for b in D[a["n"]]) == a["on"]
    if t == "either": return true(a["a"], ctx, D) or all(true(b, ctx, D) for b in a["b"])
    return ladder.holds(a, ctx)
def step(x, s, ctx): return next(i for i, r in enumerate(x["rules"][s]) if all(true(a, ctx, x.get("defs", {}).get(s)) for a in r["if"]))

def say(a, P):
    t = a["t"]
    if t == "finding": return f"the file {'counts' if a['on'] else 'does not count'} as '{a['n']}'"
    if t != "not": return ladder.say(a, P)
    b = a["of"]
    if b["t"] == "num": return ladder.say({**b, "op": "<=" if b["op"] == ">" else ">"}, P)
    if b["t"] == "mark": return ladder.say({**b, "on": not b["on"]}, P)
    if b["t"] == "fact": return ladder.say({**b, "t": "nofact"}, P)
    if b["t"] in ("enum", "kind"): return ladder.say(b, P).replace(" is ", " is not ", 1)
    if b["t"] == "total": return f"the running total of all event amounts so far, this one included, is {b['v']:,} EUR or less"      # added for the hardest machines: the first six had no counters
    if b["t"] == "holds": return f"the file has not been moved into {P['holdname']} before this event" if b["v"] == 1 else f"the file has been moved into {P['holdname']} fewer than {b['v']} times before this event"
    raise ValueError(b)
def say_rule(i, r, s, P):
    if not r["if"]: return f"{i+1}. In every other case, {ladder.say_move(r['do'], s)}."
    e = [a for a in r["if"] if a["t"] == "either"]; x = f"{i+1}. If " + " and ".join(say(a, P) for a in r["if"] if a["t"] != "either")
    if not e: return x + f", {ladder.say_move(r['do'], s)}."
    return x + f", and at least one of (a) and (b) is true, {ladder.say_move(r['do'], s)}. (a) {say(e[0]['a'], P)}. (b) {' and '.join(say(b, P) for b in e[0]['b'])}."
def text(x, s):
    P = PACKS[x["pack"]]; t = "\n".join(say_rule(i, r, s, P) for i, r in enumerate(x["rules"][s]))
    if "defs" in x: t += ("\n\nFINDINGS. Some rules use a finding. A finding is yes or no and is worked out again for every event, from the file as it is now and this event. It is never saved. Some findings use other findings.\n"
                          + "\n".join(f"- '{n}': " + ("every one of these must be true: " if len(x["defs"][s][n]) > 1 else "this must be true: ") + " and ".join(say(a, P) for a in x["defs"][s][n]) + "." for n in x["shown"][s]))
    return f"### State {s}\n" + t

def check(m, forms, files=3000):
    """The same rule must decide at every event, in many random files, and for every mix of yes and no inside a chain."""
    P = PACKS[m["pack"]]; rng = random.Random("same|" + m["id"]); n = 0
    for _ in range(files):
        r = ladder.record(rng, P, m["facts"], m["steps"]); st = ladder.start(m)
        for ev in r["events"]:
            st = ladder.before(m, st, ev); c = ladder.ctx_of(st, r["fields"], ev); i, q = ladder.step(m, st["state"], c); n += 1
            for x in forms:
                if step(x, st["state"], c) != i: raise SystemExit(f"NOT THE SAME: {m['id']} {st['state']} rule {i+1}")
            st = ladder.advance(m, st, r["fields"], ev, q["do"])
    return n
def mixes():
    keep = ladder.holds; ladder.holds = lambda a, ctx: ctx[a["f"]]; n = 0
    try:
        for k in (1, 2, 3, 4, 5):
            m = dict(id="mix", rules={"S": [dict(unless=[dict(t="fact", f=j) for j in range(k)], **{"if": []}, do=1), dict(unless=[], **{"if": []}, do=2)]})
            for v in itertools.product((True, False), repeat=k):
                want = 0 if not ladder.exc_true(m["rules"]["S"][0]["unless"], v) else 1
                assert step(named(m), "S", v) == want == step(plain(m), "S", v), (k, v); n += 1
    finally: ladder.holds = keep
    return n

if __name__ == "__main__":
    print("chains of 1 to 5 links, every mix of yes and no:", mixes(), "mixes, all the same")
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "machines/*.json"))):
        m = json.load(open(f)); b = plain(m); json.dump(b, open(f.replace("machines", "plain"), "w"), indent=1)    # only the form that won the fix test
        print(m["id"], "events checked", check(m, (b,), 2000), "all the same")
