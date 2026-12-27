import json,random,re
o=json.load(open('prs.json')); R={}
M=re.compile(r'\bjev\b|decision[- ]model|gemini-decision|decisions api|typesafe|system one',re.I); W=re.compile(r'regex|keyword|heuristic|hard-?coded|if/else|if-else|string match|substring|rule-based|word list|pattern match',re.I); V=re.compile(r'replac|instead of|rather than|retire|remov|drop|swap|fall ?back|before|gate',re.I)
for u,v in o.items():
    if re.search(r'bump|dependabot|renovate|awesome|update dependency',v[1],re.I): continue
    t=re.sub(r'\s+',' ',v[1]+'. '+v[2]); S=re.split(r'(?<=[.!?|])\s| - |\* ',t)
    hit=[s for i,s in enumerate(S) if W.search(s) and V.search(s) and M.search(' '.join(S[max(0,i-2):i+3]))]
    if hit: R.setdefault(v[0],[]).append((u,v[1],hit))
k=sorted(R); print(len(k),'repos'); random.Random(17).shuffle(k)
json.dump({x:R[x] for x in k},open('swaps.json','w'))
for n,x in enumerate(k[:60]):
    u,t,h=R[x][0]; print(f'--{n} {u.split("github.com/")[1]} | {t[:120]}\n   '+' ¦ '.join(s[:230] for s in h[:2]))
