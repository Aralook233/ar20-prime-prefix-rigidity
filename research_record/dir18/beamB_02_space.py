from gf2 import S_of_m, prime_list, rank_rows, nullspace
from lib18 import *
import random, itertools

pr = prime_list()

def admiss_H_space(m, h=None):
    S = S_of_m(m); D = max(S); n = len(S)
    if h is None: h = (pr[m]-pr[m-1])//2
    t = D+h
    E = sorted(set(t-q for q in S if 1 <= t-q <= D))
    A = A_of_S(S); Ar = polyrev(A, D); g = polygcd(A, Ar); hg = g.bit_length()-1
    # remainders x^e mod g for e=0..2D
    rem = [0]*(2*D+1)
    if hg == 0:
        cols = [0 for k in E]
    else:
        xp = 1
        for e in range(2*D+1):
            rem[e] = xp
            xp = polydivmod(xp << 1, g)[1]
        cols = [rem[D-k] ^ rem[D+k] for k in E]
    ns = nullspace(cols, len(E))   # kernel of remainder map -> admissible H
    return S,D,h,E,g,hg,cols,ns

def H_from_vec(E, vec, D):
    H = 0
    for j,k in enumerate(E):
        if vec >> j & 1:
            H |= (1 << (D-k)) | (1 << (D+k))
    return H

for m in [35, 60, 100]:
    S,D,h,E,g,hg,cols,ns = admiss_H_space(m)
    print("m",m,"D",D,"h",h,"|E|",len(E),"gdeg",hg,"space dim",len(ns))
    # random combinations, track min weight
    random.seed(1)
    best = None
    for _ in range(20000):
        v = 0
        for b in ns:
            if random.getrandbits(1): v ^= b
        if v == 0: continue
        H = H_from_vec(E, v, D)
        wt = bin(H).count('1')
        if best is None or wt < best[0]:
            best = (wt, H, v)
    print("  min wt among random 20000:", best[0], "support", [i for i in range(best[1].bit_length()) if best[1]>>i&1])
