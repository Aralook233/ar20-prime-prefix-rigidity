import sys, itertools, time
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir19")
from lib19 import *
QS = (3, 5, 7, 11); RQ = {q: (q - 3) // 2 for q in QS}
def allowed_num(n):
    return all(not (n > RQ[q] and (n - RQ[q]) % q == 0) for q in QS)

S30 = S_of_m(30)
Dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 85
t0 = time.time(); total = 0; fails = 0
for D in range(56, Dmax + 1):
    A = [n for n in range(56, D + 1) if allowed_num(n)]
    for r in range(0, len(A) + 1):
        for comb in itertools.combinations(A, r):
            S = sorted(S30 + list(comb)); D0 = S[-1]; n = len(S)
            rows = rows_all(S, D0); bad = None
            for g in range(1, D0 + 1):
                tt = D0 + g
                if not admissible_t(tt): continue
                if rank_sub(rows, Fstar_set(D0, tt, g)) != n - 1:
                    bad = (g, tt); break
            total += 1
            if bad:
                fails += 1
                print("FAIL D", D0, "n", n, "bad", bad, "S", S, flush=True)
    print("D", D, "cumulative sets", total, "fails", fails, "time", time.time() - t0, flush=True)
print("TOTAL", total, "fails", fails)
