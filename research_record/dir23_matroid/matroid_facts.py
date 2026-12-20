"""dir23_matroid: explicit facts on the matroid-extension angle for P_m (read-only math check).
All ranks over F2, exact bitmask Gaussian elimination (dir15/gf2.py)."""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir15")
from gf2 import prime_list, S_of_m, rank_rows
PR = prime_list(500000)

def rows(S, cols=None, tmax=None):
    """rows d_k, k=1..tmax (default max S), restricted to columns cols (default S)."""
    D = max(S) if tmax is None else tmax
    if cols is None: cols = S
    pos = set(S); out=[]
    for k in range(1, D+1):
        r=0
        for i,p in enumerate(cols):
            if ((p-k) in pos) ^ ((p+k) in pos): r |= 1<<i
        out.append(r)
    return out

def cols_of(rowslist, ncols):
    cols=[]
    for i in range(ncols):
        c=0
        for j,r in enumerate(rowslist):
            if (r>>i)&1: c |= 1<<j
        cols.append(c)
    return cols

print("m  n  D  t   rM  rB   P?  rN  rN|S(old cols)  r([A_m|v_t])  |C|  rank(M_R*)")
for m in range(9,61):
    S = S_of_m(m); n=len(S); D=max(S); t=(PR[m]-3)//2
    Sset=set(S)
    Rm = rows(S); rM=rank_rows(Rm)
    B=[k for k in range(1,D+1) if (t-k) not in Sset]
    rB=rank_rows([Rm[k-1] for k in B])
    S2=S+[t]; Rnm1=rows(S2)                # M_{m+1}: rows 1..t, cols S+t
    rN=rank_rows(Rnm1)
    mask=(1<<n)-1
    rNold=rank_rows([r & mask for r in Rnm1])   # M_{m+1} restricted to old columns
    v=0
    for k in range(1,D+1):
        if (t-k) in Sset: v |= 1<<(k-1)
    rExt=rank_rows(cols_of(Rm,n)+[v])           # naive single-column extension
    C=[k for k in range(1,D+1) if k not in B]
    rdual = rM - rB  # = |C| iff P holds (rank(A_C)=|C|)
    print(f"{m:2d} {n:2d} {D:2d} {t:2d}  {rM:2d}  {rB:2d}  {'Y' if rB==n-1 else 'n':2s}  {rN:2d}  {rNold:2d}         {rExt:2d}         {len(C):2d}    {D-n+1:2d}")
