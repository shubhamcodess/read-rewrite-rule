"""Reads saved answers and prints: scores per machine, the pairs, and where rules were misjudged. Never calls a model, never changes a file.
Run from inside twin/. It looks at ../runs (the runs with notes) and at runs/ (the plain-fact twins)."""
import json, glob, math, os, sys, collections
sys.path.insert(0, "..")
from ladder import *
import words
def load(fn):
    out = {}
    for l in open(fn) if os.path.exists(fn) else []:
        try: o = json.loads(l); out[o["id"]] = o
        except ValueError: pass
    return out
def same(a, b): return a["state"] == b["state"] and sorted(a["marks"]) == sorted(b["marks"])
def rerun(m, rec, facts):
    r = json.loads(json.dumps(rec))
    for e, f in zip(r["events"], facts): e["facts"] = f or e["facts"]
    return run(m, r)[0]
def signs(b, c): n = b + c; return min(1, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n) if n else 1
M, R = {}, {}
for f in glob.glob("../machines/*.json"):
    m = json.load(open(f)); M[m["id"]] = m
    for r in json.load(open("../data/" + os.path.basename(f)))["test"]: R[r["id"]] = r
def right(o):
    r = R[o["id"]]; m = M[o["id"].split("#")[0]]
    if "steps" in o: return same(o["end"], r["end"])
    if "facts" in o: return same(rerun(m, r, [{k: v > .5 for k, v in x["p"].items()} if x else None for x in o["facts"]]), r["end"])
def code(i):
    r = R[i]; m = M[i.split("#")[0]]
    return same(rerun(m, r, [words.facts_in(e["note"], m["pack"], m["facts"]) if "note" in e else None for e in r["events"]]), r["end"])
T = sys.argv[1] if len(sys.argv) > 1 else "subq-snap-1.3"
G = {}
for arm in ("next", "rules", "facts"):
    for where, d in (("notes", "../runs/"), ("plain", "runs/")):
        G[arm, where] = {i: o for i, o in load(f"{d}{T}__{arm}.jsonl").items() if i in R and ("steps" in o or "facts" in o)}
OK = {k: {i: right(o) for i, o in v.items()} for k, v in G.items()}
print(f"{T}: whole files right per machine (right/asked)")
for mid in sorted({i.split('#')[0] for v in OK.values() for i in v}, key=lambda x: (M[x]["cell"], x)):
    line = f"  {mid:26s}"
    for k, v in OK.items():
        x = [y for i, y in v.items() if i.split("#")[0] == mid]
        if x: line += f" | {k[0]} {k[1]} {sum(x)}/{len(x)}"
    ids = [i for i in R if i.split("#")[0] == mid]; print(line + f" | code {sum(map(code, ids))}/{len(ids)}")
def pair(name, a, b, na, nb):
    k = [i for i in a if i in b]
    if not k: return
    x = sum(a[i] and not b[i] for i in k); y = sum(b[i] and not a[i] for i in k); both = sum(a[i] and b[i] for i in k)
    print(f"  {name}: {len(k)} files | both right {both} | only {na} {x} | only {nb} {y} | neither {len(k)-both-x-y} | chance {signs(x, y):.4f}")
print("\nPairs on the hardest files")
H = {k: {i: x for i, x in v.items() if M[i.split('#')[0]]["cell"] == "all-hard"} for k, v in OK.items()}
c = {i: code(i) for i in R if M[i.split('#')[0]]["cell"] == "all-hard"}
pair("with notes, reads+code against next", H["facts", "notes"], H["next", "notes"], "reads+code", "next")
pair("with notes, reads+code against rules", H["facts", "notes"], H["rules", "notes"], "reads+code", "rules")
pair("with notes, next against today's code", H["next", "notes"], c, "next", "code"); pair("with notes, rules against today's code", H["rules", "notes"], c, "rules", "code")
for arm in ("next", "rules"):
    a, b, f = H[arm, "plain"], H[arm, "notes"], H["facts", "notes"]; k = [i for i in a if i in b and i in f]
    if not k: print(f"  {arm}: no plain-fact answers yet"); continue
    pair(f"{arm}, plain facts against notes", a, b, "plain", "notes"); n = len(k); P, N, F = (sum(x[i] for i in k) for x in (a, b, f))
    saved = sum(a[i] and not b[i] for i in k); luck = sum(b[i] and not a[i] for i in k)
    print(f"    mark T2, pairs of the same file: {saved} of the {n-N} files lost with notes are saved by plain facts, {saved/max(1, n-N):.1%} | {luck} files go the other way (T3)")
    print(f"    net, for comparison only: {n-N} lost with notes, {n-P} lost with plain facts, {P-N} fewer, {(P-N)/max(1, n-N):.0%}")
    print(f"    other way round: lost by reading alone, code walks {n-F} | lost on top of that by letting the model walk {F-N}")
print("\nWhere single rules were misjudged (arm rules, hardest files): share wrong, by what the rule holds")
for where in ("notes", "plain"):
    C = collections.defaultdict(lambda: [0, 0])
    for i, o in G["rules", where].items():
        m = M[i.split("#")[0]]
        if m["cell"] != "all-hard" or "steps" not in o: continue
        for s in o["steps"]:
            for r, y, t in zip(m["rules"][s["at"]], s["yes"], s["truth"]):
                if not r["if"]: continue
                bad = (y > .5) != t; tags = {"every rule"} | {x["t"] for x in r["if"] + r["unless"]} | {"with exceptions" if r["unless"] else "no exceptions", "should apply" if t else "should not apply"}
                for g in tags: C[g][0] += bad; C[g][1] += 1
    if C: print(f"  {where}: " + " | ".join(f"{k} {a/b:.1%} of {b}" for k, (a, b) in sorted(C.items(), key=lambda x: -x[1][0] / x[1][1])))
print("\nHow far a file gets before its first wrong step (arm next, hardest files)")
for where in ("notes", "plain"):
    D = collections.Counter(next((j + 1 for j, s in enumerate(o["steps"]) if s["pick"] != s["right"]), 0) for i, o in G["next", where].items() if M[i.split("#")[0]]["cell"] == "all-hard" and "steps" in o)
    if D: print(f"  {where}: never wrong {D[0]} | " + " ".join(f"step {j}: {D[j]}" for j in range(1, 13)))
