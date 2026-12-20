exec(open(r'F:\GoldBach\markel-lean\ar20_work\minactual\candidates.py',encoding='utf-8').read().split('# actual minimal local P failures')[0])
print('m nw : for each witness lowest S-index with w=1 (0-based), top; counts of w vanishing on first n-j elements')
for m in range(8,30):
    S=S_of_m(m); n=len(S); D=S[-1]; t=t_of_m(m); rows=rows_all(S,D)
    B=[k for k in range(1,D+1) if t-k not in S]; rb=rank([rows[k] for k in B])
    if rb==n-1: print(m,'PASS');continue
    bas=rref_null([rows[k] for k in B],n); ws=norm_witnesses([rows[k] for k in B],n)
    lowest=[]
    for v in ws:
        idx=[i for i in range(n) if v>>i&1]; lowest.append(min(idx))
    cnts={}
    for k in range(1,6):
        cnts[k]=sum(1 for v in ws if (v & ((1<<(n-k))-1))==0)
    print(m,len(ws),'lowest indices',lowest,'vanish on first n-k:',cnts)
