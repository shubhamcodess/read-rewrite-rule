import json,sys
D=sys.argv[1]; L=lambda m:{r['item_id']:r for r in map(json.loads,open(f'{D}/results/raw/support_classification__{m}.jsonl'))}
gold={r['id']:r['label'] for r in map(json.loads,open(f'{D}/data/test/support_classification.jsonl'))}
R={m:L(m) for m in ['jev','pplx_decider','mercury','rule','embedding_lr','llm_prompt']}
for base in ['jev','pplx_decider','mercury']:
    other='pplx_decider' if base!='pplx_decider' else 'jev'
    for c in (.6,.8,.9):
        U=[i for i in gold if R[base].get(i) and R[base][i]['probabilities'] and max(R[base][i]['probabilities'].values())<c]
        S=[i for i in gold if i not in set(U)]
        ok=lambda m,s:sum(R[m].get(i,{}).get('label')==gold[i] for i in s)
        n=len(U)
        print(base,c,'unsure',n,'| right there: model',ok(base,U),'old rule',ok('rule',U),'small trained',ok('embedding_lr',U),'other model',ok(other,U),'LLM',ok('llm_prompt',U),'| sure rows right',ok(base,S),'/',len(S), '| rule fires (not default)',sum(R['rule'][i]['raw_response'].get('matched_label') is not None for i in U), 'right when fires',sum(R['rule'][i]['raw_response'].get('matched_label')==gold[i] for i in U), '| rule agrees w/ model',sum(R['rule'][i]['label']==R[base][i]['label'] for i in U))
