"""Minimal size of a UNIFORM SPANNING row set: R subset Z such that
rank(rows_H[R]) = m for EVERY H.  (R need not be a basis: it may have >m rows,
and then the m-pivot subset varies with H.)

We scan k = m, m+1, ... and filter all k-subsets through all H.
"""
import sys, json, time, itertools, math
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

def load_scan(h, N):
    m = h // 2
    a = a_seq(N + 1)
    Z = [n for n in range(N + 1) if a[n] == 0]
    perH = []
    for H in all_H(h):
        perH.append((H, rows_for(h, H, N, a)))
    return Z, perH

def filter_subsets(subsets, perH, m):
    """Keep S with rank m for every H."""
    for H, rows in perH:
        new = []
        for S in subsets:
            basis = {}
            rk = 0
            for n in S:
                x = rows[n]
                while x:
                    p = x.bit_length() - 1
                    b = basis.get(p)
                    if b is None:
                        basis[p] = x
                        rk += 1
                        break
                    x ^= b
            if rk == m:
                new.append(S)
        subsets = new
        if not subsets:
            break
    return subsets

def minimal_span(h, N, kmax=None, limit=4_000_000):
    t0 = time.time()
    m = h // 2
    Z, perH = load_scan(h, N)
    z = len(Z)
    if kmax is None:
        kmax = z
    for k in range(m, kmax + 1):
        total = math.comb(z, k)
        print(f"h={h} N={N} k={k} C(z,k)={total} ({round(time.time()-t0,1)}s)", flush=True)
        if total > limit:
            print("   skip: too many subsets")
            return dict(h=h, N=N, kmax=k-1, minimal=None, elapsed=round(time.time()-t0,1))
        subsets = list(itertools.combinations(Z, k))
        good = filter_subsets(subsets, perH, m)
        print(f"   good subsets: {len(good)} ({round(time.time()-t0,1)}s)", flush=True)
        if good:
            return dict(h=h, N=N, minimal=k, count=len(good), example=list(good[0]),
                        elapsed=round(time.time()-t0,1))
    return dict(h=h, N=N, minimal=None, note='none up to kmax', elapsed=round(time.time()-t0,1))

if __name__ == '__main__':
    for spec in (sys.argv[1:] or ['20:56']):
        h, N = map(int, spec.split(':'))
        r = minimal_span(h, N)
        print("RESULT", r)
        with open(rf'F:\GoldBach\markel-lean\ar20_work\dir16\spanmin_h{h}_N{N}.json', 'w') as f:
            json.dump(r, f)
