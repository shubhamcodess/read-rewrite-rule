"""Adds findings (rules that depend on other rules) to the kit without changing any of its files. Import this before using the kit."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import ladder, packs
for d in (1, 2): packs.CELLS[f"nested-{d}"] = dict(size="mid", checks=8, memory=1, exc=1, text="fields", depth=d)
plain_holds, plain_say, plain_start, plain_advance, plain_ctx = ladder.holds, ladder.say, ladder.start, ladder.advance, ladder.ctx_of

def value(name, ctx):
    """A finding is worked out fresh at every event. It may use lower findings, never itself or a higher one."""
    f = ctx["defs"][name]; v = [holds(a, ctx) for a in f["checks"]]
    return all(v) if f["how"] == "all" else any(v)
def holds(a, ctx): return value(a["n"], ctx) == a["on"] if a["t"] == "finding" else plain_holds(a, ctx)
def say(a, P):
    if a["t"] == "finding": return f"the file {'counts' if a['on'] else 'does not count'} as '{a['n']}'"
    return plain_say(a, P)
def start(m): return {**plain_start(m), "defs": m.get("defs", {})}
def advance(m, st, rec, ev, act): return {**plain_advance(m, st, rec, ev, act), "defs": m.get("defs", {})}
def ctx_of(st, rec, ev): return {**plain_ctx(st, rec, ev), "defs": st.get("defs", {})}
def patch(*mods):
    for x in mods:
        for k, v in dict(holds=holds, say=say, start=start, advance=advance, ctx_of=ctx_of).items():
            if hasattr(x, k): setattr(x, k, v)
patch(ladder)

def say_findings(m):
    """The list as the model sees it: mixed order, away from the rules."""
    P = packs.PACKS[m["pack"]]; out = []
    for n in m["shown"]:
        f = m["defs"][n]; word = " and " if f["how"] == "all" else " or "
        out.append(f"- '{n}': {'every one of these must be true' if f['how'] == 'all' else 'at least one of these must be true'}: " + word.join(say(a, P) for a in f["checks"]) + ".")
    return "\n".join(out)
