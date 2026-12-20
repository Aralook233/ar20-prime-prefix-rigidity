exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\candidates.py',encoding='utf-8').read().split('# actual minimal local P failures')[0])
m=7; S=S_of_m(m); n=len(S); D=S[-1]; t=t_of_m(m); rows=rows_all(S,D)
B=[k for k in range(1,D+1) if t-k not in S]; bas=rref_null([rows[k] for k in B],n); ws=norm_witnesses([rows[k] for k in B],n)
print('S',S,'D',D,'t',t,'B',B)
for v in ws:
    W=[S[i] for i in range(n) if v>>i&1]; v2=v&((1<<(n-2))-1); T=[k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1)]
    print('W',W,'v2zero',v2==0,'T',T)
print('S5',S[:n-2],'S6',S[:n-1])
