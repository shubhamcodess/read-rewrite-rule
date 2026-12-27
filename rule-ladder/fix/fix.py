"""Runs the fix test with the kit's own run.py, unchanged. Run from inside fix/.

  python3 fix.py again --model subq-snap-1.3     the old wording once more, 12 files: does the model still answer as it did?
  python3 fix.py named --model subq-snap-1.3     the same rules, exceptions pulled out into small named rules
  python3 fix.py plain --model subq-snap-1.3     the same rules, exceptions written as and/or, no names
  python3 fix.py score subq-snap-1.3             scores saved answers against the old run, calls no model
"""
import sys, os, json, glob, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import rewrite, ladder, run as kit, score as S
from ladder import *
FORMS = ("again", "named", "plain"); FORM = sys.argv.pop(1) if len(sys.argv) > 1 else ""
old_tag, old_input = kit.tag, kit.next_input
X = {(d, m["id"]): m for d in ("named", "plain") for f in glob.glob(d + "/*.json") for m in [json.load(open(f))]}
A = "If a rule does not apply because of its exception, go on to the next rule."; B = "If a rule does not apply, go on to the next rule."
def new_input(form):
    def f(m, rec, ev, st):
        t = old_input(m, rec, ev, st); old = prose(m, st["state"]); assert t.count(old) == 1 and t.count(A) == 1
        return t if form == "again" else t.replace(old, rewrite.text(X[form, m["id"]], st["state"])).replace(A, B)
    return f

def lines(fn): return {o["id"]: o for o in S.lines(fn) if "steps" in o} if os.path.exists(fn) else {}
def first_true(m, st, rec, ev):
    """Did the first link of a chain matter here: true in a rule at or above the one that decides, whose own conditions hold?"""
    c = ladder.ctx_of(st, rec["fields"], ev); i, _ = ladder.step(m, st["state"], c)
    return any(r["unless"] and all(ladder.holds(a, c) for a in r["if"]) and ladder.holds(r["unless"][0], c) for r in m["rules"][st["state"]][:i+1])
def score(model):
    M = {}; R = {}
    for f in sorted(glob.glob("machines/*.json")):
        m = json.load(open(f)); M[m["id"]] = m
        for r in json.load(open("data/" + os.path.basename(f)))["test"]: R[r["id"]] = r
    of = lambda i: M[i.split("#")[0]]; G = {"old": {i: o for i, o in lines(f"../runs/{old_tag(model)}__next.jsonl").items() if i in R}, **{k: lines(f"runs/{k}-{old_tag(model)}__next.jsonl") for k in FORMS}}
    OK = {k: {i: S.same(o["end"], R[i]["end"]) for i, o in v.items()} for k, v in G.items()}
    OK["code"] = {i: S.same(S.rerun(of(i), r, S.by_words(of(i), r)), r["end"]) for i, r in R.items()}; bad = 0
    for k in ("old", "named", "plain", "code"):
        v = OK[k]
        if not v: print(f"{k:6s} no answers yet"); continue
        print(f"{k:6s} whole files right {sum(v.values())} of {len(v)} | per machine " + " ".join(f"{sum(v[i] for i in v if of(i) is m)}/{sum(of(i) is m for i in v)}" for m in M.values()), end="")
        if k == "code": print(" | today's code: rules in code, notes read by word lists"); continue
        P = [s for o in G[k].values() for s in o["steps"]]; sure = [s for s in P if max(s["p"].values()) >= .8]; tok = [s["tok"] for s in P if s.get("tok")]
        print(f" | single moves {sum(s['pick'] == s['right'] for s in P)/len(P):.1%} | sure but wrong {sum(s['pick'] != s['right'] for s in sure)}/{len(sure)} | tokens a call {sum(tok)/max(1, len(tok)):.0f}")
        C = collections.defaultdict(lambda: [0, 0])          # where the wrong moves are
        for i, o in G[k].items():
            m, r = of(i), R[i]; st = ladder.start(m)
            for ev, s in zip(r["events"], o["steps"]):
                st = ladder.before(m, st, ev); x = first_true(m, st, r, ev); C[x][0] += s["pick"] != s["right"]; C[x][1] += 1
                assert st["state"] == s["at"]; st = ladder.advance(m, st, r["fields"], ev, m["moves"][s["at"]][int(s["pick"][1:]) - 1])
        print("       moves wrong: " + " | ".join(f"{'an exception was in play' if x else 'no exception in play'} {a}/{n} ({a/n:.1%})" for x, (a, n) in sorted(C.items(), reverse=True)))
    def pair(a, b):
        k = [i for i in R if i in OK[a] and i in OK[b]]
        if not k: return
        p = sum(OK[a][i] and not OK[b][i] for i in k); q = sum(OK[b][i] and not OK[a][i] for i in k)
        print(f"  {a} against {b}: {len(k)} files | only {a} right {p} | only {b} right {q} | net {p-q:+d} | chance {S.signs(p, q):.4f}")
    print("Pairs, same file"); [pair(*x) for x in (("named", "old"), ("plain", "old"), ("named", "plain"), ("named", "code"), ("plain", "code"), ("old", "code"))]
    a, o = G["again"], G["old"]; k = [i for i in a if i in o]
    if k:
        first = [(x["pick"], y["pick"]) for i in k for x, y in zip(a[i]["steps"], o[i]["steps"]) if x["at"] == y["at"]]
        print(f"Asked again with the old wording: {sum(x == y for x, y in first)} of {len(first)} single picks are the same as before | whole files that changed between right and wrong: {sum(OK['again'][i] != OK['old'][i] for i in k)} of {len(k)}")

if __name__ == "__main__":
    if FORM == "score": score(sys.argv[1] if len(sys.argv) > 1 else "subq-snap-1.3")
    elif FORM in FORMS:
        if "--arm" in sys.argv: raise SystemExit("Leave --arm out: this test only asks for the next move.")
        kit.next_input = new_input(FORM); kit.tag = lambda model: f"{FORM}-{old_tag(model)}"
        if FORM == "again":                                  # the first two files of every machine
            js = kit.json.load; kit.json = type("J", (), {**{k: getattr(json, k) for k in ("loads", "dumps", "dump")}, "load": staticmethod(lambda f: (lambda d: {**d, "test": d["test"][:2]} if isinstance(d, dict) and "test" in d else d)(js(f)))})
        kit.main()
    else: print(__doc__)
