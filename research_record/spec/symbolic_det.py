"""Generic symbolic determinant over F2[a_0,...,a_D] of the D x D core
C_D[k,p] = a_{p-k} + a_{p+k}  (1 <= k,p <= D), with a_j = 0 outside 0..D.

Polynomials are dicts: exponent tuple -> coefficient (always 1 mod 2).
"""
import sys
from itertools import permutations


def pmul(p, q):
    r = {}
    for e, _ in p.items():
        for f, _ in q.items():
            g = tuple(a + b for a, b in zip(e, f))
            r[g] = r.get(g, 0) ^ 1
    return {e: v for e, v in r.items() if v}


def padd(p, q):
    r = dict(p)
    for e, v in q.items():
        r[e] = r.get(e, 0) ^ v
    return {e: v for e, v in r.items() if v}


def var(i, D):
    e = [0] * (D + 1)
    e[i] = 1
    return {tuple(e): 1}


ZERO = {}


def entry(k, p, D):
    r = ZERO
    if 0 <= p - k <= D:
        r = padd(r, var(p - k, D))
    if 0 <= p + k <= D:
        r = padd(r, var(p + k, D))
    return r


def pstr(poly, D):
    names = ['a%d' % i for i in range(D + 1)]
    terms = []
    for e in sorted(poly, key=lambda e: (-sum(e), e)):
        t = []
        for i, x in enumerate(e):
            if x == 1:
                t.append(names[i])
            elif x > 1:
                t.append('%s^%d' % (names[i], x))
        terms.append('*'.join(t) if t else '1')
    return ' + '.join(terms) if terms else '0'


for D in range(2, 6):
    det = {}
    for perm in permutations(range(1, D + 1)):
        prod = {(0,) * (D + 1): 1}
        for k in range(1, D + 1):
            prod = pmul(prod, entry(k, perm[k - 1], D))
            if not prod:
                break
        det = padd(det, prod)
    print("D=%d : #monomials=%d" % (D, len(det)))
    print("  det C_D =", pstr(det, D))
