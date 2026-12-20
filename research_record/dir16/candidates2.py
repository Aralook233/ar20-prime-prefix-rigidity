"""Loop/coloop union at arbitrary window N, and (if feasible) exhaustive
common-basis search over robust rows.

robust rows = rows that are neither zero (loop) for any H nor a coloop for
any H.  A common basis (fixed m-subset working for every H) can only use
robust rows.
"""
import sys, json, time, itertools, math
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

def scan(h, N):
    m = h // 2
    a = a_seq(N + 1)
    Z = [n for n in range(N + 1) if a[n] == 0]
    loop_union = set()
    coloop_union = set()
    perH = []
    for H in all_H(h):
        rows = rows_for(h, H, N, a)
        for n in Z:
            if rows[n] == 0:
                loop_union.add(n)
        E = []
        for n in Z:
            idx = [i for i in Z if i != n]
            if rank_on_index(rows, idx) < m:
                E.append(n)
        coloop_union.update(E)
        perH.append((H, rows))
    robust = [n for n in Z if n not in loop_union and n not in coloop_union]
    return Z, loop_union, coloop_union, robust, perH

def common_basis(h, N, perH, robust, limit=2_000_000):
    m = h // 2
    nc = len(robust)
    total = math.comb(nc, m) if nc >= m else 0
    t0 = time.time()
    if total == 0 or total > limit:
        return dict(h=h, N=N, robust=robust, total=total, exhausted=False,
                    found=None, elapsed=round(time.time()-t0,2))
    subsets = list(itertools.combinations(robust, m))
    for i, (H, rows) in enumerate(perH):
        new = []
        for R in subsets:
            basis = {}
            rk = 0
            for n in R:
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
                new.append(R)
        subsets = new
        if not subsets:
            break
    return dict(h=h, N=N, robust=robust, total=total, exhausted=True,
                found=list(subsets[0]) if subsets else None,
                common_basis_count=len(subsets), elapsed=round(time.time()-t0,2))

if __name__ == '__main__':
    # args: list of "h:N"
    specs = sys.argv[1:] or ['20:40', '22:44']
    out = {}
    for spec in specs:
        h, N = map(int, spec.split(':'))
        Z, lu, cu, robust, perH = scan(h, N)
        r = common_basis(h, N, perH, robust)
        print(f"h={h} N={N} m={h//2} z={len(Z)}")
        print(f"   loop-union ({len(lu)}): {sorted(lu)}")
        print(f"   coloop-union ({len(cu)}): {sorted(cu)}")
        print(f"   robust ({len(robust)}): {robust}; C(rob,m)={r['total']}")
        print(f"   common-basis: {r}")
        out[spec] = r
        with open(r'F:\GoldBach\markel-lean\ar20_work\dir16\cand2_result.json', 'w') as f:
            json.dump(out, f)
