"""Search for two A of the same degree D with identical root-of-unity spectrum
(gcd(A, x^n-1) for every n that can be the order of a root of a degree-D
F2 polynomial, i.e. every n with ord_n(2) <= D) but different nullity(M).

For such n, every root of x^n-1 lies in F_{2^D}, so ord_n(2)<=D; and a
degree-D polynomial can only have roots of unity whose order satisfies this.
"""
import sys
from collections import defaultdict

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *


def divisors(n):
    out = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
        d += 1
    return out


def orders_set(D):
    S = set()
    for k in range(1, D + 1):
        for n in divisors((1 << k) - 1):
            S.add(n)
    return sorted(x for x in S if x >= 1)


def root_sig(A, D, orders):
    # gcd(A, x^n-1) = gcd(A, x^n + 1) ; x^n+1 mod A via ppowmod
    out = []
    for n in orders:
        xm = ppowmod(2, n, A) ^ 1
        out.append(pstr(pgcd(A, xm)))
    return tuple(out)


def nullity_of_A(A, D):
    S = [i for i in range(D + 1) if (A >> i) & 1]
    _, rows = matrix_M(S)
    return nullity(rows, len(S))


for D in [8, 9, 10, 11]:
    orders = orders_set(D)
    print('D=%d: %d candidate root-of-unity orders, max %d' % (D, len(orders), max(orders)))
    groups = defaultdict(list)
    for rest in range(1 << (D - 1)):
        A = (1 << D) | 1 | (rest << 1)
        sig = root_sig(A, D, orders)
        nm = nullity_of_A(A, D)
        groups[sig].append((nm, A))
    hit = 0
    for sig, lst in groups.items():
        nms = sorted(set(x[0] for x in lst))
        if len(nms) >= 2:
            ex = {}
            for nm, A in lst:
                ex.setdefault(nm, A)
            print('  same FULL root-of-unity spectrum, nullities=%s' % (nms,))
            for nm, A in sorted(ex.items()):
                print('    nullity=%d  A=%s  support=%s' % (
                    nm, pstr(A), [i for i in range(D + 1) if (A >> i) & 1]))
            hit += 1
            if hit >= 2:
                break
    print('D=%d done: %d differing groups shown of %d' % (D, hit, len(groups)))
