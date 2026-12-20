exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\candidates.py',encoding='utf-8').read().split('# actual minimal local P failures')[0])
print('m PprevTrue nw emptyK count nonemptyK inclusionOK')
for m in list(range(5,30)):
    S=S_of_m(m); n=len(S); D=S[-1]; t=t_of_m(m); rows=rows_all(S,D)
    B=[k for k in range(1,D+1) if t-k not in S]; rb=rank([rows[k] for k in B]);
    if rb==n-1: 
        print(m,'PASS'); continue
    bas=rref_null([rows[k] for k in B],n); ws=norm_witnesses([rows[k] for k in B],n)
    S1=S[:-1]; D1=S1[-1]; n1=len(S1); rows1=rows_all(S1,D1); u=D
    B1=[k for k in range(1,D1+1) if u-k not in S1]; E=set(k for k in range(1,D+1) if t-k in S)
    empty=0; non=0; ok=True
    for v in ws:
        v1=v & ((1<<n1)-1)
        T1=set(k for k in range(1,D1+1) if ((rows1[k]&v1).bit_count()&1))
        K=T1 & set(B1)
        if not K: empty+=1
        else: non+=1
        if not K<=E: ok=False
    Pprev = (m-1==25 or m-1>=30) # known actual truth
    print(m,Pprev,len(ws),empty,non,ok)
