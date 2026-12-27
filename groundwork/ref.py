def bill(c,h,v=0):
    cap=3600 if v>=2 and c['tier']=='gold' else 3000
    n=tot=late=dmg=ex=0; nl=nd=0
    for x in h:
        m=x['minutes']
        if m==0: continue
        n+=1; b={'city':150,'cargo':260,'electric':220}[x['bike']]
        if v>=3 and x['bike']=='cargo' and x['day']==3: b=200
        p=b*(-(-m//30))
        if x['day']>=6: p=p*120//100
        if c['tier']=='silver': p=p*90//100
        elif c['tier']=='gold' and x['bike']!='cargo': p=p*80//100
        if n%4==0 and x['bike']!='electric' and not(v>=1 and c['tier']=='none'): p=0
        if x['returned_damaged']: ex+=p; nd+=1; dmg+=1200 if nd==1 else 2000
        else: tot=min(cap,tot+p)
        if x['late_minutes']>0:
            nl+=1; f=min(400,50*(-(-x['late_minutes']//15)))
            if not(c['tier']=='gold' and nl==1): late+=f
    return max(0,tot+ex+late-c['opening_credit'])+dmg
