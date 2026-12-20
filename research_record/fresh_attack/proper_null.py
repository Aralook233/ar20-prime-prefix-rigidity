import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *

def rref_nullspace(rows, ncols):
    basis={}
    for r in rows:
        rr=r
        while rr:
            p=rr.bit_length()-1
            if p in basis: rr^=basis[p]
            else: basis[p]=rr; break
    # basis[p] has highest bit p and no bit at another pivot higher than p (already eliminated);
    # solve from low pivots upward
    pivs=sorted(basis)
    free=[j for j in range(ncols) if j not in basis]
    out=[]
    for f in free:
        v=1<<f
        for p in pivs:
            if (basis[p]&v).bit_count()&1: v|=1<<p
        assert all((r&v).bit_count()%2==0 for r in rows)
        out.append(v)
    return out

for m in range(9,31):
    S=shifted_exponents(m); n=len(S);D=max(S);t=step_point(m);rows=rows_all(S,D);K=bset(S,t)
    ns=rref_nullspace([rows[k] for k in K],n)
    print(m,len(ns),sum(v.bit_count() for v in ns))
