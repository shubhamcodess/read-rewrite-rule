"""The fix test for a second model, with the kit's own run.py, unchanged. Run from inside second/. Any model the kit knows works; Nemotron runs on this computer.

  python3 second.py old   --model nemotron-3.5-decision:8b-nvfp4     exceptions inside exceptions as before, 60 fixed files
  python3 second.py plain --model nemotron-3.5-decision:8b-nvfp4     the same rules, rewritten by the program as and/or
  python3 second.py score nemotron-3.5-decision:8b-nvfp4             scores saved answers, calls no model
Add --all to a run line for all 120 files. Files already answered are skipped.
"""
import sys, os, json, glob, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import rewrite, ladder, run as kit, score as S
from ladder import *
FORMS = ("old", "plain"); FORM = sys.argv.pop(1) if len(sys.argv) > 1 else ""
old_tag, old_input = kit.tag, kit.next_input
X = {(d, m["id"]): m for d in ("plain",) for f in glob.glob(d + "/*.json") for m in [json.load(open(f))]}
A = "If a rule does not apply because of its exception, go on to the next rule."; B = "If a rule does not apply, go on to the next rule."
def new_input(form):
    def f(m, rec, ev, st):
        t = old_input(m, rec, ev, st); old = prose(m, st["state"]); assert t.count(old) == 1 and t.count(A) == 1
        return t if form == "old" else t.replace(old, rewrite.text(X[form, m["id"]], st["state"])).replace(A, B)
    return f

def lines(fn): return {o["id"]: o for o in S.lines(fn) if "steps" in o} if os.path.exists(fn) else {}
def first_true(m, st, rec, ev):
    """Did the first link of a chain matter here: true in a rule at or above the one that decides, whose own conditions hold?"""
    c = ladder.ctx_of(st, rec["fields"], ev); i, _ = ladder.step(m, st["state"], c)
    return any(r["unless"] and all(ladder.holds(a, c) for a in r["if"]) and ladder.holds(r["unless"][0], c) for r in m["rules"][st["state"]][:i+1])
def score(model):
    M = {}; R = {}; H = {i for v in json.load(open("sample_half.json")).values() for i in v}; t = old_tag(model); snap = "subq-snap-1.3"
    for f in sorted(glob.glob("machines/*.json")):
        m = json.load(open(f)); M[m["id"]] = m
        for r in json.load(open("data/" + os.path.basename(f)))["test"]: R[r["id"]] = r
    of = lambda i: M[i.split("#")[0]]
    G = {"old": lines(f"runs/old-{t}__next.jsonl"), "plain": lines(f"runs/plain-{t}__next.jsonl"), "Snap old": lines(f"../runs/{snap}__next.jsonl"), "Snap plain": lines(f"../fix/runs/plain-{snap}__next.jsonl")}
    for name, ids in (("THE 60 FIXED FILES", H), ("ALL 120 FILES", set(R))):
        if name[0] == "A" and not any(i in G["old"] and i not in H for i in R): continue
        V = {k: {i: o for i, o in v.items() if i in ids} for k, v in G.items()}; OK = {k: {i: S.same(o["end"], R[i]["end"]) for i, o in v.items()} for k, v in V.items()}
        OK["today's code"] = {i: S.same(S.rerun(of(i), R[i], S.by_words(of(i), R[i])), R[i]["end"]) for i in ids}; print(name)
        for k, v in OK.items():
            if not v: print(f"{k:12s} no answers yet"); continue
            print(f"{k:12s} files right {sum(v.values())} of {len(v)} | per machine " + " ".join(f"{sum(v[i] for i in v if of(i) is m)}/{sum(of(i) is m for i in v)}" for m in M.values()), end="")
            if k not in V: print(); continue
            P = [s for o in V[k].values() for s in o["steps"]]; sure = [s for s in P if max(s["p"].values()) >= .8]
            print(f" | single moves {sum(s['pick'] == s['right'] for s in P)/len(P):.1%} | sure but wrong {sum(s['pick'] != s['right'] for s in sure)}/{len(sure)}")
            C = collections.defaultdict(lambda: [0, 0])
            for i, o in V[k].items():
                m, r = of(i), R[i]; st = ladder.start(m)
                for ev, s in zip(r["events"], o["steps"]):
                    st = ladder.before(m, st, ev); x = first_true(m, st, r, ev); C[x][0] += s["pick"] != s["right"]; C[x][1] += 1
                    st = ladder.advance(m, st, r["fields"], ev, m["moves"][s["at"]][int(s["pick"][1:]) - 1])
            print("             moves wrong: " + " | ".join(f"{'an exception was in play' if x else 'no exception in play'} {a}/{n} ({a/n:.1%})" for x, (a, n) in sorted(C.items(), reverse=True)))
        for a, b in (("plain", "old"), ("old", "Snap old"), ("plain", "Snap plain"), ("plain", "today's code")):
            k = [i for i in ids if i in OK[a] and i in OK[b]]
            if k: p = sum(OK[a][i] and not OK[b][i] for i in k); q = sum(OK[b][i] and not OK[a][i] for i in k); print(f"  {a} | against {b}: {len(k)} files, only the first right {p}, only the second right {q}, net {p-q:+d}, chance {S.signs(p, q):.4f}")
        print()

if __name__ == "__main__":
    if FORM == "score": score(sys.argv[1] if len(sys.argv) > 1 else "nemotron-3.5-decision:8b-nvfp4")
    elif FORM in FORMS:
        if "--arm" in sys.argv: raise SystemExit("Leave --arm out: this test only asks for the next move.")
        if "--all" in sys.argv: sys.argv.remove("--all")
        elif "--sample" not in sys.argv: sys.argv += ["--sample", "half"]
        kit.next_input = new_input(FORM); kit.tag = lambda model: f"{FORM}-{old_tag(model)}"; kit.main()
    else: print(__doc__)
