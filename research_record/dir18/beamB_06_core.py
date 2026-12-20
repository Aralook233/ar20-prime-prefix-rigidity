"""Core-strengthened tests: S30 <= S <= residue-allowed, admissible t.

Also prints the S30-only failures at non-admissible t=56,57,58 as a boundary.
"""
import random, sys, os, time
sys.path.insert(0, os.path.join('..', 'dir19'))
from lib19 import rows_all, admissible_t, QS, RQ
from gf2 import S_of_m, prime_list, rank_rows, nullspace

def allowed(x):
    return all(not (x > RQ[q] and (x - RQ[q]) % q == 0) for q in QS)

S30 = S_of_m(30)
print("S30", S30, "all allowed<=55?", all(allowed(x) for x in S30),
      "size", len(S30), "D", max(S30))

pr = prime_list()
# S30-only boundary failures
S = S30; D = max(S); n = len(S); Ss = set(S)
rows = rows_all(S, D)
for t in [56, 57, 58, 59, 60, 61, 62]:
    B = [k for k in range(1, D+1) if t-k not in Ss]
    rk = rank_rows([rows[k] for k in B])
    print("S30 t", t, "h", t-D, "admissible", admissible_t(t), "rank", rk, "target", n-1)

random.seed(20261219)
fails = []
trials = 0
t0 = time.time()
while trials < 5000:
    D = random.choice([random.randint(56, 120), random.randint(120, 400), random.randint(400, 1500)])
    pool = [x for x in range(56, D+1) if allowed(x)]
    # random density incl. sparse and dense
    p = random.choice([0.1, 0.2, 0.35, 0.5, 0.75, 0.9, 1.0])
    S = S30 + [x for x in pool if random.random() < p]
    # ensure D is in S if pool includes D? not required; use actual max
    Dm = max(S)
    n = len(S); Ss = set(S)
    rows = rows_all(S, Dm)
    # choose some admissible t > Dm, including small and random
    cand = [Dm + 1, Dm + 2, Dm + 3]
    # find next admissible t
    tt = Dm + 1
    while not admissible_t(tt): tt += 1
    cand.append(tt)
    cand += [random.randint(Dm+1, Dm+max(3, Dm//2)) for _ in range(3)]
    for t in set(cand):
        if not admissible_t(t) or t <= Dm: continue
        trials += 1
        B = [k for k in range(1, Dm+1) if t-k not in Ss]
        if rank_rows([rows[k] for k in B]) != n-1:
            fails.append((Dm, len(S), t, t-Dm, sorted(S)))
            print("FAIL", Dm, len(S), t, t-Dm)
        if trials % 200 == 0:
            print("trials", trials, "elapsed", round(time.time()-t0,1), "fails", len(fails), flush=True)
print("TOTAL trials", trials, "fails", len(fails), "time", round(time.time()-t0,1))
for f in fails[:5]: print("FAILREC", f[:4])
