import json,numpy as np,collections
R='../opendecider/benchmarks/results/typed/'
def L(m):
    d={}
    for l in open(R+m+'.jsonl'):
        r=json.loads(l); d[(r['case'],r['q'])]=(str(r['pred']).lower(),max(v or 0 for v in r['probs'].values()),str(r['gold']).lower(),r['workflow'])
    return d
A,B=L('jev'),L('microsoft-decision-1'); C=collections.defaultdict(list)
for k in A: C[k[0]].append(k)
cs=sorted(C); print(len(cs),collections.Counter(len(v) for v in C.values()))
ac=np.array([[A[k][0]==A[k][2] for k in C[c]] for c in cs]); print('Jev answer right',ac.mean(),'record fully right',ac.all(1).mean(),'if independent',np.mean(np.prod([[np.mean([A[k][0]==A[k][2] for k in A if k[1]==q and A[k][3]==A[C[c][0]][3]]) for q in [z[1] for z in C[c]]] for c in cs[::40]],1)))
rng=np.random.default_rng(3); T=.8; O=collections.defaultdict(list)
for s in range(200):
    p=rng.permutation(len(cs)); tr=[cs[i] for i in p[:200]]; te=[cs[i] for i in p[200:]]
    cnt=collections.defaultdict(collections.Counter)
    for c in tr:
        for k in C[c]: cnt[(A[k][3],k[1])][A[k][2]]+=1
    res=collections.defaultdict(lambda:[0,0,0])
    for c in te:
        W={w:[] for w in('accept','default','second','hold','agree','second+hold')}; H=collections.defaultdict(bool)
        for k in C[c]:
            a,pa,g,w=A[k]; b,pb=B[k][:2]; u=pa<T
            W['accept'].append(a==g); W['default'].append((cnt[(w,k[1])].most_common(1)[0][0] if u else a)==g); W['second'].append((b if u else a)==g)
            W['hold'].append(a==g); H['hold']|=u; W['agree'].append(a==g); H['agree']|=a!=b
            W['second+hold'].append((b if u else a)==g); H['second+hold']|=u and pb<T
        for w,v in W.items(): res[w][2 if H[w] else (0 if all(v) else 1)]+=1
    for w,v in res.items(): O[w].append(np.array(v)/2)
for w,v in O.items():
    m=np.mean(v,0); print(f'{w:12} fully right {m[0]:.0f}  with an error {m[1]:.0f}  not delivered {m[2]:.0f}  | error share of delivered {100*m[1]/max(m[0]+m[1],1e-9):.0f}%')
