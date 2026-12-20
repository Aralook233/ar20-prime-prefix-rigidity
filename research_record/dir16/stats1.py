"""First descriptive statistics of rank witnesses for all H, even h.

For each h: every palindromic monic H of degree h (2^(h/2) of them).
Uses window N=2h (for h>=19 all H are good at N=2h per prior work;
h<=18 may contain failures at 2h but we still compute).
Records:
  - W(H) histogram (minimal N), argmax
  - greedy pivot-row set (ascending n over zero rows) : distinct count, top
  - greedy pivot-column set : distinct count, top
  - coloop distribution: rows n in Z with rank(Z\{n}) < rank(Z)
  - for each n in Z: #H where n is a greedy pivot row
  - counts of H per W (i.e. number of 'last needed' rows)
"""
import sys, json, collections, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

def analyze(h, N=None, verbose=True):
    if N is None:
        N = 2 * h
    m = h // 2
    a = a_seq(max(N, 2*h) + 1)
    Z = [n for n in range(N + 1) if a[n] == 0]
    z = len(Z)
    Hcount = 1 << m
    wh = collections.Counter()
    greedy_rows = collections.Counter()
    greedy_cols = collections.Counter()
    pivot_row_counts = collections.Counter()
    coloop_hist = collections.Counter()
    coloop_sets = collections.Counter()
    fullrank = 0
    Ws = {}
    argmax = None
    wmax = -1
    per_H = []
    t0 = time.time()
    for H in all_H(h):
        rows = rows_for(h, H, N, a)
        # W via incremental elimination
        basis = {}
        rk = 0
        w = None
        for n in Z:
            x = rows[n]
            while x:
                p = x.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    rk += 1
                    break
            if rk == m:
                w = n
                break
        if w is None:
            wh[None] += 1
            continue
        fullrank += 1
        wh[w] += 1
        if w > wmax:
            wmax = w; argmax = H
        # greedy pivot rows / cols (ascending over Z)
        basis = {}
        prows = []
        pcols = []
        for n in Z:
            x = rows[n]
            while x:
                p = x.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    pcols.append(p)
                    prows.append(n)
                    break
        greedy_rows[tuple(prows)] += 1
        greedy_cols[tuple(pcols)] += 1
        for n in prows:
            pivot_row_counts[n] += 1
        # coloops: rank of rows without n
        # only do if z not too large
        if z <= 80:
            # compute rank of rows[Z] without each n (use rank_on_index)
            E = []
            for n in Z:
                idx = [i for i in Z if i != n]
                if rank_on_index(rows, idx) < m:
                    E.append(n)
            coloop_hist[len(E)] += 1
            coloop_sets[tuple(E)] += 1
        per_H.append((H, w))
    res = dict(h=h, N=N, z=z, Hcount=Hcount, fullrank=fullrank,
               wmax=wmax, argmax=argmax,
               wh={str(k): v for k, v in wh.items()},
               n_distinct_greedy_rows=len(greedy_rows),
               n_distinct_greedy_cols=len(greedy_cols),
               top_greedy_rows=[[list(k), v] for k, v in greedy_rows.most_common(15)],
               top_greedy_cols=[[list(k), v] for k, v in greedy_cols.most_common(15)],
               pivot_row_counts=dict(sorted(pivot_row_counts.items())),
               coloop_hist=dict(sorted(coloop_hist.items())),
               n_distinct_coloop_sets=len(coloop_sets),
               top_coloop_sets=[[list(k), v] for k, v in coloop_sets.most_common(10)],
               elapsed=round(time.time() - t0, 1))
    if verbose:
        print(f"h={h} N={N} z={z} Hcount={Hcount} fullrank={fullrank} Wmax={wmax} argmax={hex(argmax) if argmax else None}")
        print("   W hist:", dict(sorted((str(k), v) for k, v in wh.items())))
        print("   distinct greedy row sets:", len(greedy_rows), " distinct greedy col sets:", len(greedy_cols))
        print("   top greedy rows:", [ (list(k),v) for k,v in greedy_rows.most_common(8)])
        print("   top greedy cols:", [ (list(k),v) for k,v in greedy_cols.most_common(8)])
        print("   pivot row frequency:", dict(sorted(pivot_row_counts.items())))
        print("   coloop hist:", dict(sorted(coloop_hist.items())), " distinct coloop sets:", len(coloop_sets))
        print("   top coloop sets:", [(list(k),v) for k,v in coloop_sets.most_common(5)])
        print("   elapsed", res['elapsed'])
    return res, per_H

if __name__ == '__main__':
    hs = [int(x) for x in sys.argv[1:]] or [12, 16, 18, 20]
    for h in hs:
        r, _ = analyze(h)
        with open(rf'F:\GoldBach\markel-lean\ar20_work\dir16\stats1_h{h}.json', 'w') as f:
            json.dump(r, f)
