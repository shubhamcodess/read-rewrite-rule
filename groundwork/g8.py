"""Neutral search for swaps: a model word plus a noun for a rule. No word about replacing, spares or fallbacks."""
import json,sys; src=open('g4.py').read().split("D='created")[0]; exec(src)
D='created:>=2026-09-15'; out={}; log=[]
MOD=['jev','"decision model"','"gemini-decision"','"decisions api"','typesafe-ai']
NEUT=['"regex"','"keyword list"','"heuristic"','"hard-coded"','"scoring rules"','"if/else"','"rule engine"']
HARD=['"state machine"','"business rules"','"rules engine"','"decision table"','"eligibility"','"policy rules"','"approval rules"','"workflow engine"','"transition"','"underwriting"','"claims"','"compliance rules"']
for grp,ws in (('neutral',NEUT),('intricate',HARD)):
    for m in MOD:
        for w in ws:
            d=s('issues',f'{m} {w} is:pr {D}'); 
            for i in d['items']:
                u=i['html_url']; e=out.setdefault(u,dict(repo=i['repository_url'].split('repos/')[1],title=i['title'],body=(i.get('body') or '')[:6000],by=[]))
                e['by'].append([grp,m,w])
            log.append([grp,m,w,d['total_count']]); json.dump([out,log],open('/root/g8.json' if False else sys.argv[1],'w')); print(grp,m,w,d['total_count'],len(out),flush=True)
