import sys, time
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir19")
from lib19 import *

m0 = int(sys.argv[1]); m1 = int(sys.argv[2])
t0 = time.time()
for m in range(m0, m1 + 1):
    S = S_of_m(m); D = max(S); n = len(S)
    rows = rows_all(S, D)
    bad = []; checked = 0
    for g in range(1, D + 1):
        tt = D + g
        if not admissible_t(tt): continue
        checked += 1
        rk = rank_sub(rows, Fstar_set(D, tt, g))
        if rk != n - 1: bad.append((g, tt, rk))
    print(f"m={m} D={D} n={n} checked={checked} bad={bad[:20]}", flush=True)
    if bad:
        print("FOUND FAILURE", flush=True)
print("total time", time.time() - t0)
