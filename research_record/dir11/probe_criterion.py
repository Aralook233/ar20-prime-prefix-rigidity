"""Verify the exact coefficient criterion in folded variables.

For P(y), Q(y) we use the symmetric Laurent coefficients
  p_j=[X^j]P(X+X^-1), q_j=[X^j]Q(X+X^-1).
The reciprocal coefficients r_j=[X^j]Q/P are the *one-sided* formal-power-
series coefficients of G/H: r_j=0 for j<0.  Rational symmetry R(1/X)=R(X)
relates the expansion at infinity to the expansion at zero; it does NOT
make the Taylor coefficients at zero two-sided symmetric.
"""
from folded_core import *


def multinomial_odd(n, k):
    # C(n,k) mod 2 (Lucas)
    return (k & ~n) == 0


def y_to_laurent(P):
    """Return dict j -> coefficient of X^j in P(X+X^-1)."""
    d = deg(P)
    out = {}
    for l in range(d + 1):
        if not ((P >> l) & 1):
            continue
        for k in range(l + 1):
            if multinomial_odd(l, k):
                j = 2 * k - l
                out[j] = out.get(j, 0) ^ 1
    return {j: v for j, v in out.items() if v}


def y_to_ordinary_center(P, m):
    """X^m P(X+X^-1), as an ordinary polynomial."""
    out = {}
    for j, v in y_to_laurent(P).items():
        out[j + m] = out.get(j + m, 0) ^ v
    r = 0
    for j, v in out.items():
        if v:
            assert j >= 0
            r |= 1 << j
    return r


def invert_series(H, N):
    """Coefficients u_0..u_N of 1/H in F2[[X]] (H.coeff0=1)."""
    u = [0] * (N + 1)
    assert H & 1
    u[0] = 1
    dh = deg(H)
    for n in range(1, N + 1):
        s = 0
        for i in range(1, min(n, dh) + 1):
            s ^= ((H >> i) & 1) * u[n - i]
        u[n] = s
    return u


def quotient_coeffs(G, H, N):
    """Coefficients r_0..r_N of G/H (G=0 permitted)."""
    u = invert_series(H, N)
    r = [0] * (N + 1)
    dg = deg(G)
    for n in range(N + 1):
        s = 0
        for i in range(0, min(n, dg) + 1):
            s ^= ((G >> i) & 1) * u[n - i]
        r[n] = s
    return r


def check_pair(h, H, G, N):
    m = h // 2
    M = N + m
    P = fold_pal(H, h)
    Q = fold_pal(G, h)
    p = y_to_laurent(P)
    q = y_to_laurent(Q)
    # Convert back and use the ordinary quotient; then check the folded
    # Laurent convolution identity P*R=Q at every coefficient between -N
    # and N.
    Gc = y_to_ordinary_center(Q, m)
    Hc = y_to_ordinary_center(P, m)
    assert Gc == G and Hc == H
    rpos = quotient_coeffs(G, H, M)

    def rr(j):
        return rpos[j] if 0 <= j <= M else 0

    mismatches = []
    for j in range(-N, N + 1):
        s = 0
        for a, va in p.items():
            k = j - a
            if abs(k) > M:
                continue
            s ^= va * rr(k)
        if s != q.get(j, 0):
            mismatches.append((j, s, q.get(j, 0)))
    # e_n = [X^n] A R.  The symmetric Laurent character of R means
    # coefficient n only uses r_{n-i}=r_{|n-i|} for i<=n (n-i>=0).
    A = prime_prefix(N)
    e_direct = pmul(A, G)
    invH = 0
    for i, v in enumerate(invert_series(H, N)):
        if v:
            invH |= 1 << i
    e_direct = pmul(e_direct, invH) & ((1 << (N + 1)) - 1)
    emismatch = []
    for n in range(N + 1):
        s = 0
        for i in range(n + 1):
            if (A >> i) & 1:
                s ^= rpos[n - i]
        if s != ((e_direct >> n) & 1):
            emismatch.append((n, s, (e_direct >> n) & 1))
    print("h", h, "H", hex(H), "G", hex(G), "N", N,
          "fold convolution mismatches", len(mismatches),
          "e convolution mismatches", len(emismatch))
    if mismatches:
        print(" first convolution mismatch", mismatches[:5])
    if emismatch:
        print(" first e mismatch", emismatch[:5])
    return P, Q, p, q, rpos


if __name__ == "__main__":
    for h, H, G in [
        (22, 0x405d01, 0x2a9caa),
        (22, 0x527f25, 0x3988ce),
        (28, 0x1169b2d1, 0xaf9f3ea),
        # the known exceptional primePoly8 pair
        (2, 0x7, 0x2),
    ]:
        check_pair(h, H, G, 2 * h + 4)
