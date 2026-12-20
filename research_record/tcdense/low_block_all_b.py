"""For every admissible b in R, compute rank of the low-row block on the new
period H:  rows v in [1,M) with b+v in F, columns u in U_b, entry
 [b+u+v in R] + [u<v and b+u-v in R].
Also check the predicted right-kernel vector e_0 + e_{u*},
u* = (1152 - 2b) mod M (i.e. b+u* = rho(b), rho(x)=1152-x).
"""
from collections import Counter

M = 3*5*7*11
Q = (3,5,7,11)
RQ = {q: (q-3)//2 for q in Q}
OK = bytearray(M)
for x in range(M):
    OK[x] = all(x % q != RQ[q] for q in Q)
R = [x for x in range(M) if OK[x]]

def rank(rows):
    piv = {}
    for r in rows:
        while r:
            p = r.bit_length()-1
            if p in piv: r ^= piv[p]
            else: piv[p] = r; break
    return len(piv)

cnt = Counter()
bad = []
for b in R:
    U = [u for u in range(M) if OK[(b+u) % M]]
    ui = {u:i for i,u in enumerate(U)}
    Fv = [v for v in range(1,M) if not OK[(b+v) % M]]
    rows = []
    for v in Fv:
        r = 0
        for u in U:
            e = 1 if OK[(b+u+v) % M] else 0
            if u < v and OK[(b+u-v) % M]: e ^= 1
            if e: r ^= 1 << ui[u]
        rows.append(r)
    rk = rank(rows)
    cnt[rk] += 1
    us = (1152 - 2*b) % M
    z = (1 << ui[0]) ^ (1 << ui[us])
    orth = all((r & z).bit_count() % 2 == 0 for r in rows)
    if rk != 479 or not orth or us == 0:
        bad.append((b, rk, us, orth))
    if b % 50 == 0: print('b', b, 'rank', rk, flush=True)
print('rank distribution', cnt)
print('bad', len(bad), bad[:20])
