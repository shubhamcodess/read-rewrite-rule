"""Test 2a: a learned reader without a decision model. Trained on practice notes only. Calls no model. Run from the kit's folder: python3 last/learned.py"""
import sys, os, json, glob, re, math, random, collections
sys.path.insert(0, "."); import score as S
def feats(t):
    w = ["<"] + re.findall(r"[a-z0-9]+", t.lower().replace("'", "")) + [">"]
    return {" ".join(w[i:i+n]) for n in (1, 2, 3) for i in range(len(w)-n+1)}
D = []
for f in sorted(glob.glob("machines/*.json")):
    m = json.load(open(f)); D.append((m, json.load(open("data/" + os.path.basename(f)))))
def train(X, epochs=6, rate=.1, l2=1e-4):
    w = collections.defaultdict(float); b = 0.; rng = random.Random(1); X = list(X)
    for ep in range(epochs):
        rng.shuffle(X)
        for x, y in X:
            z = b + sum(w[k] for k in x); g = 1/(1+math.exp(-max(-30, min(30, z)))) - y
            b -= rate*g
            for k in x: w[k] -= rate*(g + l2*w[k])
    return w, b
def main():
    out = open("last/runs/learned__facts.jsonl", "w")
    for pack in sorted({m["pack"] for m, _ in D}):
        T = collections.defaultdict(dict)
        for m, d in D:
            if m["pack"] != pack: continue
            for r in d["practice"]:
                for e in r["events"]:
                    if "note" in e:
                        for k, v in e["facts"].items(): T[k][e["note"]] = v
        F = {}
        W = {}
        for k, t in T.items(): W[k] = train([(F.setdefault(n, feats(n)), float(v)) for n, v in t.items()])
        for m, d in D:
            if m["pack"] != pack: continue
            for r in d["test"]:
                if "note" not in r["events"][0]: continue
                fs = []
                for e in r["events"]:
                    x = feats(e["note"]); p = {}
                    for k in m["facts"]:
                        w, b = W[k]; p[k] = 1/(1+math.exp(-max(-30, min(30, b + sum(w[q] for q in x if q in w)))))
                    fs.append(dict(p=p))
                out.write(json.dumps(dict(id=r["id"], facts=fs)) + "\n")
if __name__ == "__main__": os.makedirs("last/runs", exist_ok=True); main()
