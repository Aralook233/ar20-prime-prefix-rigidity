exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\candidates.py',encoding='utf-8').read().split('# actual minimal local P failures')[0])
print('m n D t g rankB n-1 nullB nw  any_w1zero any_tight any_suppU any_tail any_both')
for m in list(range(3,30)):
    S=S_of_m(m); n=len(S); D=S[-1]; t=t_of_m(m); rows=rows_all(S,D)
    B=[k for k in range(1,D+1) if t-k not in S]; rb=rank([rows[k] for k in B]);
    if rb==n-1:
        print(m,n,D,t,t-D,'PASS'); continue
    bas=rref_null([rows[k] for k in B],n); ws=norm_witnesses([rows[k] for k in B],n)
    a1=at=au=al=ab=0
    for v in ws:
        W=set(S[i] for i in range(n) if v>>i&1); T=set(k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1)); X=set(t-p for p in W)
        w1=v & ((1<<(n-1))-1)
        if w1==0: a1+=1
        if T==X: at+=1
        su=all(1<=t-p<=D for p in W); tl=all(p>=t-D for p in W)
        if su: au+=1
        if tl: al+=1
        if su and tl: ab+=1
    print(m,n,D,t,t-D,rb,n-1,len(bas),len(ws),a1,at,au,al,ab)
