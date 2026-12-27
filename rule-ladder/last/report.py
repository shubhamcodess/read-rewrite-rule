"""Scores the last three tests from saved answers. Calls no model. From the kit's folder: python3 last/report.py"""
import sys, os, json, glob
sys.path.insert(0, "."); import score as S
RS = {}
for f in glob.glob("machines/*.json"):
    m = json.load(open(f))
    for r in json.load(open("data/" + os.path.basename(f)))["test"]: RS[r["id"]] = (m, r)
def load(fn):
    out = {}
    for o in S.lines(fn) if os.path.exists(fn) else []:
        if o.get("id") not in RS: continue
        m, r = RS[o["id"]]
        if "facts" in o:
            said = [{k: v > .5 for k, v in x["p"].items()} if x else None for x in o["facts"]]; out[o["id"]] = S.same(S.rerun(m, r, said), r["end"])
            for e, s in zip(r["events"], said):
                if s: HIT.setdefault((fn, m["cell"]), []).extend(e["facts"][k] == v for k, v in s.items())
        elif "end" in o: out[o["id"]] = S.same(o["end"], r["end"])
    return out
HIT = {}; N = "nemotron-3.5-decision_8b-nvfp4"; Z = "subq-snap-1.3"; Q = "subq-savant-1.4"; FN = {}
for n, fn in {"Nemotron reads": f"runs/{N}__facts.jsonl", "Nemotron picks the move": f"runs/{N}__next.jsonl", "Nemotron rule by rule": f"runs/{N}__rules.jsonl", "Nemotron old wording": f"second/runs/old-{N}__next.jsonl", "Nemotron plain and/or": f"second/runs/plain-{N}__next.jsonl",
              "Snap reads": f"runs/{Z}__facts.jsonl", "Snap picks the move": f"runs/{Z}__next.jsonl", "Snap rule by rule": f"runs/{Z}__rules.jsonl", "learned reads": "last/runs/learned__facts.jsonl", "chat model reads": f"last/runs/{Q}__facts.jsonl"}.items(): FN[n] = fn
G = {n: load(fn) for n, fn in FN.items()}
G["word lists"] = {i: S.same(S.rerun(m, r, S.by_words(m, r)), r["end"]) for i, (m, r) in RS.items()}
def show(cell):
    print(f"\n{cell}")
    for n, g in G.items():
        v = {i: x for i, x in g.items() if RS[i][0]["cell"] == cell}
        if v:
            pm = {}
            for i, x in v.items(): pm.setdefault(i.split("#")[0], []).append(x)
            h = HIT.get((FN.get(n), cell)); print(f"  {n:24s} {sum(v.values())} of {len(v)} | per machine " + " ".join(f"{sum(x)}/{len(x)}" for _, x in sorted(pm.items())) + (f" | facts right {sum(h)/len(h):.1%}" if h else ""))
def pair(cell, a, b):
    I = [i for i in G[a] if i in G[b] and RS[i][0]["cell"] == cell]
    if I: p = sum(G[a][i] and not G[b][i] for i in I); q = sum(G[b][i] and not G[a][i] for i in I); print(f"  {cell}: {a} against {b}: {len(I)} files, only the first {p}, only the second {q}, chance {S.signs(p, q):.4f}")
for c in ("all-easy", "mid", "exc-3", "text-messy", "all-hard", "sensible"): show(c)
print("\nPairs, same file")
for x in (("exc-3", "Nemotron reads", "Nemotron old wording"), ("exc-3", "Nemotron reads", "Nemotron plain and/or"), ("exc-3", "Nemotron reads", "word lists"), ("text-messy", "Nemotron reads", "word lists"), ("text-messy", "Nemotron reads", "Nemotron picks the move"), ("text-messy", "Nemotron reads", "Snap reads"),
          ("text-messy", "learned reads", "word lists"), ("text-messy", "Snap reads", "learned reads"), ("text-messy", "Snap reads", "chat model reads"), ("text-messy", "chat model reads", "word lists"), ("mid", "Snap reads", "learned reads"), ("all-hard", "Snap reads", "learned reads"), ("sensible", "Snap reads", "Snap picks the move"), ("sensible", "Snap reads", "word lists")): pair(*x)
