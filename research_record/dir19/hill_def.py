import sys, random, time
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir19")
from lib19 import *
QS = (3, 5, 7, 11); RQ = {q: (q - 3) // 2 for q in QS}
def allowed_num(n):
    return all(not (n > RQ[q] and (n - RQ[q]) % q == 0) for q in QS)

def null_F(S, D, t, g, F=None):
    n = len(S); rows = rows_all(S, D)
    if F is None: F = Fstar_set(D, t, g)
    return n - rank_sub(rows, F)

seed = int(sys.argv[1]); trials = int(sys.argv[2])
rng = random.Random(seed); t0 = time.time()
S30 = S_of_m(30); core = set(S30)
best_overall = 0
for trial in range(trials):
    D = rng.randint(90, 180)
    allowed = [n for n in range(56, D + 1) if allowed_num(n)]
    if D not in allowed: continue
    allowed = [n for n in allowed if n != D]
    # choose t admissible, t > D, g=t-D in 1..D maybe
    while True:
        g = rng.randint(1, D); t = D + g
        if admissible_t(t): break
    F = Fstar_set(D, t, g)
    # random initial S: include S30 and maybe D (to fix max), subset of allowed plus D
    S = set(S30) | {D}
    for x in allowed:
        if rng.random() < rng.random(): S.add(x)
    def val(S):
        return null_F(sorted(S), D, t, g, F)
    cur = val(S); best = cur; bestS = set(S)
    for it in range(300):
        x = rng.choice(allowed + [D])
        S2 = set(S)
        if x in S2 and x != D and x not in core: S2.remove(x)
        else: S2.add(x)
        # ensure max = D
        if D not in S2: continue
        v = val(S2)
        if v >= cur or rng.random() < 0.01:
            S, cur = S2, v
            if cur > best:
                best = cur; bestS = set(S)
        if best > 1: break
    if best > 1:
        print("FOUND deficiency", best, "D", D, "t", t, "g", g, "n", len(bestS))
        print("S=", sorted(bestS), flush=True)
        break
    best_overall = max(best_overall, best)
    if trial % 20 == 0:
        print("trial", trial, "bestso", best_overall, "time", time.time() - t0, flush=True)
print("done best", best_overall, "time", time.time() - t0)
