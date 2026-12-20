"""F2 rank of the scalarised F_{2^t}^* pair system on the FULL space F_2^N.

Shows that over F2 the t scalar equations per inverse pair only give
(N-1)/2 independent equations, i.e. the pair count is not an independent
count of F2 constraints.
"""
import sys

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *
from probe_field_pairs import GF


def full_system(t, A):
    F = GF(t)
    N = (1 << t) - 1
    ap = {}
    for a in range(1, F.q):
        arr = [1] * (pdeg(A) + 1)
        for p in range(1, pdeg(A) + 1):
            arr[p] = F.mul(arr[p - 1], a)
        ap[a] = arr
    rows = []
    for a in range(1, F.q):
        b = F.inv(a)
        if a >= b:
            continue
        Aa = 0
        Ab = 0
        for p in range(pdeg(A) + 1):
            if (A >> p) & 1:
                Aa ^= ap[a][p]
                Ab ^= ap[b][p]
        cs = []
        for p in range(N):
            c = 0
            if p <= pdeg(A):
                c = F.mul(Aa, ap[b][p]) ^ F.mul(Ab, ap[a][p])
            else:
                c = F.mul(Aa, F.pw(b, p)) ^ F.mul(Ab, F.pw(a, p))
            cs.append(c)
        for bit in range(t):
            r = 0
            for i, c in enumerate(cs):
                if (c >> bit) & 1:
                    r |= 1 << i
            rows.append(r)
    return N, rows


print('m  t  N  scalar-rows  F2 rank full  nullity full  (N-1)/2  (N+1)/2')
for m in [8, 9, 10]:
    A = poly_from_set(S_of_m(m))
    t = 5
    N, rows = full_system(t, A)
    r = rank(rows)
    print('%2d %2d %3d %12d %13d %13d %8d %9d' % (
        m, t, N, len(rows), r, N - r, (N - 1) // 2, (N + 1) // 2))
