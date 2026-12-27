"""Test records, notes and reference answers for every machine."""
import json, random, glob, os, sys
from ladder import *
FILL = {"coldchain": ["Photos are on the shared drive.","Called back, no answer first time.","Copy of the CMR attached.","Weather was fine all day.","Paperwork came in one bundle.","Dock was busy, sorry for the short note.","File checked against the booking.","Contact person is on leave until Monday."],
        "gensets": ["Photos are on the shared drive.","Called back, no answer first time.","Job card attached.","Yard was busy, sorry for the short note.","Paint scratched on one corner, normal wear.","Keys are on the board.","Checked against the hire sheet.","Contact person is on leave until Monday."]}
SN = {p: json.load(open(f"snips_{p}.json")) for p in PACKS}

def note(rng, pack, facts, style, half):
    """half: 'practice' uses the first four snippets of each list, 'test' the last four."""
    cut = (lambda l: l[:4]) if half == "practice" else (lambda l: l[4:])
    parts, src = [], {}
    for f, v in facts.items():
        if not v and rng.random() < .5: src[f] = "silent"; continue
        k = f"{'true' if v else 'false'}_{style}"; x = rng.choice(cut(SN[pack][f][k])); parts.append(x); src[f] = k
    parts.append(rng.choice(FILL[pack])); rng.shuffle(parts)
    return " ".join(p if p[-1] in ".!?" else p + "." for p in parts), src

def make(m, n, seed, half="test"):
    """Pick n records that touch as many rules, exceptions and states as they can."""
    P = PACKS[m["pack"]]; rng = random.Random(f"{m['id']}|{seed}|{half}"); style = CELLS[m["cell"]]["text"]
    pool = [record(rng, P, m["facts"], m["steps"]) for _ in range(600)]
    paths = [run(m, r) for r in pool]; seen, take = {}, []
    left = set(range(len(pool)))
    for _ in range(n):
        cand = rng.sample(sorted(left), 60)
        g = lambda i: sum(1 / (1 + seen.get((p["at"], p["rule"]), 0)) for p in paths[i][1])
        b = max(cand, key=g); left.discard(b); take.append(b)
        for p in paths[b][1]: seen[p["at"], p["rule"]] = seen.get((p["at"], p["rule"]), 0) + 1
    out = []
    for j, i in enumerate(take):
        r, (end, path) = pool[i], paths[i]
        for e in r["events"]:
            if style != "fields": e["note"], e["src"] = note(rng, m["pack"], e["facts"], style, half)
        out.append(dict(id=f"{m['id']}#{j}", **r, path=path, end=dict(state=end["state"], marks=end["marks"])))
    return out, len(seen)

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True); tot = dec = 0; rows = []
    for fn in sorted(glob.glob("machines/*.json")):
        m = json.load(open(fn)); recs, touched = make(m, 20, 1); prac, _ = make(m, 10, 2, "practice")
        json.dump(dict(test=recs, practice=prac), open(f"data/{m['id']}.json", "w"), indent=0)
        mv = {}
        for r in recs:
            for p in r["path"]: k = (p["at"], json.dumps(p["move"])); mv[k] = mv.get(k, 0) + 1
        best = {}; 
        for (s, k), c in mv.items(): best[s] = max(best.get(s, 0), c)
        d = sum(mv.values()); tot += len(recs); dec += d; nr = sum(map(len, m["rules"].values()))
        rows.append([m["id"], nr, touched, d, round(sum(best.values()) / d, 2), m["left_weak"]])
    json.dump(rows, open("check_rows.json", "w"))
    for c in CELLS:
        x = [r for r in rows if r[0].split("-", 1)[1].rsplit("-", 1)[0] == c]
        if x: print(f"{c:14s} machines {len(x)} rules {sum(r[1] for r in x)/len(x):.0f} touched {sum(r[2] for r in x)/sum(r[1] for r in x):.0%} moves {sum(r[3] for r in x)} commonest-move {sum(r[4]*r[3] for r in x)/sum(r[3] for r in x):.0%} weak {sum(r[5] for r in x)}")
    print("records", tot, "moves", dec)
