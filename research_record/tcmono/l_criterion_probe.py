"""Probe the L_x non-injectivity statement for near-complete S' = B_t \\ R
(R a few missing true prime exponents), without t-completeness.

For each S' with dim C_{S'} >= 2, each optional x not in S' (and x < max S')
test whether L_x restricted to C_{S'} is injective; also whether
S' u {x} passes Pcond.  Injective + S passes would be a monotonicity
counterexample outside the t-complete class."""
import sys, itertools
from monolib import *

P = sieve(2000000)


def nullspace_basis(rows, n):
    piv = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in piv:
                r ^= piv[p]
            else:
                piv[p] = r
                break
    out = []
    for f in range(n):
        if f in piv:
            continue
        v = 1 << f
        for p in sorted(piv):
            if ((piv[p] ^ (1 << p)) & v).bit_count() & 1:
                v |= (1 << p)
        out.append(v)
    return out


def L_rank(S2, t, x):
    """rank of L_x on C_{S2}, where the codomain is B(S2 u {x}, t)."""
    S = sorted(S2 + [x])
    D = S[-1]
    rows2 = rowdict(S2)
    SS2 = set(S2)
    rb2 = [rows2.get(k, 0) for k in range(1, D + 1) if (t - k) not in SS2]
    C = nullspace_basis(rb2, len(S2))
    if not C:
        return 0, 0
    SS = set(S)
    Bk = [k for k in range(1, D + 1) if (t - k) not in SS]
    idx = {v: i for i, v in enumerate(S2)}
    bas = {}
    for v in C:
        m = 0
        for j, k in enumerate(Bk):
            a = idx.get(x - k)
            b = idx.get(x + k)
            bit = 0
            if a is not None:
                bit ^= (v >> a) & 1
            if b is not None:
                bit ^= (v >> b) & 1
            if bit:
                m |= 1 << j
        while m:
            p = m.bit_length() - 1
            if p in bas:
                m ^= bas[p]
            else:
                bas[p] = m
                break
    return len(C), len(bas)


def probe(t, kmax, maxsets=10**9):
    B = [x for x in range(t) if P[2 * x + 3]]
    Copt = [x for x in range(t) if allowed(x) and not P[2 * x + 3]]
    Bmax = B[-1]
    stats = {}
    examples_inj = []
    mono_fail = []
    nRtot = 0
    for s in range(0, kmax + 1):
        cnt_dim_ge2 = 0
        cnt_inj = 0
        cnt_inj_pass = 0
        tested_sets = 0
        for R in itertools.combinations(B, s):
            if tested_sets >= maxsets:
                break
            Rset = set(R)
            S2 = [v for v in B if v not in Rset]
            if not S2:
                continue
            D2 = S2[-1]
            rows2 = rowdict(S2)
            r2 = rankB(S2, t, D2, rows2)
            dimC = len(S2) - r2
            tested_sets += 1
            if dimC < 2:
                continue
            cnt_dim_ge2 += 1
            for x in Copt:
                if x >= D2:
                    continue
                dc, lr = L_rank(S2, t, x)
                if lr == dc:
                    cnt_inj += 1
                    S = sorted(S2 + [x])
                    passS = (rankB(S, t, S[-1], rowdict(S)) == len(S) - 1)
                    if passS:
                        cnt_inj_pass += 1
                        if len(mono_fail) < 5:
                            mono_fail.append((t, R, x, S2))
                    if len(examples_inj) < 5:
                        examples_inj.append((t, R, x, dimC, lr))
        print('t', t, '|R|', s, 'sets', tested_sets, 'dimC>=2', cnt_dim_ge2,
              'injective L', cnt_inj, 'injective+PcondS', cnt_inj_pass, flush=True)
    print('MONO FAILURES', mono_fail[:3], flush=True)
    print('injective examples', examples_inj[:3], flush=True)


if __name__ == '__main__':
    t = int(sys.argv[1]); km = int(sys.argv[2])
    probe(t, km, int(sys.argv[3]) if len(sys.argv) > 3 else 10**9)
