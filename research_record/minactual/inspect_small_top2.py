exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\candidates.py',encoding='utf-8').read().split('# actual minimal local P failures')[0])
for m in [5,6,7]:
    S=S_of_m(m); n=len(S); D=S[-1]; t=t_of_m(m); rows=rows_all(S,D)
    B=[k for k in range(1,D+1) if t-k not in S]; bas=rref_null([rows[k] for k in B],n); ws=norm_witnesses([rows[k] for k in B],n)
    print('m',m,'S',S,'D',D,'t',t)
    for v in ws:
        W=[S[i] for i in range(n) if v>>i&1]
        if all(p in S[-2:] for p in W):
            T=[k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1)]
            print('   top-two-supported witness W',W,'T',T,'tight?',set(T)==set(t-p for p in W))
