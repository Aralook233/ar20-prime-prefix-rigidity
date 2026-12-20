import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *

def nullspace_basis(rows,ncols):
    basis={}
    for r in rows:
        rr=r
        while rr:
            p=rr.bit_length()-1
            if p in basis: rr^=basis[p]
            else: basis[p]=rr; break
    piv=sorted(basis,reverse=True)
    # rref upward for pivot cols
    for i,p in enumerate(piv):
        for q in piv[i+1:]:
            if (basis[q]>>p)&1: basis[q]^=basis[p]
    free=[j for j in range(ncols) if j not in basis]
    out=[]
    for f in free:
        v=1<<f
        for p in piv:
            if (basis[p]>>f)&1: v|=1<<p
        out.append(v)
    return out

for m in list(range(9,31))+[31,32,33,40,50,100,300,500,1000]:
    S=shifted_exponents(m); n=len(S); D=max(S); t=step_point(m)
    rows=rows_all(S,D); K=bset(S,t)
    ns=nullspace_basis([rows[k] for k in K],n)
    # find nonconstant vectors among basis
    non=[v for v in ns if v!=(1<<n)-1]
    weights=[v.bit_count() for v in non]
    # reflection overlap max
    Sset=set(S)
    centers={}
    for c in range(0,2*D+1):
        ov=sum(1 for p in S if c-p in Sset)
        centers[c]=ov
    mx=max(centers.values()); cs=[c for c,v in centers.items() if v==mx]
    print('m',m,'n',n,'D',D,'t',t,'g',t-D,'dom',len(ns),'nonweights',weights[:10],'maxrefl',mx,'center',cs[:5])
