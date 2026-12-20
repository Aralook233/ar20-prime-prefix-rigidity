from gf2 import S_of_m, prime_list, nullspace
from lib18 import *

def F_of_w(S, D, wvec):
    """wvec list of w_p; returns H=x^D F_w as int polynomial and T positive support"""
    A = A_of_S(S); Ar = polyrev(A, D)
    V = 0
    for i, p in enumerate(S):
        if (wvec >> i) & 1: V |= 1 << p
    Vr = polyrev(V, D)
    H = polymul(A, Vr) ^ polymul(Ar, V)
    T = [k for k in range(-D, D+1) if k > 0 and (H >> (D+k)) & 1]
    return H, T

def badinfo(m, h):
    S = S_of_m(m); D = max(S); n = len(S); Ss = set(S)
    t = D + h
    pos = {q: i for i, q in enumerate(S)}
    rows = []
    dm = {}
    for k in range(1, D + 1):
        r = 0
        for i, p in enumerate(S):
            v = (1 if p - k in pos else 0) ^ (1 if p + k in pos else 0)
            if v: r |= 1 << i
        dm[k] = r
        if t - k not in Ss: rows.append(r)
    ns = nullspace(rows, n)
    A = A_of_S(S); Ar = polyrev(A, D); g = polygcd(A, Ar)
    print(f"m={m} D={D} n={n} h={h} t={t} nullity={len(ns)} degg={g.bit_length()-1} |E|={D-len(rows)}")
    for v in ns:
        supp = [S[i] for i in range(n) if (v >> i) & 1]
        T = [k for k in range(1, D+1) if (dm[k] & v).bit_count() & 1]
        H, _ = F_of_w(S, D, v)
        print("  wt", len(supp), "|T|", len(T), "T", T[:25], "degH", H.bit_length()-1,
              "g|H", polydivmod(H, g)[1] == 0, "H==0", H == 0)

badinfo(34, 7)
badinfo(30, 1)
badinfo(30, 2)
badinfo(30, 3)
