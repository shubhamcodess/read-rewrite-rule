"""Scores saved runs. Never calls a model."""
import json, glob, math, os
from ladder import *
import words
def ci(k, n, z=1.96):
    if not n: return "-"
    p = k / n; d = 1 + z * z / n; c = p + z * z / 2 / n; h = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n); return f"{k/n:4.0%} ({(c-h)/d:.0%}-{(c+h)/d:.0%}) n={n}"
def same(a, b): return a["state"] == b["state"] and sorted(a["marks"]) == sorted(b["marks"])
def rerun(m, rec, facts):
    r = json.loads(json.dumps(rec))
    for e, f in zip(r["events"], facts): e["facts"] = f or e["facts"]
    return run(m, r)[0]
def by_words(m, rec): return [words.facts_in(e["note"], m["pack"], m["facts"]) if "note" in e else None for e in rec["events"]]
def signs(b, c):
    """Exact two-sided sign test on the files where only one of the two is right."""
    n = b + c; return min(1, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n) if n else 1
def versus(w, code, name="code"): 
    b = sum(x and not y for x, y in zip(w, code)); c = sum(y and not x for x, y in zip(w, code)); return f" | against {name} on the same files: {b-c:+d} files (only AI right {b}, only {name} right {c}, chance {signs(b, c):.3f})"
def lines(fn):
    """Another run may be writing at this moment: a line that isn't finished yet is left out."""
    out = []
    for l in open(fn):
        try: out.append(json.loads(l))
        except ValueError: pass
    return out
def main(ids=None, only=""):
    SAVED = {}
    MS = {}; RS = {}
    for f in glob.glob("machines/*.json") + glob.glob("changes/*.json"):
        m = json.load(open(f)); MS[m["id"]] = m
        if "~" not in m["id"]:
            for r in json.load(open(f"data/{m['id']}.json"))["test"]:
                if not ids or r["id"] in ids: RS[r["id"]] = (m, r)
    if ids: print(f"Small run: only the {len(RS)} fixed files are scored, for code and for every model.")
    print("\nToday's code: rules in code, notes read by word lists. Whole files right."); 
    for c in CELLS:
        x = [(m, r) for m, r in RS.values() if m["cell"] == c]
        if x: print(f"  {c:12s}", ci(sum(same(rerun(m, r, by_words(m, r)), r["end"]) for m, r in x), len(x)))
    print("\nThe floor: nobody reads the note, every fact is taken as 'no', code walks the rules. Whole files right.")
    for c in CELLS:
        x = [(m, r) for m, r in RS.values() if m["cell"] == c and "note" in r["events"][0]]
        if x: print(f"  {c:12s}", ci(sum(same(rerun(m, r, [{k: False for k in e["facts"]} for e in r["events"]]), r["end"]) for m, r in x), len(x)))
    FN = sorted(glob.glob("runs/*__*.jsonl")); FN = [f for f in FN if "/fake__" not in f] or FN; FN = [f for f in FN if os.path.basename(f).startswith(only)]
    for fn in FN:
        L = lines(fn); print("\n" + os.path.basename(fn)[:-6])
        if ids: L = [o for o in L if "id" in o and o["id"].partition("~")[0] in RS]
        if fn.endswith("__doubt.jsonl"):
            if ids: print("  not part of the small run"); continue
            for k in ("true_clear", "true_messy", "false_clear", "false_messy", "unclear"):
                v = [x["p"] for x in L if x["kind"] == k]; sure = sum(p >= .8 or p <= .2 for p in v)
                print(f"  {k:12s} sure {ci(sure, len(v))}" + ("" if k == "unclear" else f" | right {ci(sum((p > .5) == (k[0] == 't') for p in v), len(v))}")); 
            continue
        long = sum("too_long" in o for o in L); L = [o for o in L if "too_long" not in o]
        ref = sum("refused" in o for o in L); L = [o for o in L if "refused" not in o]
        if long: print(f"  {long} files were too long for this model and are left out")
        if ref: print(f"  {ref} files were refused by the model's own filter and are left out")
        for c in CELLS:
            g = []
            for o in L:
                rid, _, ch = o["id"].partition("~"); m, r = RS[rid]
                if m["cell"] == c: g.append((o, MS[m["id"] + "~" + ch] if ch else m, r, MS[m["id"] + "~" + ch]["ends"][int(rid.split("#")[1])] if ch else r["end"]))
            if not g: continue
            o0 = g[0][0]; sec = sum(o["sec"] for o, *_ in g) / len(g); line = f"  {c:12s}"
            if "steps" in o0:
                S = [s for o, *_ in g for s in o["steps"] if s["right"]]; done = [x for x in g if x[0]["end"]["state"] != "PARKED FOR A PERSON"]; un = sum(max(s["p"].values()) < .8 for s in S)
                good = [same(o['end'], e) for o, m, r, e in g]; SAVED[os.path.basename(fn)[:-6], c] = {o["id"]: x for (o, *_), x in zip(g, good)}
                line += f" whole files right {ci(sum(same(o['end'], e) for o, m, r, e in done), len(done))} | finished {len(done)}/{len(g)} | single moves right {ci(sum(s['pick'] == s['right'] for s in S), len(S))} | moves under 0.8: {un/len(S):.0%}"
                sw = [s for s in S if max(s["p"].values()) >= .8]; line += f" | sure but wrong {ci(sum(s['pick'] != s['right'] for s in sw), len(sw))}"
                Y = [(y > .5, t) for s in S if "yes" in s for y, t in zip(s["yes"][:-1], s["truth"][:-1])]
                if Y: line += f" | single rules judged right {ci(sum(a == b for a, b in Y), len(Y))}"
                if ids and "~" not in g[0][0]["id"]: line += versus(good, [same(rerun(m, r, by_words(m, r)), r["end"]) for o, m, r, e in g])
            elif "facts" in o0:
                ok = okw = fk = fn_ = un = 0; good = []
                for o, m, r, e in g:
                    F = [{k: v > .5 for k, v in x["p"].items()} if x else None for x in o["facts"]]; W = by_words(m, r)
                    M = [{k: (v > .5 if not .2 < v < .8 else w[k]) for k, v in x["p"].items()} if x else None for x, w in zip(o["facts"], W)]
                    good.append(same(rerun(m, r, F), e)); ok += good[-1]; okw += same(rerun(m, r, M), e)
                    for x, ev in zip(o["facts"], r["events"]):
                        if x:
                            for k, v in x["p"].items(): fn_ += 1; fk += (v > .5) == ev["facts"][k]; un += .2 < v < .8
                line += f" whole files right {ci(ok, len(g))} | unsure facts to word lists {ci(okw, len(g))} | facts right {ci(fk, fn_)} | unsure {un/max(1, fn_):.0%}"
                if ids: line += versus(good, [same(rerun(m, r, by_words(m, r)), r["end"]) for o, m, r, e in g])
            else: line += f" end state right (marks not asked) {ci(sum(max(o['alone']['p'], key=o['alone']['p'].get) == e['state'] for o, m, r, e in g), len(g))}"
            print(line + f" | {sec:.1f} s a file")
    if ids:
        print("\nAsking rule by rule against asking for the move")
        for (n, c), v in SAVED.items():
            w = SAVED.get((n.replace("__rules", "__next"), c))
            if n.endswith("__rules") and w: k = [i for i in v if i in w]; print(f"  {n[:-7]} {c}: {len(k)} files" + versus([v[i] for i in k], [w[i] for i in k], "asking for the move").replace("only AI", "only rule by rule"))
if __name__ == "__main__": main()
