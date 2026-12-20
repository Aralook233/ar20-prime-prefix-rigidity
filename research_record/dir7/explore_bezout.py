"""Direction 7: Bezout / resultant exploration for AR20.

All polynomials are represented as Python integers whose n-th bit is the
coefficient of X^n.  Arithmetic is over F_2.
"""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir4")
from gf2_util import (deg, mul, mod, divmod_poly, div_exact, gcd,
                      reverse_n, bits, prime_list, A_for_primes)


def weight(f):
    return bin(f).count("1")


def xgcd(a, b):
    """Return (g, s, t) with s*a + t*b = g, g monic for GF(2)."""
    r0, r1 = a, b
    s0, s1 = 1, 0
    t0, t1 = 0, 1
    while r1:
        q, r = divmod_poly(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, s0 ^ mul(q, s1)
        t0, t1 = t1, t0 ^ mul(q, t1)
    return r0, s0, t0


def euclid_chain(a, b):
    """Euclidean/subresultant chain (a_0=a,a_1=b,a_2,...), monic."""
    out = [a]
    if b:
        out.append(b)
    while b:
        _, r = divmod_poly(a, b)
        if r:
            out.append(r)
        a, b = b, r
    return out


def reflect_at(f, n):
    """reverse polynomial in degree exactly n (possibly with leading zeros)."""
    return reverse_n(f, n + 1)


def actual(m, ps_all):
    ps = ps_all[1:m]
    A = A_for_primes(ps)
    L = deg(A)
    Ar = reverse_n(A, L + 1)
    H = gcd(A, Ar)
    h = deg(H)
    A0 = div_exact(A, H)
    D = deg(A0)
    B = reverse_n(A0, D + 1)
    return ps, A, L, H, h, A0, D, B


def mask_support(f, S, n=None):
    """Keep only coefficients in exponent set S (for n-bit result)."""
    out = 0
    for s in S:
        if (f >> s) & 1:
            out |= 1 << s
    return out


def main():
    ps_all = prime_list(160)
    print("m p L h D | degU degV wtU wtV | ordX(H) | first Euclid remainder degrees/weights")
    rows = []
    for m in list(range(10, 31)) + [32, 35, 40, 45, 50, 60, 70, 80, 100, 120, 140]:
        ps, A, L, H, h, A0, D, B = actual(m, ps_all)
        g, U, V = xgcd(A0, B)
        assert g == 1
        assert (mul(U, A0) ^ mul(V, B)) == 1
        # canonical degrees < D?
        assert deg(U) < D and deg(V) < D
        ch = euclid_chain(A0, B)
        rem_info = [(deg(x), weight(x)) for x in ch]
        T = None
        if h <= 12:
            # multiplicative order of X mod H
            cur = 1
            for tt in range(1, (1 << h) + 1):
                cur = mod(cur << 1, H)
                if cur == 1:
                    T = tt
                    break
        rows.append((m, L, h, D, U, V, H, A0, B, A, ch, T))
        print("m=%3d p=%4d L=%3d h=%2d D=%3d | degU=%2d degV=%2d wtU=%2d wtV=%2d | T=%s | %s"
              % (m, ps[-1], L, h, D, deg(U), deg(V), weight(U), weight(V), T,
                 rem_info[:8]))
        # Test the canonical Bezout pair's symmetries/endpoint values.
        if m <= 30:
            u_vals = (U & 1, (U >> D) & 1, V & 1, (V >> D) & 1)
            parity = (weight(U) & 1, weight(V) & 1)
            print("    low/high bits U0,UD,V0,VD=%s  wt parity=%s  U==revV? %s  V==revU? %s"
                  % (u_vals, parity, U == reflect_at(V, D), V == reflect_at(U, D)))

    return rows


if __name__ == "__main__":
    main()
