"""Random sampling of m-row bases for h=20/22 at N=2h: coverage distribution
and greedy cover size using sampled bases (extends the greedy-base family).
"""
import sys, random, time, itertools
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

def cov(rows_list, R, m):
    mask = 0
    for i, rows in enumerate(rows_list):
        basis = {}; rk = 0
        for n in R:
            x = rows[n]
            while x:
                p = x.bit_length() - 1
                b = basis.get(p)
                if b is None:
                    basis[p] = x; rk += 1; break
                x ^= b
        if rk == m:
            mask |= 1 << i
    return mask

for spec, nsamp in [(a.split(':')[0] + ':' + a.split(':')[1], int(a.split(':')[2])) for a in sys.argv[1:]]:
    h, N = map(int, spec.split(':'))
    m = h // 2
    a = a_seq(N + 1)
    Z = [n for n in range(N + 1) if a[n] == 0]
    allH = list(all_H(h))
    perH = [rows_for(h, H, N, a) for H in allH]
    nH = len(allH)
    rng = random.Random(777)
    masks = []
    t0 = time.time()
    for t in range(nsamp):
        R = tuple(sorted(rng.sample(Z, m)))
        masks.append(cov(perH, R, m))
    cc = sorted((mk.bit_count() for mk in masks), reverse=True)
    print(f"h={h} N={N}: sampled {nsamp} random m-row bases; coverage mean {sum(cc)/len(cc):.1f} "
          f"max {cc[0]} min {cc[-1]} zeros {sum(1 for x in cc if x==0)} ({round(time.time()-t0,1)}s)")
    universe = (1 << nH) - 1
    covered = 0; chosen = []
    remaining = list(range(len(masks)))
    while covered != universe:
        best = max(remaining, key=lambda i: (masks[i] & ~covered).bit_count())
        g = (masks[best] & ~covered).bit_count()
        if g == 0: break
        chosen.append(best); covered |= masks[best]; remaining.remove(best)
    print(f"   greedy cover from sample: size {len(chosen)} covered {covered.bit_count()}/{nH}")
    print("   chosen bases:", [tuple(sorted(rng.sample(Z, m))) for _ in []] or [list(masks[i].bit_count() for i in chosen)])
    import json, os
    out = dict(h=h, N=N, nsamp=nsamp, cover_size=len(chosen),
               coverage_counts=[masks[i].bit_count() for i in chosen],
               bases=[], note='re-run of the sampler; base tuples below')
    # regenerate chosen base tuples deterministically by replaying RNG
    rng2 = random.Random(777)
    allR = [tuple(sorted(rng2.sample(Z, m))) for _ in range(nsamp)]
    out['bases'] = [list(allR[i]) for i in chosen]
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'random_cover_h{h}_N{N}.json'), 'w') as f:
        json.dump(out, f)
    print("   saved chosen bases to random_cover json")
