"""Actual core prefixes: weight-2 admissible H that are in im(L), preimage outside S."""
from gf2 import S_of_m, prime_list
from lib18 import *
from beamB_05_m32 import solve_images

pr = prime_list()
for m in [30, 32, 34, 35, 50, 60]:
    S = S_of_m(m); D = max(S); n = len(S)
    h = (pr[m]-pr[m-1])//2; t = D+h
    E = sorted(set(t-q for q in S if 1 <= t-q <= D))
    A = A_of_S(S); Ar = polyrev(A, D); g = polygcd(A, Ar)
    Ss = set(S)
    div = [k for k in E if polydivmod((1 << (D-k)) | (1 << (D+k)), g)[1] == 0]
    inimg = []; outs = []
    for k in div:
        H = (1 << (D-k)) | (1 << (D+k))
        sol = solve_images(S, D, H)
        if sol is not None:
            inimg.append(k)
            outs.append(sum(1 for p in range(D+1) if (sol>>p)&1 and p not in Ss))
    print(f"m={m} D={D} gdeg={g.bit_length()-1} |E|={len(E)} wt2_gdiv={len(div)} "
          f"in_image={len(inimg)} firstk={inimg[:8]} outside_counts={outs[:8]}")
