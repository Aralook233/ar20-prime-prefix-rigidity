import sys, random, time
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir19")
from lib19 import *
QS = (3, 5, 7, 11); RQ = {q: (q - 3) // 2 for q in QS}
def allowed_num(n):
    return all(not (n > RQ[q] and (n - RQ[q]) % q == 0) for q in QS)

def check(S, D, allg=True):
    n = len(S); rows = rows_all(S, D); bad = []
    for g in range(1, D + 1):
        tt = D + g
        if not admissible_t(tt): continue
        if rank_sub(rows, Fstar_set(D, tt, g)) != n - 1:
            bad.append((g, tt))
            if not allg: break
    return bad

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
trials = int(sys.argv[2]) if len(sys.argv) > 2 else 300
rng = random.Random(seed)
t0 = time.time()
fails = 0
for it in range(trials):
    D = rng.choice([55, 60, 70, 80, 90, 100, 120, 150, 200])
    A = [n for n in range(D + 1) if allowed_num(n)]
    if A[-1] != D: D = A[-1]
    n = rng.randint(min(29, len(A)), len(A))
    # ensure full initial core S_30 is contained? try both
    core = [x for x in range(0, 56) if allowed_num(x)]
    if rng.random() < 0.5:
        rest = [x for x in A if x not in set(core)]
        if n < len(core): n = len(core)
        S = sorted(core + rng.sample(rest, n - len(core)))
    else:
        S = sorted(rng.sample(A, n))
    S = sorted(set(S)); D = S[-1]; n = len(S)
    bad = check(S, D, allg=False)
    if bad:
        fails += 1
        print("FAIL seed", seed, "it", it, "D", D, "n", n, "bad", bad[:5])
        print("S=", S)
        if fails >= 10: break
print("done trials", it + 1, "fails", fails, "time", time.time() - t0)
