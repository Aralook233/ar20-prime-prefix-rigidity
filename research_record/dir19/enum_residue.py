import sys, itertools, time
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir19")
from lib19 import *
QS = (3, 5, 7, 11); RQ = {q: (q - 3) // 2 for q in QS}
def allowed_num(n):
    return all(not (n > RQ[q] and (n - RQ[q]) % q == 0) for q in QS)

Dmax = int(sys.argv[1]); nmin = int(sys.argv[2]); nmax = int(sys.argv[3])
A = [n for n in range(Dmax + 1) if allowed_num(n)]
core = [0, 1, 2, 4]
rest = [x for x in A if x not in core]
t0 = time.time(); cnt = 0; fails = 0
for r in range(max(0, nmin - 4), min(len(rest), nmax - 4) + 1):
    for comb in itertools.combinations(rest, r):
        S = sorted(core + list(comb))
        D = S[-1]; n = len(S)
        rows = rows_all(S, D)
        bad = None
        for g in range(1, D + 1):
            tt = D + g
            if not admissible_t(tt): continue
            if rank_sub(rows, Fstar_set(D, tt, g)) != n - 1:
                bad = (g, tt); break
        cnt += 1
        if bad:
            fails += 1
            print("FAIL D", D, "n", n, "bad", bad, "S", S, flush=True)
            if fails >= 5: sys.exit(0)
    print("done r", r, "cnt", cnt, "fails", fails, "time", time.time() - t0, flush=True)
print("TOTAL", cnt, "fails", fails)
