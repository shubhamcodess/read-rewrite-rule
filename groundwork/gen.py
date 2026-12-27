import random
def cust(r):
    return ({'tier':r.choice(['none','silver','gold']),'opening_credit':r.choice([0,0,300,900,2500])},
     [{'day':d,'minutes':r.choice([0,15,30,31,60,75,95,120,200]),'bike':r.choice(['city','cargo','electric']),'returned_damaged':r.random()<.12,'late_minutes':r.choice([0,0,0,10,15,16,50,130])} for d in sorted(r.randint(1,7) for _ in range(r.randint(3,9)))])
