"""Greedy deletion: find small uniform spanning row sets R (rank m for all H).

Start from R=Z, delete rows (in various orders) while R still spans for every
H.  The final R is an irredundant uniform spanning set.  Several random
orders give upper bounds on the minimum universal spanning size.
"""
import sys, json, time, random
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *

def rank_ok(rows, R, m):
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
    return rk == m

def spans_all(R, perH, m):
    for rows in perH:
        if not rank_ok(rows, R, m):
            return False
    return True

def greedy_delete(Z, perH, m, order):
    R = list(Z)
    for n in order:
        R2 = [x for x in R if x != n]
        if spans_all(R2, perH, m):
            R = R2
    return R

if __name__ == '__main__':
    for spec in (sys.argv[1:] or ['20:56']):
        h, N = map(int, spec.split(':'))
        m = h // 2
        a = a_seq(N + 1)
        Z = [n for n in range(N + 1) if a[n] == 0]
        allH = list(all_H(h))
        perH = [rows_for(h, H, N, a) for H in allH]
        print(f"h={h} N={N} m={m} z={len(Z)} Hcount={len(allH)}", flush=True)
        results = []
        orders = [list(Z), list(reversed(Z))]
        rng = random.Random(12345)
        for t in range(4):
            o = list(Z); rng.shuffle(o); orders.append(o)
        for oi, order in enumerate(orders):
            t0 = time.time()
            R = greedy_delete(Z, perH, m, order)
            print(f"  order#{oi}: size={len(R)} R={R} ({round(time.time()-t0,1)}s)", flush=True)
            results.append(R)
        res = dict(h=h, N=N, z=len(Z), m=m, sizes=[len(R) for R in results],
                   sets=results)
        with open(rf'F:\GoldBach\markel-lean\ar20_work\dir16\greedyspan_h{h}_N{N}.json', 'w') as f:
            json.dump(res, f)
