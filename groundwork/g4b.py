src=open('g4.py').read().split('out={}')[0]; exec(src)
out=json.load(open('prs.json'))
for ph in ('"keyword fallback"','"regex fallback"','"heuristic fallback"','"replaces the regex"','"replace regex"','"replaces keyword"','"replaces the keyword"','"keyword matching"','"keyword rules"','"instead of regex"','"instead of keyword"','"hard-coded rules"','"rule-based fallback"','"deterministic fallback"','"falls back to keyword"','"falls back to the heuristic"'):
    for m in ('jev','"decision model"'):
        d=s('issues',f'{m} {ph} is:pr {D}')
        for i in d['items']: out[i['html_url']]=(i['repository_url'].split('repos/')[1],i['title'],(i.get('body') or '')[:4000])
        json.dump(out,open('prs.json','w')); print(m,ph,d['total_count'],len(out),flush=True)

