from gf2 import S_of_m, prime_list, rank_rows, nullspace
from lib18 import *

pr = prime_list()
def Sexp(n):  # first n odd-prime exponents: 0,1,2,4,...
    return [(pr[i]-3)//2 for i in range(1, n+1)]

S12 = Sexp(11)
print("S12", S12)
S = S12 + [20,25]
print("S", sorted(S), 'D', max(S), 'n', len(S))
# check V(S) all t
D = max(S)
bad = [t for t in range(D+1, 2*D+2) if not P_holds(sorted(S), t, D)[0]]
print("V(S) bad t (D..2D):", bad)
# extend
t0 = 28
S2 = sorted(S + [t0]); D2 = max(S2)
bad2 = [t for t in range(D2+1, 2*D2+2) if not P_holds(S2, t, D2)[0]]
print("S2", S2, "D2", D2, "bad t:", bad2, "hs", [t-D2 for t in bad2])
# witness at first bad
for t in bad2:
    pos = {q:i for i,q in enumerate(S2)}; n=len(S2); Ss=set(S2)
    dm={}
    for k in range(1,D2+1):
        r=0
        for i,p in enumerate(S2):
            if (p-k in pos)^(p+k in pos): r|=1<<i
        dm[k]=r
    rows=[dm[k] for k in range(1,D2+1) if t-k not in Ss]
    ns=nullspace(rows,n)
    print(" t",t,"nullity",len(ns),"E",[t-q for q in S2 if 1<=t-q<=D2])
    for v in ns:
        T=[k for k in range(1,D2+1) if (dm[k]&v).bit_count()&1]
        print("   wt",v.bit_count(),"T",T,"supp",[S2[i] for i in range(n) if v>>i&1])
