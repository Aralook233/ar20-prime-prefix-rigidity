"""Direction 2: linear-system/constraint-counting experiment for GoldBach AR20.

For A = primePoly m over F2, H = gcd(A, A.reverse), h = deg H, A0 = A/H,
and a candidate valuation t (1 <= t <= h//2) with endpoints in support(A),
describe every h-symmetric G with val(G)=t and deg(G)=h-t by its free
coefficients x_s = G.coeff s, t < s <= h//2 (G.coeff t = 1 is fixed).

For every exponent e with A.coeff e = 0 we impose (A0*G).coeff e = 0.
This is an affine F2 linear system in the x_s.  We compute rank / consistency.
"""
import sys
import sympy as sp

def deg(a):
    return a.bit_length() - 1

def star(a, D):
    # reverse the D+1 bits
    r = 0
    for i in range(D + 1):
        if (a >> i) & 1:
            r |= 1 << (D - i)
    return r

def mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return r

def gcdp(a, b):
    while b:
        db = deg(b)
        while a and deg(a) >= db:
            a ^= b << (deg(a) - db)
        a, b = b, a
    return a

def divp(a, b):
    q = 0
    db = deg(b)
    while a and deg(a) >= db:
        s = deg(a) - db
        q ^= 1 << s
        a ^= b << s
    assert a == 0, "not divisible"
    return q

def get_A(m, primes):
    # primes = primes >= 3 in increasing order; exponents (p-3)//2 for first m-1
    A = 0
    for p in primes[:m - 1]:
        A |= 1 << ((p - 3) // 2)
    return A

def build_rows(A, A0, D, h, t, emax=None):
    """Return list of (mask, rhs) for zero-coefficient exponents e in [t, D-t]
    (optionally only e <= emax); variables are x_s, s=t+1..h//2.
    Equation: sum mask_s x_s = rhs  (in F2)."""
    nvars = h // 2 - t
    if nvars < 0:
        return None, None
    def var_of(s):
        # returns (mask, const) representation of G.coeff s
        if s < t or s > h - t:
            return 0, 0
        if s > h // 2:
            s = h - s
        if s == t:
            return 0, 1
        # t < s <= h//2
        return 1 << (s - (t + 1)), 0
    rows = []
    if emax is None:
        emax = D - t
    dA0 = D - h
    for e in range(max(t, 0), min(D - t, emax) + 1):
        if (A >> e) & 1:
            continue
        mask = 0
        cst = 0
        # E.coeff e = sum_i a_i G.coeff (e-i), i=0..min(e,dA0)
        for i in range(0, min(e, dA0) + 1):
            if (A0 >> i) & 1:
                m_, c_ = var_of(e - i)
                mask ^= m_
                cst ^= c_
        rows.append((mask, cst))
    return rows, nvars

def solve(nvars, rows):
    """Gaussian elimination on (mask, rhs).  Returns (inconsistent, rank)."""
    piv = {}
    rank = 0
    for mask, rhs in rows:
        m, r = mask, rhs
        while m:
            # pivot = highest bit
            p = m.bit_length() - 1
            if p in piv:
                pm, pr = piv[p]
                m ^= pm
                r ^= pr
            else:
                piv[p] = (m, r)
                rank += 1
                break
        else:
            if r:
                return True, rank
    return False, rank

def analyze(m, primes):
    A = get_A(m, primes)
    D = deg(A)
    H = gcdp(A, star(A, D))
    h = deg(H)
    A0 = divp(A, H)
    out = []
    for t in range(1, h // 2 + 1):
        # E has valuation t and degree D-t, so both endpoints must be in supp A
        if not ((A >> t) & 1 and (A >> (D - t)) & 1):
            continue
        rows, nvars = build_rows(A, A0, D, h, t)
        inc, rank = solve(nvars, rows)
        out.append((t, nvars, len(rows), rank, inc))
    return dict(m=m, D=D, h=h, Dg=D - h, A=A, A0=A0, H=H, cases=out)


if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    ps = list(sp.primerange(3, 20000))
    nc = 0
    nincons = 0
    maxrank_over = -10**9
    for m in range(lo, hi + 1):
        r = analyze(m, ps)
        if r["cases"]:
            print("m=%d D=%d h=%d" % (m, r["D"], r["h"]), end="  ")
            for (t, nvars, nrows, rank, inc) in r["cases"]:
                print("t=%d nvar=%d nrow=%d rank=%d %s;" % (t, nvars, nrows, rank, "INCONS" if inc else "CONS"), end=" ")
                nc += 1
                nincons += 1 if inc else 0
                maxrank_over = max(maxrank_over, rank - nvars)
            print()
    print("summary: cases", nc, "inconsistent", nincons, "max(rank-nvar)", maxrank_over)
