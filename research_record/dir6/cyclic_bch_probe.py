"""Probe the cyclic-code/BCH view of AR20 direction 6.

For each small actual m:
  H = gcd(A, reverse A), h = deg H, T = ord_H(x), Q=(1+x^T)/H.
  For odd T (squarefree x^T-1), identify exponents k for which zeta^k
  (zeta primitive T-th root) is a root of Q.  Report the longest run of
  consecutive such exponents, i.e. delta = 1 + BCH consecutive-zero count.
  Also enumerate proper symmetric G (deg G<h), compute R=GQ and its weight.
"""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir4")
from gf2_util import *
from math import gcd as igcd


def prime_factors(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def pow_mod_x(e, r, f):
    """x^e mod f, f monic deg r."""
    res = 1
    base = 2
    while e:
        if e & 1:
            res = mod(mul(res, base), f)
        base = mod(mul(base, base), f)
        e >>= 1
    return res


def is_irreducible(f, r):
    # Rabin: x^(2^r)=x and gcd(x^(2^(r/p))-x, f)=1 for each prime p|r.
    if r == 1:
        return f in (2, 3)
    x = 2
    xp = x
    for i in range(1, r + 1):
        xp = mod(mul(xp, xp), f)
        if i == r:
            if xp != x:
                return False
        # for prime divisors handled separately below
    for q in prime_factors(r):
        xp2 = x
        for _ in range(r // q):
            xp2 = mod(mul(xp2, xp2), f)
        if gcd(xp2 ^ x, f) != 1:
            return False
    return True


def find_primitive_poly(r):
    """Return a primitive polynomial of degree r over F2 (integer bitmask)."""
    if r == 1:
        return 3  # x+1; x is not primitive in F2*, special-case GF(2)
    N = (1 << r) - 1
    fac = prime_factors(N)
    for low in range(1, 1 << r, 2):  # constant term 1, monic added
        f = (1 << r) | low
        if f.bit_count() % 2 == 0:  # f(1)=0 -> reducible
            continue
        if not is_irreducible(f, r):
            continue
        ok = True
        for q in fac:
            if pow_mod_x(N // q, r, f) == 1:
                ok = False
                break
        if ok:
            return f
    raise RuntimeError(("no primitive poly", r))


class GF2Field:
    def __init__(self, r):
        self.r = r
        if r == 1:
            self.f = None
            return
        self.f = find_primitive_poly(r)
        self.N = (1 << r) - 1
        self.gen = 2  # x is primitive by construction

    def mul(self, a, b):
        if self.r == 1:
            return a & b & 1
        return mod(mul(a, b), self.f)

    def power(self, a, e):
        if self.r == 1:
            return 1 if e >= 0 else None
        return pow_mod_x(e, self.r, self.f) if a == 2 else None

    def eval_poly(self, poly, x):
        # Horner; poly has bits coefficient vector
        if poly == 0:
            return 0
        d = deg(poly)
        y = 0
        for i in range(d, -1, -1):
            y = self.mul(y, x)
            if (poly >> i) & 1:
                y ^= 1
        return y


def field_for_T(T):
    # odd T; r = ord_T(2)
    r = 1
    while True:
        if T % 1 == 0 and pow(2, r, T) == 1:
            break
        r += 1
    F = GF2Field(r)
    zeta = F.power(2, F.N // T)
    return F, zeta


def h_root_exponents(H, T):
    """For odd T: set of k in [0,T) with zeta^k root of H."""
    F, zeta = field_for_T(T)
    z = F.power(2, F.N // T)  # zeta
    cur = 1
    roots = set()
    for k in range(T):
        if F.eval_poly(H, cur) == 0:
            roots.add(k)
        cur = F.mul(cur, z)
    return roots


def simple_root_exponents(poly, T0):
    """Root exponents among T0-th roots (T0 odd), for arbitrary poly.

    T0==1 means the only root is 1.
    """
    if T0 == 1:
        return {0} if weight(poly) % 2 == 0 else set()
    F, zeta = field_for_T(T0)
    z = F.power(2, F.N // T0)
    cur = 1
    roots = set()
    for k in range(T0):
        if F.eval_poly(poly, cur) == 0:
            roots.add(k)
        cur = F.mul(cur, z)
    return roots


def bch_delta_from_Q_roots(qexp, T):
    """Longest cyclic run of consecutive exponents in qexp; returns run+1."""
    S = set(qexp)
    if len(S) == T:
        return T + 1, T
    # find longest run cyclically, avoiding double count >T
    best = 0
    for s in S:
        if (s - 1) % T in S:
            continue
        l = 0
        x = s
        while x in S and l < T:
            l += 1
            x = (x + 1) % T
        best = max(best, l)
    return best + 1, best


def proper_G_list(h):
    # deg G<h, reflect_h G=G: g_i=g_{h-i}; g_0=g_h=0.
    # independent i=1..h-1, quotient by i~h-i.
    inds = []
    for i in range(1, h):
        if i < h - i:
            inds.append(i)
        elif i == h - i:
            inds.append(i)
    out = []
    for mask in range(1 << len(inds)):
        G = 0
        for j, i in enumerate(inds):
            if (mask >> j) & 1:
                G ^= 1 << i
                if i != h - i:
                    G ^= 1 << (h - i)
        out.append(G)
    return out


def main():
    ps_all = prime_list(260)
    ms = list(range(10, 81)) + [90,100,110,120,140,160,180,200,240]
    for m in ms:
        ps = ps_all[1:m]
        A = A_for_primes(ps)
        p = ps[-1]
        L = (p - 3) // 2
        Ar = reverse_n(A, L + 1)
        H = gcd(A, Ar)
        h = deg(H)
        if h <= 1 or h > 12:
            continue
        try:
            T = order_x(H)
        except Exception:
            continue
        if T is None or T > 80:
            continue
        A0 = div_exact(A,H)
        Q = div_exact((1 << T) ^ 1, H)  # 1+x^T in F2; note 1<<T ^1
        assert deg(Q) == T - h
        if T % 2 == 1:
            rootsH = h_root_exponents(H, T)
            rootsQ = [k for k in range(T) if k not in rootsH]
            extra = f"#rootsH={len(rootsH)} rootsH={sorted(rootsH)}"
            T0 = T
        else:
            T0 = T
            while T0 % 2 == 0:
                T0 //= 2
            rootsQ = sorted(simple_root_exponents(Q, T0))
            extra = f"T0={T0} #simpleRootsQ={len(rootsQ)} rootsQ={rootsQ}"
        delta, run = bch_delta_from_Q_roots(rootsQ, T0)
        # When the run is the entire odd-length cycle, the simple-root BCH
        # Vandermonde proof does not apply; mark it.
        delta_valid = (run < T0)
        Gl = proper_G_list(h)
        wts = []
        for G in Gl:
            if G == 0:
                continue
            R = mul(G, Q)
            assert deg(R) < T
            wts.append(weight(R))
        print(f"m={m} h={h} T={T} {extra} "
              f"runQ={run} delta={delta} delta_valid={delta_valid} #properG={len(Gl)-1} "
              f"minwt={min(wts) if wts else None} maxwt={max(wts) if wts else None}")


if __name__ == '__main__':
    main()
