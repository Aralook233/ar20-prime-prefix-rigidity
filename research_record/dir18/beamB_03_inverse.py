from gf2 import S_of_m, prime_list, rank_rows, nullspace
from lib18 import *
import random

pr = prime_list()

def solve_images(S, D, target):
    """Solve sum_p v_p (A*x^{D-p} + rev(A)*x^p) = target over F2.
    Unknowns p=0..D.  Return one solution vector as int (bit p = v_p), or None."""
    A = A_of_S(S); Ar = polyrev(A, D)
    cols = []
    for p in range(D+1):
        cols.append(polymul(A, 1 << (D-p)) ^ polymul(Ar, 1 << p))
    # equation rows: for each bit j, coefficient of unknown p is bit j of cols[p]
    rows = []
    for j in range(2*D+1):
        r = 0
        for p in range(D+1):
            if (cols[p] >> j) & 1: r |= 1 << p
        if (target >> j) & 1: r |= 1 << (D+1)
        rows.append(r)
    # gaussian on rows with RHS in bit D+1
    basis = {}
    for r in rows:
        while r & ((1 << (D+1)) - 1):
            low = (r & ((1<<(D+1))-1)).bit_length()-1
            if low in basis: r ^= basis[low]
            else:
                basis[low] = r; break
        else:
            if (r >> (D+1)) & 1: return None
    # RREF: eliminate each lower pivot from all higher-pivot rows
    for low in sorted(basis):
        for hi in basis:
            if hi > low and ((basis[hi] >> low) & 1):
                basis[hi] ^= basis[low]
    # now every pivot row has only its pivot and free (non-pivot) bits; set free=0
    sol = 0
    for low in basis:
        if (basis[low] >> (D+1)) & 1:
            sol |= 1 << low
    # verify
    out = 0
    for p in range(D+1):
        if sol >> p & 1: out ^= cols[p]
    assert out == target
    return sol

def admiss_space(m):
    S = S_of_m(m); D = max(S); n=len(S); h=(pr[m]-pr[m-1])//2; t=D+h
    E = sorted(set(t-q for q in S if 1<=t-q<=D))
    A=A_of_S(S); Ar=polyrev(A,D); g=polygcd(A,Ar); hg=g.bit_length()-1
    rem=[0]*(2*D+1)
    if hg==0: cols=[0 for k in E]
    else:
        xp=1
        for e in range(2*D+1):
            rem[e]=xp; xp=polydivmod(xp<<1,g)[1]
        cols=[rem[D-k]^rem[D+k] for k in E]
    ns=nullspace(cols,len(E))
    return S,D,h,E,g,hg,ns

for m in [35,60]:
    S,D,h,E,g,hg,ns=admiss_space(m)
    random.seed(1); best=None
    for _ in range(20000):
        v=0
        for b in ns:
            if random.getrandbits(1): v ^= b
        if v==0: continue
        H=0
        for j,k in enumerate(E):
            if v>>j&1: H |= (1<<(D-k))|(1<<(D+k))
        wt=H.bit_count()
        if best is None or wt<best[0]: best=(wt,H,v)
    wt,H,v=best
    print("m",m,"H wt",wt,"support",[i for i in range(H.bit_length()) if H>>i&1])
    sol=solve_images(S,D,H)
    print("  solved V?",sol is not None)
    # sample admissible H in the actual image of L until solved
    tried=0; found=None
    random.seed(3)
    while tried<200:
        tried+=1
        v=0
        for b in ns:
            if random.getrandbits(1): v ^= b
        if v==0: continue
        H=0
        for j,k in enumerate(E):
            if v>>j&1: H |= (1<<(D-k))|(1<<(D+k))
        sol=solve_images(S,D,H)
        if sol is not None:
            found=(H,sol); break
    if found is not None:
        H,sol=found
        outp=[p for p in range(D+1) if (sol>>p&1) and p not in set(S)]
        inp=[p for p in S if (sol>>p&1)]
        print("  found in-image H after",tried,"tries, wt",H.bit_count(),
              "V weight",sol.bit_count(),"inside S",len(inp),"outside",len(outp),
              "outside first",outp[:20])
    else:
        print("  no in-image H found")
    # also try zero? nothing
