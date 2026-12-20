"""cegis/ar20core.py -- independent AR20 core (shifted exponents, B-rows, Pcond).

Written from the Lean definitions in ar20_archive (Ar20Endpoint.lean,
Ar20Dir15Block.lean):

  shiftedExponents m = { (p_i - 3)/2 : i = 1..m-1 }   (p_1=3, p_2=5, ...)
  stepPoint m        = (p_m - 3)/2                       (the next exponent)
  topPoint m         = (p_{m-1} - 3)/2 = sup S_m
  Bset S t           = { k in [1, sup S] : t - k  notin S }
  drow S k p         = [p+k in S] + [p-k in S]  (mod 2)
  Pcond S t D        <=>  every supported w orthogonal to all
                          d_k, k in Bset, is constant
                     <=>  rank{d_k : k in Bset} = |S| - 1  (when 0 in S)
  Pm m               = Pcond S_m (stepPoint m) (topPoint m)

No project imports; primes from a private sieve.
"""
from __future__ import annotations

import math

QS = (3, 5, 7, 11)
RQ = {3: 0, 5: 1, 7: 2, 11: 4}

# ---------------------------------------------------------------- primes

_PRIMES = []          # list of primes, 2,3,5,...
_PRIMES_MAX = 1
_PRIMES_SET = set()


def _extend_primes(limit):
    """Extend the private prime list so that it covers all primes <= limit."""
    global _PRIMES, _PRIMES_MAX, _PRIMES_SET
    if limit <= _PRIMES_MAX:
        return
    N = max(limit, 1000, int(_PRIMES_MAX * 1.5) + 100)
    s = bytearray(b"\x01") * (N + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = b"\x00" * (((N - i * i) // i) + 1)
    _PRIMES = [i for i in range(N + 1) if s[i]]
    _PRIMES_MAX = N
    _PRIMES_SET = set(_PRIMES)


def nth_prime(k):
    """0-indexed k-th prime (p_0 = 2, p_1 = 3)."""
    assert k >= 0
    _extend_primes(64)
    while k >= len(_PRIMES):
        _extend_primes(int(_PRIMES_MAX * 1.6) + 100)
    return _PRIMES[k]


def is_prime(x):
    if x < 2:
        return False
    if x > _PRIMES_MAX:
        _extend_primes(x)
    return x in _PRIMES_SET


def shifted_exponents(m):
    """S_m: m-1 elements (0 included)."""
    assert m >= 1
    out = []
    k = 1
    while len(out) < m - 1:
        out.append((nth_prime(k) - 3) // 2)
        k += 1
    return out


def step_point(m):
    """(p_m - 3)/2 with 0-indexed p_m; for m>=1 this is the exponent added."""
    return (nth_prime(m) - 3) // 2


def top_point(m):
    return (nth_prime(m - 1) - 3) // 2


# ---------------------------------------------------------------- allowed

def allowed(x):
    return all(not (x > RQ[q] and x % q == RQ[q]) for q in QS)


def admissible(t):
    return all(not (t > RQ[q] and t % q == RQ[q]) for q in QS)


# ---------------------------------------------------------------- rows

def rows_all(S, D=None):
    """rows[k] = bitmask (over indices of S) of d_k = e_{p-k}+e_{p+k}; k=1..D."""
    if D is None:
        D = max(S)
    n = len(S)
    pos = {p: i for i, p in enumerate(S)}
    rows = [0] * (D + 1)
    for i in range(n):
        pi = S[i]
        for j in range(i + 1, n):
            k = S[j] - pi
            if k <= D:
                rows[k] ^= (1 << i) | (1 << j)
    return rows


def rank_rows(rows):
    basis = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            b = basis.get(p)
            if b is None:
                basis[p] = r
                break
            r ^= b
    return len(basis)


def nullspace(rows, ncols):
    basis = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            b = basis.get(p)
            if b is None:
                basis[p] = r
                break
            r ^= b
    piv = sorted(basis, reverse=True)
    for i, p in enumerate(piv):
        for q in piv[i + 1:]:
            if (basis[q] >> p) & 1:
                basis[q] ^= basis[p]
    free = [j for j in range(ncols) if j not in basis]
    out = []
    for f in free:
        v = 1 << f
        for p in piv:
            if (basis[p] >> f) & 1:
                v |= 1 << p
        out.append(v)
    return out


def bset(S, t):
    """k in [1, sup S] with t-k not in S."""
    D = max(S)
    Ss = set(S)
    return [k for k in range(1, D + 1) if (t - k) not in Ss]


def fstar_set(S, t):
    """F* rows: k<t-D or t-k in a forbidden residue class (above r_q)."""
    D = max(S)
    g = t - D
    out = []
    for k in range(1, D + 1):
        if k < g:
            out.append(k)
            continue
        y = t - k
        if any(y > RQ[q] and y % q == RQ[q] for q in QS):
            out.append(k)
    return out


def pcond_info(S, t, rows=None):
    """Return dict with rank of the B-rows, target, |B|, deficiency."""
    D = max(S)
    n = len(S)
    if rows is None:
        rows = rows_all(S, D)
    K = bset(S, t)
    r = rank_rows([rows[k] for k in K])
    return {"n": n, "D": D, "t": t, "g": t - D, "Bsize": len(K),
            "rank": r, "target": n - 1, "deficiency": n - 1 - r,
            "pass": r == n - 1}


def is_shifted_prefix(S):
    """True iff S equals the shifted-prime-exponent set with max S."""
    D = max(S)
    return sorted(S) == sorted((q - 3) // 2 for q in _all_primes_upto(2 * D + 3))


def _all_primes_upto(L):
    _extend_primes(max(L, 100))
    return [q for q in _PRIMES if q <= L]
