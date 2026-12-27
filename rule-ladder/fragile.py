"""Seen afterwards, no marks: which records should a person check? Uses saved answers only, calls no model. Run in the kit's folder.
A record is sent to a person if (any) one of its facts is unsure, or (fragile) flipping one unsure fact alone changes the end of the record."""
import sys, json, glob, copy; sys.path.insert(0, "."); import score as S
RS = {}
for f in glob.glob("machines/*.json"):
    m = json.load(open(f))
    for r in json.load(open(f"data/{m['id']}.json"))["test"]: RS[r["id"]] = (m, r)
L = [o for o in S.lines("runs/subq-snap-1.3__facts.jsonl") if o["id"] in RS]
for c in ("text-messy", "all-hard", "extreme"):
    X = [o for o in L if RS[o["id"]][0]["cell"] == c]
    for t in (.8, .9, .95, .99):
        A = {"any": [0, 0, 0], "fragile": [0, 0, 0]}                     # sent, kept, kept and right
        wrong = 0
        for o in X:
            m, r = RS[o["id"]]; said = [{k: v > .5 for k, v in x["p"].items()} for x in o["facts"]]; end = S.rerun(m, r, said); ok = S.same(end, r["end"]); wrong += not ok
            un = [(i, k) for i, x in enumerate(o["facts"]) for k, v in x["p"].items() if max(v, 1 - v) < t]; fr = False
            for i, k in un:
                s = copy.deepcopy(said); s[i][k] = not s[i][k]
                if not S.same(S.rerun(m, r, s), end): fr = True; break
            for n, flag in (("any", bool(un)), ("fragile", fr)):
                A[n][0] += flag; A[n][1] += not flag; A[n][2] += (not flag) and ok
        print(c, "unsure below", t, "| records", len(X), "wrong", wrong, "|", " | ".join(f"{n}: sent {a[0]} ({a[0]/len(X):.0%}), wrong ones caught {wrong-(a[1]-a[2])} of {wrong}, right among kept {a[2]} of {a[1]} ({a[2]/max(1,a[1]):.0%})" for n, a in A.items()))
