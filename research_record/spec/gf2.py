"""GF(2) polynomial and linear algebra utilities (integers as bit masks).

Polynomials: bit i is the coefficient of X^i.
"""
from functools import reduce


def pdeg(p):
    return p.bit_length() - 1


def pmul(p, q):
    r = 0
    while q:
        if q & 1:
            r ^= p
        q >>= 1
        p <<= 1
    return r


def pmod(a, b):
    db = pdeg(b)
    while a and pdeg(a) >= db:
        a ^= b << (pdeg(a) - db)
    return a


def pdivmod(a, b):
    q = 0
    db = pdeg(b)
    while a and pdeg(a) >= db:
        s = pdeg(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def ppowmod(base, e, mod):
    r = 1
    base = pmod(base, mod)
    while e:
        if e & 1:
            r = pmod(pmul(r, base), mod)
        base = pmod(pmul(base, base), mod)
        e >>= 1
    return r


def prev(p, D):
    """Reciprocal x^D p(x^-1) of a polynomial of degree <= D."""
    r = 0
    for i in range(pdeg(p) + 1 if p else -1, -1, -1):
        if (p >> i) & 1:
            r |= 1 << (D - i)
    return r


def pstr(p, var='X'):
    if p == 0:
        return '0'
    out = []
    for i in range(pdeg(p), -1, -1):
        if (p >> i) & 1:
            if i == 0:
                out.append('1')
            elif i == 1:
                out.append(var)
            else:
                out.append('%s^%d' % (var, i))
    return '+'.join(out)


def gauss_basis(rows):
    """Reduced row echelon basis (as ints) of a list of bit-vectors."""
    piv = {}
    for r in rows:
        while r:
            j = r.bit_length() - 1
            if j in piv:
                r ^= piv[j]
            else:
                piv[j] = r
                break
    # fully reduce
    for j in sorted(piv, reverse=True):
        r = piv[j]
        for k in list(piv):
            if k != j and ((piv[k] >> j) & 1):
                piv[k] ^= r
    return piv


def rank(rows):
    return len(gauss_basis(rows))


def nullspace_basis(rows, ncols):
    """Basis of {v in F2^ncols : rows . v = 0}, rows as int bit masks."""
    piv = gauss_basis(rows)
    free = [j for j in range(ncols) if j not in piv]
    basis = []
    for f in free:
        v = 1 << f
        for j, r in piv.items():
            if (r >> f) & 1:
                v |= 1 << j
        basis.append(v)
    return basis


def nullity(rows, ncols):
    return ncols - rank(rows)


# ---------------- primes and the AR20 data ----------------

def primes_upto_count(m):
    """First m primes p_1=2,...,p_m."""
    out = []
    n = 2
    while len(out) < m:
        ok = True
        d = 2
        while d * d <= n:
            if n % d == 0:
                ok = False
                break
            d += 1
        if ok:
            out.append(n)
        n += 1
    return out


def S_of_m(m):
    ps = primes_upto_count(m)
    return [((p - 3) // 2) for p in ps[1:]]


def poly_from_set(S, D=None):
    if D is None:
        D = max(S)
    a = 0
    for s in S:
        a |= 1 << s
    return a


def matrix_M(S):
    """Return (D, rows) where rows are bit masks over the columns S (indexed
    0..n-1), for k=1..D.  Row k has bit i set iff a_{p-k}+a_{p+k}=1 for
    p=S[i]."""
    Sset = set(S)
    D = max(S)
    rows = []
    for k in range(1, D + 1):
        r = 0
        for i, p in enumerate(S):
            v = ((p - k in Sset) and True or False) ^ ((p + k in Sset) and True or False)
            if v:
                r |= 1 << i
        rows.append(r)
    return D, rows


def kernel_span_is_one(S, rows=None):
    """True iff ker(M) == span{all-ones vector}."""
    n = len(S)
    if rows is None:
        _, rows = matrix_M(S)
    nb = nullspace_basis(rows, n)
    return len(nb) == 1 and nb[0] == (1 << n) - 1, nb
