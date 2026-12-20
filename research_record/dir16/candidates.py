"""Candidate-row filtering via coloops, then exhaustive common-basis search.

For each H the rows {row[n] : n in Z(h,N)} have rank m and kernel <H>.
A common basis is an m-subset R of Z that is a basis for every H.

Rows that are coloops for some H (in every basis for that H) can NEVER be in a
common basis; rows that are loops (zero vector) never either.
We compute the union of coloop rows over all H, and candidate set, then
exhaustively test all m-subsets of the candidates for being a common basis
(if the number is <= limit).

Result written to candidates_result.json and printed.
"""
import sys, json, time, itertools, math
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

def coloop_union(h, N):
    m = h // 2
    a = a_seq(N + 1)
    Z = [n for n in range(N + 1) if a[n] == 0]
    union = set()
    loop_rows = set()
    perH = []
    for H in all_H(h):
        rows = rows_for(h, H, N, a)
        # loops: zero rows
        for n in Z:
            if rows[n] == 0:
                loop_rows.add(n)
        E = []
        for n in Z:
            idx = [i for i in Z if i != n]
            if rank_on_index(rows, idx) < m:
                E.append(n)
        union.update(E)
        perH.append((H, rows, tuple(E)))
    return Z, union, loop_rows, perH

def common_basis_search(h, N, perH, Z, union, limit=3_000_000, verbose=True):
    m = h // 2
    cand = [n for n in Z if n not in union]
    nc = len(cand)
    t0 = time.time()
    total = math.comb(nc, m) if nc >= m else 0
    if verbose:
        print(f"h={h} N={N} m={m} z={len(Z)} coloop-union={sorted(union)} "
              f"candidates={cand} ({nc}), C(nc,m)={total}")
    if total == 0:
        return dict(h=h, N=N, cand=cand, total=0, found=None, exhausted=True,
                    elapsed=round(time.time()-t0,2))
    if total > limit:
        return dict(h=h, N=N, cand=cand, total=total, found=None, exhausted=False,
                    elapsed=round(time.time()-t0,2))
    # filter candidates incrementally over H
    subsets = list(itertools.combinations(cand, m))
    if verbose:
        print(f"   starting with {len(subsets)} subsets")
    for i, (H, rows, E) in enumerate(perH):
        # vectorize? do plain loop; stop early by list comprehension
        new = []
        for R in subsets:
            # quick: rank m?
            basis = {}
            ok = True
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
            if verbose:
                print(f"   all eliminated after {i+1} H")
            break
    found = subsets[0] if subsets else None
    res = dict(h=h, N=N, cand=cand, total=total, found=list(found) if found else None,
               common_basis_count=len(subsets), exhausted=True,
               elapsed=round(time.time()-t0,2))
    if verbose:
        print("   RESULT:", {k: res[k] for k in res if k != 'cand'})
    return res

if __name__ == '__main__':
    hs = [int(x) for x in sys.argv[1:]] or [20, 22]
    out = {}
    for h in hs:
        N = 2 * h
        Z, union, loops, perH = coloop_union(h, N)
        print(f"h={h}: z={len(Z)} Z={Z}; coloop-union rows={sorted(union)}; loops={sorted(loops)}")
        r = common_basis_search(h, N, perH, Z, union)
        out[h] = r
        with open(rf'F:\GoldBach\markel-lean\ar20_work\dir16\cand_h{h}.json', 'w') as f:
            json.dump(r, f)
