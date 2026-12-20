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

for m in [30,31,40]:
    S=S_of_m(m); D=max(S); R=rows(S); n=len(S)
    # greedy basis in natural order
    basis={}; B0=[]
    for idx,r in enumerate(R):
        x=r
        while x:
            p=x.bit_length()-1
            if p in basis: x^=basis[p]
            else: basis[p]=x; B0.append(idx+1); break
    r=len(B0)
    # Gauss-Jordan with coefficient masks over basis positions
    rows_g=[(R[k-1], 1<<i) for i,k in enumerate(B0)]   # (vector, coeff mask)
    piv={}
    for v,c in rows_g:
        while v:
            p=v.bit_length()-1
            if p in piv:
                pv,pc=piv[p]; v^=pv; c^=pc
            else:
                piv[p]=(v,c); break
    # back reduce pivot rows
    P=sorted(piv, reverse=True)
    for i,p in enumerate(P):
        for q in P[i+1:]:
            v,c=piv[q]
            if (v>>p)&1: piv[q]=(v^piv[p][0], c^piv[p][1])
    # express every row
    fc={}
    for idx,rv in enumerate(R):
        v=rv; c=0
        for p in P:
            if (v>>p)&1:
                pv,pc=piv[p]; v^=pv; c^=pc
        assert v==0
        fc[idx+1]=c
    nonb=[k for k in range(1,D+1) if k not in set(B0)]
    degs=[bin(fc[k]).count('1') for k in nonb]
    print("m",m,"D",D,"r",r,"|B0|",r,"B0",B0)
    print("  #nonbasis",len(nonb)," fundamental-circuit sizes histogram:", {d:degs.count(d) for d in sorted(set(degs))})
    print("  max fundamental circuit size",max(degs)," sum deg",sum(degs))
    big=[(k,bin(fc[k]).count('1')) for k in nonb if bin(fc[k]).count('1')>=5]
    print("  nonbasis with deg>=5:",big[:20])
