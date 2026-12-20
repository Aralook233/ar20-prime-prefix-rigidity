"""Correct common-basis test.

Definitions for fixed h,N:
  Z = {n<=N : a_n=0} (all zero rows).
  For each H, row[n] in F2^{m+1}; the whole row set has rank m, kernel <H>.
  loop(H)   = rows with row[n]=0 (in no basis for that H).
  coloop(H) = rows with rank(all except n) = m-1 (in every basis for H).

A common basis R (an m-subset that is a basis for EVERY H) must satisfy:
  F := union_H coloop(H)  subset  R,   and   R cap L = empty, L := union_H loop(H).
So:
  - if F ∩ L != empty  -> NO common basis (a row forced by one H, killed by another);
  - if |F| > m         -> NO;
  - else R = F ∪ S, S subset of Z \ (F ∪ L), |S| = m-|F|.
We exhaustively test all such S (if the count is <= limit).
"""
import sys, json, time, itertools, math
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

def scan(h, N):
    m = h // 2
    a = a_seq(N + 1)
    Z = [n for n in range(N + 1) if a[n] == 0]
    loop_witness = {}   # n -> H
    coloop_witness = {} # n -> H
    perH = []
    for H in all_H(h):
        rows = rows_for(h, H, N, a)
        for n in Z:
            if rows[n] == 0 and n not in loop_witness:
                loop_witness[n] = H
        for n in Z:
            idx = [i for i in Z if i != n]
            if rank_on_index(rows, idx) < m and n not in coloop_witness:
                coloop_witness[n] = H
        perH.append((H, rows))
    return Z, loop_witness, coloop_witness, perH

def solve(h, N, perH, Z, lw, cw, limit=2_000_000):
    m = h // 2
    F = sorted(cw); L = set(lw)
    t0 = time.time()
    inter = sorted(set(F) & L)
    res = dict(h=h, N=N, Z=Z, loop_union=sorted(L), coloop_union=F,
               loops_witness={str(k): v for k, v in lw.items()},
               coloops_witness={str(k): v for k, v in cw.items()},
               F_cap_L=inter)
    if inter:
        res.update(common_basis='NO', reason='F ∩ L nonempty', exhausted=True,
                   elapsed=round(time.time()-t0,2))
        return res
    if len(F) > m:
        res.update(common_basis='NO', reason='|F|>m', exhausted=True,
                   elapsed=round(time.time()-t0,2))
        return res
    pool = [n for n in Z if n not in L and n not in set(F)]
    need = m - len(F)
    total = math.comb(len(pool), need) if len(pool) >= need else 0
    res.update(pool=pool, need=need, total=total)
    if total == 0:
        res.update(common_basis='NO', reason='not enough pool', exhausted=True,
                   elapsed=round(time.time()-t0,2))
        return res
    if total > limit:
        res.update(common_basis='UNKNOWN', exhausted=False,
                   elapsed=round(time.time()-t0,2))
        return res
    subsets = list(itertools.combinations(pool, need))
    for i, (H, rows) in enumerate(perH):
        new = []
        for S in subsets:
            R = F + list(S)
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
                new.append(S)
        subsets = new
        if not subsets:
            break
    res.update(common_basis='YES' if subsets else 'NO', exhausted=True,
               count=len(subsets),
               found=([F + list(subsets[0])] if subsets else None),
               elapsed=round(time.time()-t0,2))
    return res

if __name__ == '__main__':
    specs = sys.argv[1:] or ['20:56']
    for spec in specs:
        h, N = map(int, spec.split(':'))
        Z, lw, cw, perH = scan(h, N)
        r = solve(h, N, perH, Z, lw, cw)
        print(f"h={h} N={N} m={h//2} z={len(Z)}")
        print(f"   L(loop-union,{len(lw)}): {sorted(lw)}")
        print(f"   F(coloop-union,{len(cw)}): {sorted(cw)}")
        print(f"   F∩L: {r.get('F_cap_L')}  |F|={len(cw)}")
        print(f"   pool: {r.get('pool')}; need {r.get('need')}; total {r.get('total')}")
        print(f"   common_basis: {r.get('common_basis')} reason={r.get('reason')} count={r.get('count')} found={r.get('found')} elapsed={r.get('elapsed')}")
        with open(rf'F:\GoldBach\markel-lean\ar20_work\dir16\commonbasis_h{h}_N{N}.json', 'w') as f:
            json.dump({k: v for k, v in r.items() if k not in ('Z',)}, f)
