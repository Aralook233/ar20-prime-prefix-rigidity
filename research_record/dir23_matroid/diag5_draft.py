import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir15")
from gf2 import S_of_m, rank_rows
def rows(S):
    D=max(S); pos=set(S); out=[]
    for k in range(1,D+1):
        r=0
        for i,p in enumerate(S):
            if ((p-k) in pos)^((p+k) in pos): r|=1<<i
        out.append(r)
    return out

def rref_basis(rowslist):
    # return dict pivot->row, reduced
    basis={}
    for r in rowslist:
        while r:
            p=r.bit_length()-1
            if p in basis: r^=basis[p]
            else: basis[p]=r; break
    piv=sorted(basis,reverse=True)
    for i,p in enumerate(piv):
        for q in piv[i+1:]:
            if (basis[q]>>p)&1: basis[q]^=basis[p]
    return basis

for m in [30,31,40]:
    S=S_of_m(m); D=max(S); R=rows(S); n=len(S)
    # greedy basis positions in natural order
    basis={}; B0=[]
    for idx,r in enumerate(R):
        x=r
        while x:
            p=x.bit_length()-1
            if p in basis: x^=basis[p]
            else: basis[p]=x; B0.append(idx+1); break
    # reduce to get coordinates: represent each R[idx] in B0 coordinate system by RREF with pivot rows
    # do elimination tracking only basis combos. Simpler: for each nonbasis idx, solve using basis dict (upper triangular) then backsub
    piv=sorted(basis, reverse=True)
    # make fully reduced basis rows wrt pivots
    b=dict(basis)
    for i,p in enumerate(piv):
        for q in piv[i+1:]:
            if (b[q]>>p)&1: b[q]^=b[p]
    coords={}
    for idx,r in enumerate(R):
        x=r; c=0
        # piv order: use b[q] whose pivot q only there (reduced)
        for q in piv:
            if (x>>q)&1: x^=b[q]; c ^= (1<<B0.index(idx+1)) if (idx+1) in B0 and q==piv... 
    break
