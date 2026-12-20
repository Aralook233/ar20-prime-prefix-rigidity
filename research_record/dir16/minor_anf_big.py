"""Top greedy bases for h=16,18,20: ANF degree and affine-factor test."""
import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *
from minor_anf import tt_for_basis, anf_degree, factor_linear

for h in [16, 18, 20]:
    N = 56
    m = h // 2
    a = a_seq(N + 1)
    Z = [n for n in range(N + 1) if a[n] == 0]
    allH = list(all_H(h))
    perH = [rows_for(h, H, N, a) for H in allH]
    nH = len(allH); full = (1 << nH) - 1
    freq = {}
    for rows in perH:
        basis = {}; R = []
        for n in Z:
            x = rows[n]
            while x:
                p = x.bit_length() - 1
                b = basis.get(p)
                if b is None:
                    basis[p] = x; R.append(n); break
                x ^= b
        freq[tuple(R)] = freq.get(tuple(R), 0) + 1
    cand = sorted(freq, key=lambda k: -freq[k])
    print(f"=== h={h} N={N} m={m} Hcount={nH} distinct greedy bases={len(freq)}")
    for R in cand[:3]:
        t0 = time.time()
        tt = tt_for_basis(perH, R, m)
        deg = anf_degree(tt, m)
        facs, cur = factor_linear(tt, m)
        print(f" R={list(R)} freq={freq[R]} coverage={tt.bit_count()} ANFdeg={deg} "
              f"n_hyperplane_factors={len(facs)} residual_is_one={cur == full} "
              f"({round(time.time()-t0,1)}s)", flush=True)
    # one random basis
    import random
    rng = random.Random(3)
    R = tuple(sorted(rng.sample(Z, m)))
    tt = tt_for_basis(perH, R, m)
    deg = anf_degree(tt, m)
    facs, cur = factor_linear(tt, m)
    print(f" random R={list(R)} coverage={tt.bit_count()} ANFdeg={deg} "
          f"n_hyperplane_factors={len(facs)} residual_is_one={cur == full}", flush=True)
