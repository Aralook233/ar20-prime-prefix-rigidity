exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\candidates.py',encoding='utf-8').read().split('# actual minimal local P failures')[0])
print('m nw  #w|S_{m-2}=0  #w|S_{m-2} constant/nonzero?  min distance level with nonzero restriction')
for m in range(5,30):
    S=S_of_m(m); n=len(S); D=S[-1]; t=t_of_m(m); rows=rows_all(S,D)
    B=[k for k in range(1,D+1) if t-k not in S]; rb=rank([rows[k] for k in B]);
    if rb==n-1: print(m,'PASS'); continue
    bas=rref_null([rows[k] for k in B],n); ws=norm_witnesses([rows[k] for k in B],n)
    a2=0; ac=0
    for v in ws:
        # restriction to S_{m-2}: first n-2 elements? S_m has m-1; S_{m-2} has m-3=n-2 elements
        n2=n-2; v2=v & ((1<<n2)-1)
        if v2==0:a2+=1
        if v2==0 or v2==(1<<n2)-1: ac+=1
    print(m,len(ws),a2,ac)
