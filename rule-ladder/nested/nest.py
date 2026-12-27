"""Runs the nested test with the kit's own run.py, unchanged. Run from inside nested/.

  python3 nest.py nested --model subq-snap-1.3 --arm next      the model gets the findings as text and works them out itself
  python3 nest.py given  --model subq-snap-1.3 --arm next      code works the findings out and hands them over as yes or no
  (then both again with --arm rules)
  python3 nest.py score subq-snap-1.3                          scores saved answers, calls no model
"""
import sys, os, json, math, glob, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import findings as F, ladder, run as kit, packs
from ladder import *
F.patch(kit)
FORM = sys.argv.pop(1) if len(sys.argv) > 1 else ""
old_tag, old_input = kit.tag, kit.next_input
def next_input(m, rec, ev, st):
    t = old_input(m, rec, ev, st); c = F.ctx_of(st, rec["fields"], ev)
    if FORM == "nested":
        a, b = t.split("\n\nTHE FILE NOW\n", 1)
        return f"{a}\n\nFINDINGS. Some rules use a finding. A finding is yes or no and is worked out again for every event, from the file as it is now and this event. It is never saved. Some findings use other findings.\n{F.say_findings(m)}\n\nTHE FILE NOW\n{b}"
    return t + "\n- findings for this event, already worked out:\n" + "\n".join(f"  - counts as '{n}': {'yes' if F.value(n, c) else 'no'}" for n in m["shown"])

def lines(fn):
    out = {}
    for l in open(fn) if os.path.exists(fn) else []:
        try: o = json.loads(l); out[o["id"]] = o
        except ValueError: pass
    return out
def same(a, b): return a["state"] == b["state"] and sorted(a["marks"]) == sorted(b["marks"])
def signs(b, c): n = b + c; return min(1, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n) if n else 1
def floor(m, r):
    """Nobody works the findings out: every finding is taken as no."""
    x = json.loads(json.dumps(m))
    for d in x["defs"].values(): d.update(how="any", checks=[])
    return same(F.ladder.run(x, r)[0], r["end"])
def score(model):
    M = {}; R = {}
    for f in sorted(glob.glob("machines/*.json")):
        m = json.load(open(f)); M[m["id"]] = m
        for r in json.load(open("data/" + os.path.basename(f)))["test"]: R[r["id"]] = r
    of = lambda i: M[i.split("#")[0]]
    G = {(f, a): {i: o for i, o in lines(f"runs/{f}-{old_tag(model)}__{a}.jsonl").items() if "steps" in o} for f in ("nested", "given") for a in ("next", "rules")}
    OK = {k: {i: same(o["end"], R[i]["end"]) for i, o in v.items()} for k, v in G.items()}
    for d in (1, 2):
        ids = [i for i in R if of(i)["cell"] == f"nested-{d}"]; print(f"\nDEPTH {d}: {len(ids)} files, {sum(len(R[i]['path']) for i in ids)} moves")
        print(f"  code: {sum(same(F.ladder.run(of(i), R[i])[0], R[i]['end']) for i in ids)} files right | floor, findings ignored: {sum(floor(of(i), R[i]) for i in ids)}")
        for k, v in OK.items():
            x = [i for i in ids if i in v]
            if not x: print(f"  {k[0]:6s} {k[1]:5s}: no answers yet"); continue
            S = [s for i in x for s in G[k][i]["steps"]]; sure = [s for s in S if max(s["p"].values()) >= .8]
            print(f"  {k[0]:6s} {k[1]:5s}: {sum(v[i] for i in x)} of {len(x)} files right | single moves right {sum(s['pick'] == s['right'] for s in S)/len(S):.1%} | sure but wrong {sum(s['pick'] != s['right'] for s in sure)}/{len(sure)}" + " | per machine " + " ".join(f"{sum(v[i] for i in x if i.split('#')[0] == q)}/{sum(i.split('#')[0] == q for i in x)}" for q in sorted({i.split('#')[0] for i in x})))
        for a in ("next", "rules"):
            n, g = OK["nested", a], OK["given", a]; k = [i for i in ids if i in n and i in g]
            if k: b = sum(g[i] and not n[i] for i in k); c = sum(n[i] and not g[i] for i in k); print(f"  pairs, {a}: findings given only {b} | nested only {c} | gap {b-c} files of {len(k)} | chance {signs(b, c):.4f}")
    print("\nSingle rules misjudged (arm rules)")
    for f in ("nested", "given"):
        for d in (1, 2):
            C = collections.defaultdict(lambda: [0, 0])
            for i, o in G[f, "rules"].items():
                m = of(i)
                if m["cell"] != f"nested-{d}": continue
                for s in o["steps"]:
                    for r, y, t in zip(m["rules"][s["at"]], s["yes"], s["truth"]):
                        if r["if"]:
                            w = "with a finding" if any(x["t"] == "finding" for x in r["if"] + r["unless"]) else "without a finding"
                            for g in (w, "with exceptions" if r["unless"] else "no exceptions"): C[g][0] += (y > .5) != t; C[g][1] += 1
            if C: print(f"  {f}, depth {d}: " + " | ".join(f"{k} {a/b:.1%} of {b}" for k, (a, b) in sorted(C.items())))

if __name__ == "__main__":
    if FORM == "score": score(sys.argv[1] if len(sys.argv) > 1 else "subq-snap-1.3")
    elif FORM in ("nested", "given"):
        if "facts" in sys.argv or "alone" in sys.argv or "doubt" in sys.argv: raise SystemExit("Only --arm next and --arm rules here.")
        kit.next_input = next_input; kit.tag = lambda model: f"{FORM}-{old_tag(model)}"; kit.main()
    else: print(__doc__)
