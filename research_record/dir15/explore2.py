import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

def W_dim(S, D, t, rows=None, pos=None):
    """dim of {w in F2^S : (w,0) in kernel of M_{S∪{t}}} (t>D)."""
    n = len(S)
    if rows is None:
        rows = rows_of_S(S, D); pos = {q:i for i,q in enumerate(S)}
    Sset = set(S)
    T = [q for q in S if q < t - D]
    U = [q for q in S if t - D <= q <= D-1]
    Wrows = []
    if t - D <= D:  # U may be nonempty
        for k in range(1, D+1):
            if (t - k) not in Sset or t - k > D:  # k in B: t-k not in S (including <=0? t-k>=t-D>=1)
                Wrows.append(rows[k-1])
        for q in T: Wrows.append(1 << pos[q])
        for q in U: Wrows.append(rows[t-q-1] ^ (1 << pos[q]))
    else:
        for q in S: Wrows.append(1 << pos[q])
    return n - rank_rows(Wrows)

for m in range(9, 121):
    S = S_of_m(m); n = len(S); D = S[-1]
    rows = rows_of_S(S, D); pos = {q:i for i,q in enumerate(S)}
    bad = []
    # test all t from D+1 to min(2D, D+200)
    tmax = min(2*D, D + 80)
    for t in range(D+1, tmax+1):
        d = W_dim(S, D, t, rows, pos)
        if d: bad.append((t, d))
    # actual next
    Dn = S_of_m(m+1)[-1]
    print(m, n, D, 'next', Dn, 'nextWdim', W_dim(S,D,Dn,rows,pos), 'bad_t(<=D+80):', bad[:20], 'count', len(bad))
