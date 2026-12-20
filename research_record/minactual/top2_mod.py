QS=(3,5,7,11); RQ={3:0,5:1,7:2,11:4}
def forb(r): return any(r%q==RQ[q] for q in QS)
S30=[0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,52,53,55]
S30set=set(S30)
for a in [1,2]:
    # all q in S30, conditions depending on q-a or q+a in S0 (for m>=32 use S30 as lower part)
    # But S_{m-2} contains elements >55 for m-2>30; q here only <=55 fixed membership of q-a, q+a if within S30.
    gs=[]
    for g in range(1155):
        ok=True
        for q in S30:
            # C2
            if q-a not in S30set and forb(q+g): ok=False;break
            # C1
            if q+a not in S30set and forb(q+a+g): ok=False;break
        if ok: gs.append(g)
    print('a',a,'g residues satisfying S30-implied allowed translates:',gs[:20],'count',len(gs))
