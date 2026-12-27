"""Makes the plain-fact twins of the hardest files: same machines, same files, same ids, same right answers. Only the notes are taken out,
so the kit shows the event's facts as a yes/no list instead. Run from inside twin/."""
import json, glob, os
n = 0
for f in sorted(glob.glob("../machines/*-all-hard-*.json")):
    m = json.load(open(f)); b = os.path.basename(f); d = json.load(open("../data/" + b))
    for part in d.values():
        for r in part:
            for e in r["events"]: e.pop("note"); e.pop("src", None); n += 1
    json.dump(m, open("machines/" + b, "w"), indent=1); json.dump(d, open("data/" + b, "w"), indent=0)
print("events with the note taken out:", n)
