from gf2 import S_of_m, prime_list
from lib18 import *

for m in range(9, 66):
    S = S_of_m(m); D = max(S); n = len(S); Ss = set(S)
    # precompute d_k masks indexed by k
    pos = {q: i for i, q in enumerate(S)}
    dm = [0]*(D+1)
    for k in range(1, D+1):
        r = 0
        for i, p in enumerate(S):
            v = (1 if p-k in pos else 0) ^ (1 if p+k in pos else 0)
            if v: r |= 1 << i
        dm[k] = r
    bad = []
    for t in range(D+1, 2*D+2):
        rows = [dm[k] for k in range(1, D+1) if t-k not in Ss]
        if rank_rows(rows) != n-1:
            bad.append(t-D)
    # only summarize
    hs = sorted(set(bad))
    print(f"m={m} D={D} n={n} nbad={len(bad)} hbad={hs[:80]}")
