"""Runs a decision model on the rule ladder. Plain Python 3.10+, no installs.

  python3 run.py --model tev1:4b --arm next  --limit 5          (a quick look)
  python3 run.py --model tev1:4b --arm next                     (state machine + current state + model picks the move)
  python3 run.py --model tev1:4b --arm facts                    (model reads the notes, code runs the rules)
  python3 run.py --model tev1:4b --arm rules                    (model says yes or no per rule, code takes the first yes)
  python3 run.py --model tev1:4b --arm alone                    (whole record, all rules, one answer: the final state)
  python3 run.py --fake --arm next                              (no model at all: checks the kit itself)
  python3 run.py --model subq-snap-1.3 --arm next --sample small       (hosted; key from DECISION_API_KEY or ~/.config/rule-ladder/key.env)
  python3 run.py --model gemini-decision-2 --arm next --sample small   (hosted; key from GEMINI_API_KEY)
  python3 run.py --score                                        (add --sample small to score only the 120 files of the small run)

Local Ollama 0.35 or newer is the default address. It never gets a key. Each hosted model's key goes to that model's own address and nowhere else.
Every answer is saved in runs/, so a stopped run picks up where it left off, and scoring never calls a model.
"""
import argparse, json, os, glob, time, urllib.request, urllib.error, random, hashlib, sys, datetime, collections, threading, concurrent.futures
from ladder import *
import words
CTX = {}; LOCK = threading.Lock(); STOP = threading.Event()
def tag(model): return model.replace("/", "_").replace(":", "_")
class TooLong(Exception): pass
class Refused(Exception): pass
class Halt(Exception): pass

# ---------- Subquadratic's hosted decision model ----------
SUBQ = "https://api.subq.ai"; SUBQ_PRICE = 0.04      # dollars per million text tokens in, list price seen 27 December 2026; answers are free
KEYFILE = "~/.config/rule-ladder/key.env"; SPENT = [0, 0]

def subq_key():
    k = os.environ.get("DECISION_API_KEY", "").strip(); fn = os.path.expanduser(KEYFILE)
    if not k and os.path.exists(fn):
        for l in open(fn):
            l = l.strip().removeprefix("export ").strip()
            if l.startswith("DECISION_API_KEY="): k = l.split("=", 1)[1].strip().strip("'\"")
    if not k or any(c.isspace() or not c.isprintable() for c in k): raise SystemExit(f"No usable key found. Save it on this computer in {KEYFILE} as DECISION_API_KEY=... Never put it in a chat.")
    return k

def call_subq(a, state, questions, model):
    if a.url: raise SystemExit("Leave out --url: this key is only ever sent to " + SUBQ)
    key = subq_key(); clean = lambda t: t.replace(key, "[key]"); msg = ""
    body = json.dumps({"model": model, "state": state, "questions": questions, "store": False}).encode()
    for n in range(7):
        if STOP.is_set(): raise Halt()
        try:
            with WEB.open(urllib.request.Request(SUBQ + "/v1/systemone", body, {"Content-Type": "application/json", "Authorization": "Bearer " + key}), timeout=120) as r: d = json.load(r)
            t = (d.get("usage") or {}).get("input_tokens")
            with LOCK: SPENT[0] += t or 0; SPENT[1] += 1
            if set(d.get("answers") or {}) != set(questions): raise Refused("answers missing")
            return d["answers"], {"input_tokens": t}
        except urllib.error.HTTPError as e:
            msg = clean(e.read(600).decode("utf-8", "replace")); low = msg.lower()
            if e.code == 402: raise SystemExit("The account is out of credit. Everything so far is saved: add credit, then start the same command again.")
            if e.code == 400 and any(w in low for w in ("context", "too long", "token")): raise TooLong(msg[:200])
            if e.code == 429 or e.code >= 500:
                w = (e.headers.get("Retry-After") or "").strip(); STOP.wait(min(120, float(w)) if w.replace(".", "", 1).isdigit() else a.nap * 2 ** n * (1 + random.random()) / 2); continue
            raise SystemExit(f"Subquadratic said {e.code}: {msg[:300]}")
        except (OSError, ValueError) as e: msg = clean(str(e)); STOP.wait(a.nap * 2 ** n)
    raise SystemExit("Subquadratic kept refusing or didn't answer. Everything so far is saved: start the same command again later. Last message: " + msg[:300])

def bill(model):
    """Adds this run's tokens to a small count in runs/, so a stopped run is still counted. No key is in it."""
    if not SPENT[1]: return
    fn = "runs/tokens.json"; d = json.load(open(fn)) if os.path.exists(fn) else {}; d[model] = d.get(model, 0) + SPENT[0]; json.dump(d, open(fn, "w"))
    print(f"tokens this time: {SPENT[0]:,} in {SPENT[1]} calls, about ${SPENT[0]*SUBQ_PRICE/1e6:.3f}. So far in all: {d[model]:,}, about ${d[model]*SUBQ_PRICE/1e6:.3f} at the list price of ${SUBQ_PRICE} per million.")

# ---------- Google's hosted decision model ----------
GOOGLE = "https://generativelanguage.googleapis.com"
RPM, TPM, RPD = 180, 45000, 9800        # a little under the free limits listed in December 2026: 200 a minute, 50,000 tokens a minute, 10,000 a day
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None                 # the key is never carried to another address
WEB = urllib.request.build_opener(NoRedirect); WINDOW = collections.deque()

def google_day():
    """The daily limit resets at midnight Pacific time."""
    try:
        from zoneinfo import ZoneInfo; return datetime.datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()
    except Exception: return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=8)).date().isoformat()

def day_count(add=0):
    fn = "runs/gemini_day.json"; d = json.load(open(fn)) if os.path.exists(fn) else {}; k = google_day(); d = {k: d.get(k, 0) + add}
    if add: json.dump(d, open(fn, "w"))
    return d[k]

def wait_for_room(tokens):
    while True:
        now = time.time()
        while WINDOW and now - WINDOW[0][0] >= 60: WINDOW.popleft()
        if not WINDOW or (len(WINDOW) < RPM and sum(w[1] for w in WINDOW) + tokens <= TPM): return
        time.sleep(max(.05, 60 - (now - WINDOW[0][0])))

def to_google(questions):
    """Same words as for the other models; Google names the two yes/no descriptions differently."""
    return {k: {**q, "criteria": {"true_description": q["criteria"]["true"], "false_description": q["criteria"]["false"]}} if q["type"] == "noul" else q for k, q in questions.items()}

def call_google(a, state, questions, model):
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not key: raise SystemExit("No key found. Set GEMINI_API_KEY in this Terminal window first. Never put the key in a file or a chat.")
    if a.url: raise SystemExit("Leave out --url: this key is only ever sent to " + GOOGLE)
    body = json.dumps({"model": model, "input": state, "questions": to_google(questions)}).encode(); clean = lambda t: t.replace(key, "[key]"); msg = ""
    for n in range(6):
        if day_count() >= RPD: raise SystemExit("Today's free limit is nearly used up. Everything so far is saved: start the same command again after midnight Pacific time.")
        wait_for_room(len(body) // 3); slot = [time.time(), len(body) // 3]; WINDOW.append(slot); day_count(1)
        try:
            with WEB.open(urllib.request.Request(GOOGLE + "/v1beta/decisions", body, {"Content-Type": "application/json", "x-goog-api-key": key}), timeout=120) as r: d = json.load(r)
            use = d.get("usage") or {}; slot[1] = use.get("total_input_tokens") or slot[1]
            if set(d.get("answers") or {}) != set(questions): raise Refused(clean(json.dumps(d.get("prompt_feedback") or "answers missing"))[:200])
            return d["answers"], {"input_tokens": use.get("total_input_tokens")}
        except urllib.error.HTTPError as e:
            msg = clean(e.read(600).decode("utf-8", "replace")); low = msg.lower()
            if e.code == 400 and any(w in low for w in ("safety", "prohibited", "blocklist", "content_blocked")): raise Refused(msg[:200])
            if e.code == 429 or e.code >= 500:
                wait = e.headers.get("Retry-After", ""); time.sleep(min(120, int(wait)) if wait.isdigit() else a.nap * 2 ** n); continue
            raise SystemExit(f"Google said {e.code}: {msg[:300]}")
        except (OSError, ValueError) as e: msg = clean(str(e)); time.sleep(a.nap * 2 ** n)
    raise SystemExit("Google kept refusing or didn't answer. Everything so far is saved: start the same command again later. Last message: " + msg[:300])

def ask(a, state, questions, model=None):
    """Every answer is cached, so the same question is never paid for twice."""
    if STOP.is_set(): raise Halt()
    model = model or a.model; key = hashlib.sha256(json.dumps([model, state, questions], sort_keys=True).encode()).hexdigest()
    with LOCK:
        if not CTX:
            os.makedirs("runs", exist_ok=True); CTX["cache"] = {}; own = f"runs/cache-{tag(a.model)}.jsonl"     # one file per model, so two runs can go at the same time
            for fn in ("runs/cache.jsonl", own):                        # the first is the shared file of the first run, only read
                for l in open(fn) if os.path.exists(fn) else []:
                    try: x = json.loads(l); CTX["cache"][x[0]] = (x[1], x[2])
                    except ValueError: pass                 # a line cut short by a stop
            CTX["file"] = open(own, "a"); CTX["file"].write("\n")
    with LOCK:
        if key in CTX["cache"]: return CTX["cache"][key]
    out = call(a, state, questions, model)
    with LOCK:
        CTX["cache"][key] = out
        if not a.fake: CTX["file"].write(json.dumps([key, *out]) + "\n"); CTX["file"].flush()
    return out

def call(a, state, questions, model):
    if a.fake:
        rng = random.Random(hashlib.md5((state + json.dumps(questions)).encode()).hexdigest()); ans = {}
        for q, d in questions.items():
            if d["type"] == "noul": ans[q] = {"type": "noul", "noul": rng.random()}
            else:
                w = {k: rng.random() ** 3 for k in d["criteria"]}; t = sum(w.values()); p = {k: v / t for k, v in w.items()}
                ans[q] = {"type": "choice", "choice": max(p, key=p.get), "probabilities": p}
        return ans, {"input_tokens": len(state) // 4}
    if model.startswith("gemini"): return call_google(a, state, questions, model)
    if model.startswith("subq-"): return call_subq(a, state, questions, model)
    h = {"Content-Type": "application/json"}                     # no key here, ever
    body = json.dumps({"model": model, "state": state, "questions": questions}).encode()
    for n in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request((a.url or "http://localhost:11434").rstrip("/") + "/v1/systemone", body, h), timeout=180) as r:
                d = json.load(r); return d["answers"], d.get("usage", {})
        except urllib.error.HTTPError as e:
            msg = e.read(300).decode("utf-8", "replace")
            if e.code in (400, 413, 422) and any(w in msg.lower() for w in ("context", "too long", "token", "length")): raise TooLong(msg)
            if e.code not in (429, 500, 502, 503, 529): raise SystemExit(f"The model server said {e.code}: {msg}")
        except (OSError, ValueError) as e: msg = str(e)
        time.sleep(2 ** n * 2)
    raise SystemExit("No answer from the model server: " + msg)

def money(x): return f"{x:,}"

def show_fields(m, rec):
    P = PACKS[m["pack"]]
    return "\n".join([f"- {x[1]}: {money(rec['fields'][x[0]])}{' ' + x[2] if x[2] else ''}" for x in P["nums"]] + [f"- {x[1]}: {rec['fields'][x[0]]}" for x in P["enums"]])

def show_event(m, ev):
    P = PACKS[m["pack"]]; L = [f"- kind of event: {ev['kind']}"] + [f"- {x[1]}: {money(ev[x[0]])}{' ' + x[2] if x[2] else ''}" for x in P["ev_nums"]]
    if "note" in ev: L.append(f'- note: "{ev["note"]}"')
    else: L += ["- fact list:"] + [f"  - {P['facts'][f]}: {'yes' if v else 'no'}" for f, v in ev["facts"].items()]
    return "\n".join(L)

def next_input(m, rec, ev, st):
    """st already holds this event's money in the running total."""
    P = PACKS[m["pack"]]
    return (f"{P['intro']}\n\nRULES FOR THE STATE THE FILE IS IN NOW ({st['state']}). Read from top to bottom. The first rule that applies decides. "
            f"If a rule does not apply because of its exception, go on to the next rule. A statement about what happened is true only if this event's note or fact list says so.\n"
            f"{prose(m, st['state'])}\n\nTHE FILE NOW\n- state: {st['state']}\n- marks: {', '.join(st['marks']) or 'none'}\n"
            f"- running total of all event amounts so far, this one included: {money(st['total'])} EUR\n- times moved into {m['hold']} before this event: {st['hold_count']}\n"
            f"{show_fields(m, rec)}\n\nTHE EVENT\n{show_event(m, ev)}")

def moves_q(m, s): return {f"m{i+1}": say_move(a, s) for i, a in enumerate(m["moves"][s])}

def do_next(a, m, rec, free):
    """free=True: each step starts from the state the model itself reached. free=False: from the right state."""
    st, right, out = start(m), start(m), []
    for i, ev in enumerate(rec["events"]):
        right = before(m, right, ev); st = before(m, st, ev); cur = st if free else right; s = cur["state"]
        ans, use = ask(a, next_input(m, rec, ev, cur), {"move": {"type": "choice", "instructions": "Which move do the rules require for this event?", "criteria": moves_q(m, s)}}) if len(m["moves"][s]) > 1 else ({"move": {"choice": "m1", "probabilities": {"m1": 1.0}}}, {})
        p = ans["move"]["probabilities"]; pick = max(p, key=p.get); by = "model"
        if a.unsure != "none" and p[pick] < a.cut:           # the net for unsure answers
            by = a.unsure
            if a.unsure == "words":
                e2 = {**ev, "facts": words.facts_in(ev["note"], m["pack"], m["facts"]) if "note" in ev else ev["facts"]}
                pick = f"m{m['moves'][s].index(step(m, s, ctx_of(cur, rec['fields'], e2))[1]['do']) + 1}"
            elif a.unsure == "second":
                p2 = ask(a, next_input(m, rec, ev, cur), {"move": {"type": "choice", "instructions": "Which move do the rules require for this event?", "criteria": moves_q(m, s)}}, a.second)[0]["move"]["probabilities"]; pick = max(p2, key=p2.get)
            elif a.unsure == "park":                          # safe default: stop here, a person looks in the morning
                return out + [dict(at=s, pick=None, p=p, by="park", right=None, tok=use.get("input_tokens"))], dict(state="PARKED FOR A PERSON", marks=st["marks"])
        act = m["moves"][s][int(pick[1:]) - 1]
        _, r = step(m, s, ctx_of(cur, rec["fields"], ev)); 
        out.append(dict(at=s, pick=pick, p=p, by=by, right=f"m{m['moves'][s].index(r['do'])+1}", tok=use.get("input_tokens")))
        _, rr = step(m, right["state"], ctx_of(right, rec["fields"], ev)); right = advance(m, right, rec["fields"], ev, rr["do"])
        st = advance(m, st, rec["fields"], ev, act)
    return out, dict(state=st["state"], marks=st["marks"])

def do_rules(a, m, rec):
    """The model says yes or no for every rule; code keeps the order and takes the first yes. Same text as do_next, other question."""
    st, right, out = start(m), start(m), []
    for ev in rec["events"]:
        right = before(m, right, ev); st = before(m, st, ev); s = st["state"]; R = m["rules"][s]
        q = {f"r{i+1}": {"type": "noul", "instructions": f"Looking at rule {i+1} alone, do its conditions fit this file and this event, with its exception counted?",
                         "criteria": {"true": "The rule applies.", "false": "The rule does not apply."}} for i, r in enumerate(R) if r["if"]}
        ans, use = ask(a, next_input(m, rec, ev, st), q) if q else ({}, {})
        yes = [ans[f"r{i+1}"]["noul"] if r["if"] else 1.0 for i, r in enumerate(R)]; k = next(i for i, y in enumerate(yes) if y > .5 or not R[i]["if"])
        p, left = {}, 1.0                                    # odds that each move is the first yes, if the answers were independent
        for r, y in zip(R, yes): key = f"m{m['moves'][s].index(r['do'])+1}"; p[key] = p.get(key, 0) + left * y; left *= 1 - y
        i0, r = step(m, s, ctx_of(st, rec["fields"], ev)); truth = [fires(x, ctx_of(st, rec["fields"], ev)) for x in R]
        out.append(dict(at=s, pick=f"m{m['moves'][s].index(R[k]['do'])+1}", p=p, by="model", right=f"m{m['moves'][s].index(r['do'])+1}", yes=yes, truth=truth, tok=use.get("input_tokens")))
        _, rr = step(m, right["state"], ctx_of(right, rec["fields"], ev)); right = advance(m, right, rec["fields"], ev, rr["do"])
        st = advance(m, st, rec["fields"], ev, R[k]["do"])
    return out, dict(state=st["state"], marks=st["marks"])

def do_facts(a, m, rec):
    P = PACKS[m["pack"]]; out = []
    for ev in rec["events"]:
        if "note" not in ev: out.append(None); continue
        q = {f: {"type": "noul", "instructions": f"Does the note say that this happened: {P['facts'][f]}? If the note is silent, answer no.",
                 "criteria": {"true": "The note says it happened.", "false": "The note says it did not happen, or does not say."}} for f in m["facts"]}
        ans, use = ask(a, f'Note on the file: "{ev["note"]}"', q); out.append(dict(p={f: ans[f]["noul"] for f in m["facts"]}, tok=use.get("input_tokens")))
    return out

def do_alone(a, m, rec):
    t = prose(m) + "\n\nTHE FILE\n" + show_fields(m, rec) + "\n\n" + "\n\n".join(f"EVENT {i+1}\n{show_event(m, e)}" for i, e in enumerate(rec["events"]))
    ans, use = ask(a, t, {"end": {"type": "choice", "instructions": "In which state is the file after the last event?", "criteria": {f"s{i+1}": s for i, s in enumerate(m["states"])}}})
    p = ans["end"]["probabilities"]; return dict(p={m["states"][int(k[1:]) - 1]: v for k, v in p.items()}, tok=use.get("input_tokens"))

def doubt(a):
    """Does the model know when a note can be read two ways? Every snippet not used for practice, plus the 48 unclear ones."""
    fn = f"runs/{tag(a.model)}__doubt.jsonl"
    with open(fn, "w") as f:
        for p in PACKS:
            for fact, d in json.load(open(f"snips_{p}.json")).items():
                for kind, l in d.items():
                    for t in (l if kind == "unclear" else l[4:]):
                        ans, _ = ask(a, f'Note on the file: "{t}"', {fact: {"type": "noul", "instructions": f"Does the note say that this happened: {PACKS[p]['facts'][fact]}? If the note is silent, answer no.", "criteria": {"true": "The note says it happened.", "false": "The note says it did not happen, or does not say."}}})
                        f.write(json.dumps(dict(fact=fact, kind=kind, p=ans[fact]["noul"], text=t)) + "\n")
    print("saved in", fn)

def saved(fn):
    """Ids already answered. A last line cut short by a stop is dropped, so that file is asked again."""
    if not os.path.exists(fn): return set()
    L = open(fn).read().split("\n"); ok = []
    for l in L:
        try: json.loads(l); ok.append(l)
        except ValueError: pass
    if len(ok) != len([l for l in L if l]) or (L and L[-1]): open(fn, "w").write("".join(l + "\n" for l in ok))
    return {json.loads(l)["id"] for l in ok}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--model", default="tev1:4b"); ap.add_argument("--url", default="", help="only for a local server at another address"); ap.add_argument("--nap", type=float, default=5, help=argparse.SUPPRESS)
    ap.add_argument("--arm", choices=["next", "rules", "facts", "alone", "doubt"], default="next"); ap.add_argument("--from-right", action="store_true", help="next only: start each step from the right state")
    ap.add_argument("--unsure", choices=["none", "words", "second", "park"], default="none", help="next only: who decides when the model's best odds are under --cut")
    ap.add_argument("--cut", type=float, default=0.8); ap.add_argument("--second", default="nimble"); ap.add_argument("--changed", action="store_true", help="use the changed rules (changes/) and their files")
    ap.add_argument("--cells", default="", help="comma list, for example mid,all-hard"); ap.add_argument("--sample", default="", help="small: the 120 fixed files in sample_small.json; check: 15 of them"); ap.add_argument("--only", default="", help="with --score: only models whose name starts like this"); ap.add_argument("--limit", type=int, default=0); ap.add_argument("--fake", action="store_true"); ap.add_argument("--score", action="store_true"); a = ap.parse_args()
    ids = {i for v in json.load(open(f"sample_{a.sample}.json")).values() for i in v} if a.sample else None
    if a.score: import score; return score.main(ids, tag(a.only))
    if a.fake: a.model = "fake"
    os.makedirs("runs", exist_ok=True); arm = a.arm + ("-right" if a.from_right else "") + (f"-{a.unsure}{a.cut}" if a.unsure != "none" else "") + ("-changed" if a.changed else "")
    if a.arm == "doubt": return doubt(a)
    fn = f"runs/{tag(a.model)}__{arm}.jsonl"; done = saved(fn)
    jobs = []
    for mf in sorted(glob.glob("changes/*.json" if a.changed else "machines/*.json")):
        m = json.load(open(mf))
        if a.cells and m["cell"] not in a.cells.split(","): continue
        test = json.load(open(f"data/{m['id'].split('~')[0]}.json"))["test"]
        if a.arm == "facts" and "note" not in test[0]["events"][0]: continue   # nothing to read there
        for rec in test:
            rid = rec["id"] + ("~" + m["id"].split("~")[1] if a.changed else "")
            if rid not in done and (not ids or rec["id"] in ids): jobs.append((m, rec, rid))
    if a.limit: jobs = jobs[:a.limit]
    def one(job):
        m, rec, rid = job; t = time.time()
        try:
            if a.arm == "next": steps, end = do_next(a, m, rec, not a.from_right); o = dict(id=rid, steps=steps, end=end)
            elif a.arm == "rules": steps, end = do_rules(a, m, rec); o = dict(id=rid, steps=steps, end=end)
            elif a.arm == "facts": o = dict(id=rid, facts=do_facts(a, m, rec))
            else: o = dict(id=rid, alone=do_alone(a, m, rec))
        except TooLong as e: o = dict(id=rid, too_long=str(e)[:120])
        except Refused as e: o = dict(id=rid, refused=str(e)[:200])
        return {**o, "sec": round(time.time() - t, 2)}
    n = 0; t0 = time.time(); fatal = None
    with open(fn, "a") as f, concurrent.futures.ThreadPoolExecutor(8 if a.model.startswith("subq-") else 1) as pool:   # only the hosted model gets files in parallel
        todo = [pool.submit(one, j) for j in jobs]
        try:
            for x in concurrent.futures.as_completed(todo):
                try: o = x.result()
                except (Halt, concurrent.futures.CancelledError): continue
                except SystemExit as e:                       # stop the others, keep every finished file
                    fatal = fatal or e; STOP.set(); [y.cancel() for y in todo]; continue
                f.write(json.dumps(o) + "\n"); f.flush(); n += 1
                if n % 20 == 0: print(f"  {a.model} {arm}: {n} of {len(jobs)} files, {time.time()-t0:.0f} s", flush=True)
        except BaseException: STOP.set(); [y.cancel() for y in todo]; raise
        finally: bill(a.model)
    if fatal: raise fatal
    print(f"done: {n} files in {time.time()-t0:.0f} s, saved in {fn}")

if __name__ == "__main__": main()
