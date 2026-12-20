import sys, random, time
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir19")
from lib19 import *
QS = (3, 5, 7, 11); RQ = {q: (q - 3) // 2 for q in QS}
def allowed_num(n):
    return all(not (n > RQ[q] and (n - RQ[q]) % q == 0) for q in QS)
S30 = S_of_m(30); S30set = set(S30)

def solve_linear(eqs, nv):
    basis = {}
    for mask, rhs in eqs:
        m = mask; r = rhs
        while m:
            p = m.bit_length() - 1
            if p in basis:
                bm, br = basis[p]; m ^= bm; r ^= br
            else:
                basis[p] = (m, r); break
        if m == 0 and r: return None
    sol = 0
    for p in sorted(basis):
        m, r = basis[p]; val = r; mm = m ^ (1 << p)
        while mm:
            q = mm.bit_length() - 1
            if (sol >> q) & 1: val ^= 1
            mm ^= 1 << q
        if val: sol |= 1 << p
    return sol

def attempt(D, t, rng):
    A = [y for y in range(56, D + 1) if allowed_num(y)]
    if not A or D not in A: return None
    var = {y: i for i, y in enumerate(A)}; nv = len(A)
    g = t - D; F = Fstar_set(D, t, g)
    nP = rng.choice([0, 0, 1, 1, 2, 3, 4, 5])
    P = rng.sample(A, min(nP, len(A)))
    Wbase = rng.sample(S30, rng.randint(2, 14))
    Wtail = rng.sample(P, rng.randint(0, len(P))) if P else []
    W = sorted(set(Wbase) | set(Wtail))
    Wset = set(W)
    # build equations in variables z (tail membership all A)
    eqs = []
    for k in F:
        mask = 0; rhs = 0
        for p in W:
            for x in (p - k, p + k):
                if x < 0: continue
                if x in S30set: rhs ^= 1
                elif x in var: mask ^= 1 << var[x]
                # else not in S
        eqs.append((mask, rhs))
    eqs.append((1 << var[D], 1))
    for p in P: eqs.append((1 << var[p], 1))
    sol = solve_linear(eqs, nv)
    if sol is None: return None
    z = [A[i] for i in range(nv) if (sol >> i) & 1]
    S = sorted(set(S30) | set(z))
    if max(S) != D: return None
    if set(W) == set(S): return None
    rows = rows_all(S, D)
    # verify W kernel on F*
    for k in F:
        dot = 0
        for p in W:
            c = 0
            if p >= k and (p - k) in set(S): c ^= 1
            if (p + k) in set(S): c ^= 1
            dot ^= c
        if dot: return None
    rk = rank_sub(rows, F)
    if rk != len(S) - 1:
        return (S, D, t, W, rk, len(S) - 1, len(z))
    return None

if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    nt = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rng = random.Random(seed); t0 = time.time(); found = 0
    for it in range(nt):
        D = rng.randint(60, 250)
        while D <= 250 and not allowed_num(D): D += 1
        if D > 250: continue
        g = rng.randint(1, D); t = D + g
        if not admissible_t(t): continue
        for tr in range(40):
            res = attempt(D, t, rng)
            if res:
                S, D, t, W, rk, nm1, nz = res
                print("FOUND C COUNTEREXAMPLE D", D, "t", t, "n", len(S), "rank", rk, "n-1", nm1)
                print("S=", S); print("W=", W); print("tail size", nz, flush=True)
                found += 1; break
        if found: break
        if it % 20 == 0: print("it", it, "time", time.time() - t0, flush=True)
    print("done found", found, "time", time.time() - t0)
