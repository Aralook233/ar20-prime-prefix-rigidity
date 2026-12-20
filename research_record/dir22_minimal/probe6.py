exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
S=S_of_m(30); n=len(S); allmask=(1<<n)-1
def T_of(S,w,D=None):
    D=max(S) if D is None else D; Ds=set(S)
    return [k for k in range(1,D+1) if sum((w>>i)&1 for i,p in enumerate(S) if ((p-k in Ds)^(p+k in Ds)))%2]
rows_out=[]
for a in range(1155):
    if any(a%q==RQ[q] for q in QS): continue
    rows=rows_res(S,a); bas=nullspace(rows,n); d=len(bas)
    if d<=1: continue
    minw=None; arg=None; allw=[]
    for mask in range(1,1<<d):
        v=0
        for j in range(d):
            if mask>>j&1: v^=bas[j]
        if v in (0,allmask): continue
        wt=min(v.bit_count(), n-v.bit_count())
        allw.append(wt)
        if minw is None or wt<minw: minw=wt; arg=v
    wout=arg if arg.bit_count()<=n-arg.bit_count() else arg^allmask
    T=T_of(S,wout)
    miss=tuple(sorted(set(range(1,q))-set(k%q for k in T)) for q in QS)
    rows_out.append((a,d-1,minw,max(allw),miss))
print('num failing classes',len(rows_out))
from collections import Counter
print('minweight distribution',Counter(r[2] for r in rows_out))
for r in rows_out[:60]: print(r)
# restricted classes
print('in interval 56..110:',[r for r in rows_out if 56<=r[0]<=110])

