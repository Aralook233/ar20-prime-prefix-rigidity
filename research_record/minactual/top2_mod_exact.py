QS=(3,5,7,11); RQ={3:0,5:1,7:2,11:4}
def allowed(x): return all(not(RQ[q]<x and x%q==RQ[q]) for q in QS)
S30=[0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,52,53,55]; S30set=set(S30)
for a in [1,2]:
    gs=[]
    for g in range(1,20001):
        ok=True
        for q in S30:
            if q-a not in S30set and not allowed(q+g): ok=False;break
            if q+a not in S30set and not allowed(q+a+g): ok=False;break
        if ok: gs.append(g)
    print('a',a,'positive g<=20000 satisfying S30-implied actual Allowed conditions:',gs[:30],'count',len(gs))
