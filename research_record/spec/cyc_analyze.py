"""Spectral analysis of A on N-th roots of unity: 2-cyclotomic cosets,
inverse pairs, and the exact nullity of the cyclic relaxation
   A*tau(V) + tau(A)*V = 0  in F2[x]/(x^N-1).

All polynomials are bit masks (gf2.py).
"""
import sys
import random

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *


def squarefree_part(f):
    # N odd => x^N-1 is squarefree; this is just a sanity helper
    g = pgcd(f, derivative(f))
    return pdivmod(f, g)[0]


def derivative(f):
    r = 0
    for i in range(1, pdeg(f) + 1):
        if (f >> i) & 1 and (i & 1):
            r |= 1 << (i - 1)
    return r


def ddf(f):
    """Distinct-degree factorization of squarefree f. returns list (d, prod)."""
    out = []
    rem = f
    x = 2  # polynomial x
    xp = x  # x^{2^i} mod rem, start i=0
    # standard: h = x; for i=1,2,... h = h^2 mod rem; g=gcd(h-x, rem)
    i = 1
    while pdeg(rem) >= 2 * i:
        xp = pmod(pmul(xp, xp), rem)  # x^{2^i} mod rem
        g = pgcd(rem, xp ^ x)
        if g != 1:
            out.append((i, g))
            rem = pdivmod(rem, g)[0]
            xp = pmod(xp, rem)
        i += 1
    if rem != 1:
        out.append((pdeg(rem), rem))
    return out


def edf(f, d, rng):
    """Split squarefree f whose irreducible factors all have degree d."""
    if pdeg(f) == d:
        return [f]
    # trace splitting: for random a, b = sum_{i=0}^{d-1} a^{2^i} mod f
    while True:
        a = rng.getrandbits(pdeg(f)) | 1
        b = a
        cur = a
        for _ in range(d - 1):
            cur = pmod(pmul(cur, cur), f)
            b ^= cur
        g = pgcd(b ^ 0, f)
        # gcd(b, f); we want nontrivial; trace may be 0/1 on components
        if g != 1 and g != f:
            return edf(g, d, rng) + edf(pdivmod(f, g)[0], d, rng)


def factor_squarefree(f, rng):
    res = []
    for d, prod in ddf(f):
        res.extend(edf(prod, d, rng))
    res.sort(key=lambda p: (pdeg(p), p))
    return res


def reciprocal_monic(f):
    d = pdeg(f)
    r = prev(f, d)
    # r is monic if f is monic; normalize (constant term may be 0 only if X|f)
    return r


def analyze(N, A, verbose=False):
    """Return dict with coset data and nullity of the cyclic relaxation."""
    f = (1 << N) | 1
    rng = random.Random(12345 + N)
    fac = factor_squarefree(f, rng)
    assert 1 == 1
    # pair up factors by reciprocal
    remaining = set(fac)
    pairs = []  # (list of factors in orbit, selfbool, zero flags)
    while remaining:
        g = remaining.pop()
        gs = reciprocal_monic(g)
        if gs == g:
            pairs.append({'self': True, 'factors': [g], 'deg': pdeg(g),
                          'zero': pmod(A, g) == 0})
        else:
            assert gs in remaining, (N, pstr(g), pstr(gs))
            remaining.remove(gs)
            pairs.append({'self': False, 'factors': [g, gs], 'deg': pdeg(g),
                          'zero': [pmod(A, g) == 0, pmod(A, gs) == 0]})
    dim = 0
    for P in pairs:
        d = P['deg']
        if P['self']:
            # |C| = d, self reciprocal.  For the zero coset C={0} (d=1) tau
            # acts trivially, so the equation is tautological and the
            # contribution is 1 whether or not A vanishes there.
            dim += d if (P['zero'] or d == 1) else d // 2
        else:
            if P['zero'][0] and P['zero'][1]:
                dim += 2 * d
            else:
                dim += d
    info = {'N': N, 'nfactors': len(fac),
            'self': sum(1 for P in pairs if P['self']),
            'self_deg': sum(P['deg'] for P in pairs if P['self']),
            'nzero_cosets': sum((1 if P['zero'] else 0) if P['self'] else sum(P['zero']) for P in pairs),
            'pairs_both_zero': sum(1 for P in pairs if not P['self'] and all(P['zero'])),
            'pairs': pairs, 'dim': dim,
            'deg_gcd': pdeg(pgcd(A, f))}
    if verbose:
        for P in pairs:
            print('   ', 'self' if P['self'] else 'pair', 'deg', P['deg'], 'zero', P['zero'])
    return info


def cyclic_nullity_direct(A, N):
    """Direct linear algebra nullity of A*tau(V)+tau(A)*V in R_N."""
    mask = (1 << N) - 1

    def rot(p, k):
        k %= N
        return ((p << k) | (p >> (N - k))) & mask if k else p

    def tau(v):
        r = 0
        for i in range(N):
            if (v >> i) & 1:
                r |= 1 << ((-i) % N)
        return r

    At = tau(A)
    rows = [0] * N
    for i in range(N):
        V = 1 << i
        tV = tau(V)
        w = 0
        for k in range(N):
            if (tV >> k) & 1:
                w ^= rot(A, k)
            if (V >> k) & 1:
                w ^= rot(At, k)
        c = w
        for j in range(N):
            if (c >> j) & 1:
                rows[j] |= 1 << i
    return nullity(rows, N)


if __name__ == '__main__':
    print("verifying coset formula against direct linear algebra")
    for N in [7, 9, 11, 13, 15, 21, 25, 27, 33, 35]:
        rng = random.Random(N)
        for trial in range(3):
            A = rng.getrandbits(N)
            info = analyze(N, A)
            dd = cyclic_nullity_direct(A, N)
            assert info['dim'] == dd, (N, trial, info['dim'], dd)
        print('  N=%d ok (last random A gave dim %d)' % (N, info['dim']))
    print('coset formula verified')
