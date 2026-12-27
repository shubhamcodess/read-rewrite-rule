"""Makes every plotted number and the cost numbers from the raw answers. Run inside the kit's folder: python3 make_data.py <output folder>"""
import sys, json, glob; sys.path.insert(0, "."); import score as S
OUT = sys.argv[1]; Z = "runs/subq-snap-1.3__"; RS = {}
for f in sorted(glob.glob("machines/*.json")):
    m = json.load(open(f))
    for r in json.load(open(f"data/{m['id']}.json"))["test"]: RS[r["id"]] = (m, r)
def ok(o):
    m, r = RS[o["id"]]
    if "facts" in o: return S.same(S.rerun(m, r, [{k: v > .5 for k, v in x["p"].items()} if x else None for x in o["facts"]]), r["end"])
    return S.same(o["end"], r["end"])
A = {a: [o for o in S.lines(Z + a + ".jsonl") if o["id"] in RS] for a in ("facts", "next", "rules")}
cells = [("mid", "Middle"), ("size-big", "12 steps"), ("memory-2", "Memory"), ("checks-16", "16 rules"), ("exc-3", "Nested exc."), ("text-messy", "Messy notes"), ("all-hard", "Hardest"), ("extreme", "Largest")]
with open(OUT + "/levels.dat", "w") as w:
    w.write("x reads walks words\n")
    for i, (c, n) in enumerate(cells):
        v = []
        for a in ("facts", "next"):
            k = [ok(o) for o in A[a] if RS[o["id"]][0]["cell"] == c]; v.append(f"{100*sum(k)/len(k):.1f}" if k else "nan")
        k = [S.same(S.rerun(m, r, S.by_words(m, r)), r["end"]) for m, r in RS.values() if m["cell"] == c]; v.append(f"{100*sum(k)/len(k):.1f}")
        w.write(f"{i} {' '.join(v)}\n"); print(n, v)
for c in ("mid", "text-messy", "all-hard"):
    for a in ("next", "rules", "facts"):
        L = [o for o in A[a] if RS[o["id"]][0]["cell"] == c]; t = sum((s or {}).get("tok") or 0 for o in L for s in (o.get("steps") or o.get("facts"))); k = sum(map(ok, L)); n = len(L)
        d = t / n * 1000 * .04 / 1e6; print(c, a, "files", n, "right", k, "tokens a file", round(t / n), "dollars per 1000 files %.3f, per 1000 right %.3f" % (d, d * n / k))
# errors by step: how a small slip grows along the chain (hardest level, model picks the move)
for c in ("all-hard", "text-messy", "exc-3"):
    L = [o for o in A["next"] if RS[o["id"]][0]["cell"] == c]; print(c, "single moves right", round(sum(s["pick"] == s["right"] for o in L for s in o["steps"]) / sum(len(o["steps"]) for o in L), 3))
