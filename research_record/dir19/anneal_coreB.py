import sys, random, math, time
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir19")
from lib19 import *
QS = (3, 5, 7, 11); RQ = {q: (q - 3) // 2 for q in QS}
def allowed_num(n):
    return all(not (n > RQ[q] and (n - RQ[q]) % q == 0) for q in QS)
S30 = S_of_m(30)

def run_trial(rng, Dmax=220, iters=120):
    D = rng.randint(60, Dmax)
    while D <= Dmax and not allowed_num(D): D += 1
    if D > Dmax: return None
    tail = [y for y in range(56, D + 1) if allowed_num(y)]
    if not tail or tail[-1] != D: return None
    g = rng.randint(1, D); t = D + g
    if not admissible_t(t): return None
    B = B_set(sorted(set(S30) | set(tail)), D, t, g)  # depends on S! care: B depends on S
    # We'll recompute B per state since it depends on S membership (t-k in S).
    bits = rng.getrandbits(len(tail)); bits |= 1 << (len(tail) - 1)
    def build(bits):
        return sorted(set(S30) | {tail[i] for i in range(len(tail)) if (bits >> i) & 1})
    S = build(bits)
    def val(S):
        n = len(S); rows = rows_all(S, D)
        return n - rank_sub(rows, B_set(S, D, t, g))
    cur = val(S); best = cur
    for it in range(iters):
        nb = bits
        for _ in range(rng.choice([1, 1, 1, 2, 3])):
            nb ^= 1 << rng.randrange(len(tail))
        nb |= 1 << (len(tail) - 1)
        S2 = build(nb); v = val(S2)
        if v >= cur or rng.random() < math.exp((v - cur) * 4):
            bits, S, cur = nb, S2, v
            if cur > best: best = cur
        if cur > 1:
            return (S, D, t, cur)
    return None

if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    rng = random.Random(seed); t0 = time.time()
    for tr in range(trials):
        res = run_trial(rng)
        if res:
            S, D, t, v = res
            print("FOUND Q DEF", v, "D", D, "t", t, "S", S, flush=True); break
        if tr % 20 == 0: print("trial", tr, "time", time.time() - t0, flush=True)
    print("done time", time.time() - t0)
