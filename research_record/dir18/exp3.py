from gf2 import S_of_m, prime_list, nullspace
from lib18 import *

pr = prime_list()

def badinfo(m, h):
    S = S_of_m(m); D = max(S); n = len(S); Ss = set(S)
    t = D + h
    pos = {q: i for i, q in enumerate(S)}
    rows = []
    for k in range(1, D + 1):
        if t - k in Ss: continue
        r = 0
        for i, p in enumerate(S):
            v = (1 if p - k in pos else 0) ^ (1 if p + k in pos else 0)
            if v: r |= 1 << i
        rows.append(r)
    ns = nullspace(rows, n)
    A = A_of_S(S); Ar = polyrev(A, D); g = polygcd(A, Ar)
    print(f"m={m} D={D} n={n} h={h} t={t} nullity={len(ns)} degg={g.bit_length()-1}")
    for v in ns:
        supp = [S[i] for i in range(n) if (v >> i) & 1]
        wt = len(supp)
        # F_w coefficients at positive k: parity of popcount(d_k mask & v)
        T = []
        for k in range(1, D + 1):
            r = 0
            for i, p in enumerate(S):
                vv = (1 if p - k in pos else 0) ^ (1 if p + k in pos else 0)
                if vv: r |= 1 << i
            if (r & v).bit_count() & 1: T.append(k)
        F = sum(1 << k for k in T)
        print("  wt", wt, "suppsample", supp[:20], "|T|", len(T), "maxT", max(T) if T else None,
              "T", T[:30], "g|F", polydivmod(F, g)[1] == 0 if g else None,
              "degF", max(T) if T else -1)

badinfo(34, 7)
for h in (1,2,3):
    badinfo(30, h)
