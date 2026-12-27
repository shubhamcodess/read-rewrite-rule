import subprocess,glob,re
rows=[l.rstrip('\n').split('\t') for l in open('/mnt/project-files/decision-round/apps.tsv')]
g=lambda d,*a,t=60:subprocess.run(['git','-C',d,*a],capture_output=True,text=True,errors='replace',timeout=t).stdout
K=r'regex|re\.compile|re\.search|\.test\(|\.match\(|\.includes\(|keyword|heuristic|startsWith|contains\('
for r in rows:
    d=(glob.glob('r/*__'+r[0]) or glob.glob('r/'+r[0]))
    if not d: print(r[0],'nodir'); continue
    d=d[0]; ref='FETCH_HEAD'
    if not g(d,'rev-parse','-q','--verify',ref).strip(): ref='HEAD'
    n=g(d,'rev-list','--count',ref).strip()
    try: o=g(d,'log',ref,'--reverse','--format=%h|%ad|%s','--date=short','-i','-G','typesafe|decisions\\.create|systemone|system_one|gemini-decision|jev','--','*.py','*.ts','*.tsx','*.js','*.mjs','*.kt','*.java','*.go','*.rs','*.rb','*.php','*.cs','*.swift',t=40).split('\n')
    except Exception: print(r[0],n,'timeout'); continue
    if not o or not o[0]: print(r[0],n,'none'); continue
    h=o[0].split('|')[0]; par=g(d,'rev-list','--count',h+'^').strip() or '0'
    try: p=g(d,'show',h,'-U0','--format=','--',':!*lock*',':!*.md',':!*.json',t=40)
    except Exception: p=''
    rem=[l for l in p.split('\n') if l.startswith('-') and not l.startswith('---')]; add=[l for l in p.split('\n') if l.startswith('+') and not l.startswith('+++')]
    rr=[l for l in rem if re.search(K,l,re.I)]; ar=[l for l in add if re.search('fallback|heuristic|keyword|rule',l,re.I)]
    print(f"{r[0]} | commits {n} before {par} | {o[0][:90]} | -{len(rem)} +{len(add)} | rule-ish removed {len(rr)}, fallback-ish added {len(ar)}",flush=True)
    for l in rr[:2]+ar[:2]: print('      ',l[:150].strip())
