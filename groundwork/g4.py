import subprocess,json,time
def s(kind,q,p=1):
    for _ in range(3):
        r=subprocess.run(['gh','api','-X','GET','search/'+kind,'-f','q='+q,'-f','per_page=100','-f',f'page={p}'],capture_output=True,text=True); time.sleep(2.2)
        try:
            d=json.loads(r.stdout)
            if 'items' in d: return d
        except Exception: pass
        time.sleep(12)
    return {'total_count':-1,'items':[]}
D='created:>=2026-09-15'
out={}
for m in ('jev','"decision model"','"gemini-decision"','"decisions api"'):
    for w in ('replace regex','replace keyword','replace heuristic','"instead of" regex','"instead of" keyword','hard-coded rules'):
        d=s('issues',f'{m} {w} is:pr {D}'); 
        for i in d['items']: out[i['html_url']]=(i['repository_url'].split('repos/')[1],i['title'],(i.get('body') or '')[:1500])
        print('PR',m,w,d['total_count'],len(out),flush=True)
json.dump(out,open('prs.json','w')); print(len({v[0] for v in out.values()}),'repos')
