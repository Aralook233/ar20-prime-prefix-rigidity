import sys, random, time
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir19")
from lib19 import *
QS = (3, 5, 7, 11); RQ = {q: (q - 3) // 2 for q in QS}
def allowed_num(n):
    return all(not (n > RQ[q] and (n - RQ[q]) % q == 0) for q in QS)

S30 = S_of_m(30)
S30set = set(S30)

def solve_linear(eqs, nv):
    """eqs: list of (mask, rhs). return one solution int or None."""
    basis = {}
    for mask, rhs in eqs:
        m = mask; r = rhs
        while m:
            p = m.bit_length() - 1
            if p in basis:
                bm, br = basis[p]; m ^= bm; r ^= br
            else:
                basis[p] = (m, r); break
        if m == 0 and r:
            return None
    # assign free vars 0
    sol = 0
    for p in sorted(basis):
        m, r = basis[p]
        # m has leading bit p; lower bits may exist (free/pivots)
        val = r
        mm = m ^ (1 << p)
        while mm:
            q = mm.bit_length() - 1
            if (sol >> q) & 1: val ^= 1
            mm ^= 1 << q
        if val: sol |= 1 << p
    # verify
    for m, r in eqs:
        if ((m & sol).bit_count() & 1) != r:
            return None
    return sol

def search(D, t, rng, tries=200):
    A = [y for y in range(56, D + 1) if allowed_num(y)]
    if not A or D not in A: return None
    var = {y: i for i, y in enumerate(A)}
    nv = len(A)
    g = t - D
    F = Fstar_set(D, t, g)
    for it in range(tries):
        kk = rng.randint(2, 12)
        W = rng.sample(S30, kk)
        eqs = []
        ok = True
        for k in F:
            mask = 1 << var[D]  # constraint z_D = 1 is added once separately, not here
            mask = 0; rhs = 0
            for p in W:
                # term a_{p-k}: if p-k in S30 -> const 1; elif in allowed tail var -> bit; else 0
                x = p - k
                if x >= 0:
                    if x in S30set: rhs ^= 1
                    elif x in var: mask ^= 1 << var[x]
                    # elif allowed but not in A because >D? x<=p<=55 so no
                x = p + k
                if x in S30set: rhs ^= 1
                elif x in var: mask ^= 1 << var[x]
                # if x allowed but >D then 0 in S anyway; if not allowed 0
            eqs.append((mask, rhs))
        eqs.append((1 << var[D], 1))  # z_D = 1
        sol = solve_linear(eqs, nv)
        if sol is None: continue
        z = [A[i] for i in range(nv) if (sol >> i) & 1]
        S = sorted(set(S30) | set(z))
        D0 = max(S)
        if D0 != D: continue
        # verify w (on S30 only) is kernel of actual F* rows and nonconstant on S
        if not any(z): continue
        rows = rows_all(S, D)
        # dot product of W-supported w with row
        bad = []
        for k in F:
            v = rows[k]
            # w vector bits: need map S positions
            # simply sum over p in W of d_k(p)
            dot = 0
            for p in W:
                # count neighbors in S
                c = 0
                if p >= k and (p - k) in S: c ^= 1
                if (p + k) in S: c ^= 1
                dot ^= c
            if dot: bad.append(k); break
        if bad: continue
        # nonconstant: W is proper nonempty subset of S (requires z nonempty)
        if set(W) == set(S): continue
        rk = rank_sub(rows, F)
        return (S, D, t, W, rk, len(S) - 1)
    return None

if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    nt = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rng = random.Random(seed); t0 = time.time()
    found = 0
    for it in range(nt):
        D = rng.randint(60, 300)
        # make D allowed by finding next allowed <=300
        while D <= 300 and not allowed_num(D): D += 1
        if D > 300: continue
        g = rng.randint(1, D); t = D + g
        if not admissible_t(t): continue
        res = search(D, t, rng, tries=80)
        if res:
            S, D, t, W, rk, nm1 = res
            print("FOUND C COUNTEREXAMPLE D", D, "t", t, "n", len(S), "rank", rk, "n-1", nm1)
            print("S=", S); print("W=", W, flush=True)
            found += 1; break
        if it % 20 == 0:
            print("it", it, "time", time.time() - t0, flush=True)
    print("done found", found, "time", time.time() - t0)
