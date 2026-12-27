#!/usr/bin/env python3
"""Independent check of the stored references, written from FORMAT.md alone.

Runs every machine on every record (test and practice) and compares state,
rule index and move at every event, plus end state and marks.
"""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check_true(c, rec, ev, marks, total, holds):
    t = c["t"]
    if t == "num":
        x = (rec["fields"] if c["src"] == "rec" else ev)[c["f"]]
        if c["op"] == ">":
            return x > c["v"]
        if c["op"] == "<=":
            return x <= c["v"]
        raise ValueError(f"unknown op {c['op']!r}")
    if t == "enum":
        return rec["fields"][c["f"]] == c["v"]
    if t == "kind":
        return ev["kind"] == c["v"]
    if t == "mark":
        return (c["m"] in marks) == c["on"]
    if t == "fact":
        return ev["facts"][c["f"]] is True
    if t == "nofact":  # added after the blind run, for the hand-written machine
        return ev["facts"][c["f"]] is not True
    if t == "total":
        return total > c["v"]
    if t == "holds":
        return holds >= c["v"]
    raise ValueError(f"unknown check {t!r}")


def counts(chain, true):
    """Does the first exception of the chain count? Only if it is true and
    the exception to it does not count."""
    if not chain:
        return False
    return true(chain[0]) and not counts(chain[1:], true)


def run(machine, rec):
    state, marks, total, holds, path = machine["states"][0], set(), 0, 0, []
    for ev in rec["events"]:
        total += ev[machine["money"]]

        def true(c):
            return check_true(c, rec, ev, marks, total, holds)

        for i, rule in enumerate(machine["rules"][state]):
            if all(true(c) for c in rule["if"]) and not counts(rule["unless"], true):
                break
        else:
            raise LookupError(f"no rule applies in {state}")
        do = rule["do"]
        path.append((state, i, do))
        marks = (marks - set(do["clear"])) | set(do["set"])
        state = do["to"]
        holds += state == machine["hold"]
    return path, {"state": state, "marks": sorted(marks)}


def norm(move, options):
    """A move as comparable text; a number is a place in the state's moves."""
    if isinstance(move, int):
        move = options[move]
    return (move["to"], tuple(sorted(move["set"])), tuple(sorted(move["clear"])))


def main():
    n, bad = Counter(), []
    names = sorted(p.name for p in (HERE / "machines").glob("*.json"))
    data_names = sorted(p.name for p in (HERE / "data").glob("*.json"))
    if names != data_names:
        print("files without a partner:", sorted(set(names) ^ set(data_names)))
    for name in sorted(set(names) & set(data_names)):
        machine = json.loads((HERE / "machines" / name).read_text())
        data = json.loads((HERE / "data" / name).read_text())
        n["machines"] += 1
        for part in ("test", "practice"):
            for k, rec in enumerate(data[part]):
                n[part] += 1
                where = f"{name} {part}[{k}] {rec.get('id')}"
                try:
                    path, end = run(machine, rec)
                except (LookupError, ValueError, TypeError) as e:
                    bad.append(f"{where}: could not run: {e!r}")
                    continue
                ref = rec["path"]
                if not len(path) == len(ref) == len(rec["events"]):
                    bad.append(f"{where}: path length {len(path)} vs stored {len(ref)}")
                for j, ((at, i, do), r) in enumerate(zip(path, ref)):
                    n["events"] += 1
                    opts = machine["moves"][at]
                    mine = (at, i, norm(do, opts))
                    theirs = (r["at"], r["rule"], norm(r["move"], machine["moves"][r["at"]]))
                    if mine != theirs:
                        bad.append(f"{where} event {j}: mine {mine} stored {theirs}")
                if end != {"state": rec["end"]["state"], "marks": rec["end"]["marks"]}:
                    bad.append(f"{where} end: mine {end} stored {rec['end']}")
    print(f"machines {n['machines']}, records {n['test'] + n['practice']} "
          f"(test {n['test']}, practice {n['practice']}), events {n['events']}, "
          f"mismatches {len(bad)}")
    for b in bad[:20]:
        print(" ", b)


if __name__ == "__main__":
    main()
