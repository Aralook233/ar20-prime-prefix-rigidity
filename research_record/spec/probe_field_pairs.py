"""Test the lead's concrete candidate: N = 2^t - 1, work in F_{2^t}^*.

For t with N > 2D, F_v = 0 is equivalent to
    A(a) V(a^-1) = A(a^-1) V(a)      for all a in F_{2^t}^*.
Inversion has the single fixed point a=1, so the other (N-1)/2 pairs each
give one F_{2^t}-equation = t F2-linear equations.

We build the F2-linear system on the n coordinates v_p (p in S), compute its
rank, and compare with nullity(M).  Also collect zero statistics of A.
"""
import sys

sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\spec")
from gf2 import *


def irr_poly(t):
    """A (not necessarily primitive) irreducible polynomial of degree t."""
    if t == 1:
        return 0b11
    for cand in range((1 << t) + 1, (1 << (t + 1)), 2):
        # candidate monic degree t; test irreducibility: gcd(x^{2^i}-x, cand)=1 for i<=t/2
        x = 2
        xp = x
        ok = True
        for i in range(1, t // 2 + 1):
            xp = pmod(pmul(xp, xp), cand)
            if pgcd(cand, xp ^ x) != 1:
                ok = False
                break
        if ok:
            x2t = xp
            # need x^{2^t} == x mod cand
            for _ in range(t // 2 + 1, t + 1):
                x2t = pmod(pmul(x2t, x2t), cand)
            if x2t == x:
                return cand
    raise RuntimeError('no irreducible degree %d' % t)


class GF:
    def __init__(self, t):
        self.t = t
        self.irr = irr_poly(t)
        self.q = 1 << t
        self.mask = self.q - 1

    def mul(self, a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & self.q:
                a ^= self.irr
        return r & self.mask

    def pw(self, a, e):
        r = 1
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def inv(self, a):
        return self.pw(a, self.q - 2)


def field_data(t, S):
    F = GF(t)
    N = (1 << t) - 1
    # powers a^p for p in S, for each a
    # A(a)=sum_{p in S} a^p ; A(a^-1)=A(inv a)
    pairs = []
    invs = [0] * (F.q)
    for a in range(1, F.q):
        invs[a] = F.inv(a)
    for a in range(1, F.q):
        if a > invs[a]:
            continue
        if a == invs[a]:
            continue
        pairs.append((a, invs[a]))
    zeros = []
    for a in range(1, F.q):
        val = 0
        for p in S:
            val ^= F.pw(a, p)
        if val == 0:
            zeros.append(a)
    return F, N, pairs, zeros


def system_rows(t, S):
    """F2 rows of the scalarized equations (each F_{2^t} equation -> t rows)."""
    F, N, pairs, zeros = field_data(t, S)
    n = len(S)
    rows = []
    # precompute powers a^p for each a
    ap = {}
    for a in range(1, F.q):
        arr = [1] * (max(S) + 1)
        for p in range(1, max(S) + 1):
            arr[p] = F.mul(arr[p - 1], a)
        ap[a] = arr
    for (a, b) in pairs:
        Aa = 0
        Ab = 0
        for p in S:
            Aa ^= ap[a][p]
            Ab ^= ap[b][p]
        # coeff of v_p is Aa * b^p + Ab * a^p  (in F_{2^t})
        coeffs = []
        for p in S:
            coeffs.append(F.mul(Aa, ap[b][p]) ^ F.mul(Ab, ap[a][p]))
        for bit in range(t):
            r = 0
            for i, c in enumerate(coeffs):
                if (c >> bit) & 1:
                    r |= 1 << i
            rows.append(r)
    return F, N, pairs, zeros, rows


if __name__ == '__main__':
    print(" m   n   D  nullM | t_min  N=2^t-1  #pairs  F2rank  nullity(pairs) | #zeros(A in F*)  #bothzero pairs")
    for m in range(8, 23):
        S = S_of_m(m)
        n = len(S)
        D = max(S)
        A = poly_from_set(S)
        _, rowsM = matrix_M(S)
        nm = nullity(rowsM, n)
        t = 1
        while (1 << t) - 1 <= 2 * D:
            t += 1
        F, N, pairs, zeros, rows = system_rows(t, S)
        rk = rank(rows)
        zset = set(zeros)
        both = sum(1 for (a, b) in pairs if a in zset and b in zset)
        print("%2d %3d %3d %5d | %5d %8d %7d %7d %13d | %14d %16d" % (
            m, n, D, nm, t, N, len(pairs), rk, n - rk, len(zeros), both))
