"""Test 2b: an ordinary language model reads the notes, code decides. SubQ Savant, hosted. Finished files are skipped.
From the kit's folder: python3 last/chat_reader.py subq-savant-1.4   (add --fake to check without a model)"""
import sys, os, json, glob, time, random, re, threading, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "."); import run as kit; from ladder import PACKS
MODEL = sys.argv[1]; FAKE = "--fake" in sys.argv; CAP = 1.00; PER_MIN = 200          # stop at one dollar; the lowest tier allows 250 calls a minute
if not (FAKE or MODEL.startswith("subq-savant")): print("skipped: the chat model for this test is now SubQ Savant"); raise SystemExit
LOCK = threading.Lock(); NEXT = [0.0]; T = dict(calls=0, tin=0, tout=0)
def cost(): return (T["tin"] * .05 + T["tout"] * .25) / 1e6
def wait():
    with LOCK: t = max(time.time(), NEXT[0]); NEXT[0] = t + 60 / PER_MIN
    time.sleep(max(0, t - time.time()))
def ask(m, note):
    P = PACKS[m["pack"]]; F = m["facts"]
    if FAKE: return {f: random.random() > .5 for f in F}
    text = (f'Note on the file: "{note}"\n\nFor each item, does the note say that this happened? If the note is silent, or says it did not happen, answer false.\n'
            + "\n".join(f"- {f}: {P['facts'][f]}" for f in F) + "\n\nAnswer only with one JSON object that has true or false for each item name.")
    body = json.dumps(dict(model=MODEL, reasoning_effort="low", messages=[dict(role="user", content=text)])).encode(); key = kit.subq_key(); err = ""
    for n in range(6):
        if cost() > CAP: raise SystemExit("Stopped at the cost cap. Everything so far is saved.")
        wait()
        try:
            with kit.WEB.open(urllib.request.Request(kit.SUBQ + "/v1/chat/completions", body, {"Content-Type": "application/json", "Authorization": "Bearer " + key}), timeout=180) as r: d = json.load(r)
            u = d.get("usage") or {}
            with LOCK: T["calls"] += 1; T["tin"] += u.get("prompt_tokens", 0); T["tout"] += u.get("completion_tokens", 0)
            a = json.loads(re.search(r"\{.*\}", d["choices"][0]["message"]["content"], re.S).group(0))
            if all(isinstance(a.get(f), bool) for f in F): return {f: a[f] for f in F}
            err = "an item was missing"
        except urllib.error.HTTPError as e:
            err = f"{e.code}: " + e.read(300).decode("utf-8", "replace").replace(key, "[key]")
            if e.code not in (429, 500, 502, 503, 504, 529): raise SystemExit("Savant said " + err)
            time.sleep(5 * 2 ** n)
        except (OSError, ValueError, KeyError, AttributeError, TypeError) as e: err = type(e).__name__; time.sleep(2 ** n)
    raise SystemExit("No usable answer from Savant. Saved so far; start again later. Last: " + err)
os.makedirs("last/runs", exist_ok=True); fn = f"last/runs/{'fake' if FAKE else MODEL}__facts.jsonl"; done = set()
if os.path.exists(fn) and not FAKE:
    for l in open(fn):
        try: done.add(json.loads(l)["id"])
        except ValueError: pass
J = [(m, r) for f in sorted(glob.glob("machines/*text-messy*.json")) for m in [json.load(open(f))] for r in json.load(open("data/" + os.path.basename(f)))["test"] if r["id"] not in done]
N = [len(done)]
with open(fn, "w" if FAKE else "a") as out, ThreadPoolExecutor(6) as pool:
    def one(x):
        m, r = x; fs = [dict(p={k: float(v) for k, v in ask(m, e["note"]).items()}) for e in r["events"]]
        with LOCK:
            out.write(json.dumps(dict(id=r["id"], facts=fs)) + "\n"); out.flush(); N[0] += 1
            if N[0] % 20 == 0: print(f"  reads: {N[0]} of 120 files, {T['calls']} calls, ${cost():.3f}", flush=True)
    F = [pool.submit(one, x) for x in J]
    try:
        for f in F: f.result()
    except BaseException:
        for f in F: f.cancel()
        raise
print(f"done: {N[0]} files in {fn}, {T['calls']} calls, {T['tin']:,} tokens in, {T['tout']:,} out, about ${cost():.3f}")
