"""Tools for the AR20 target-completeness monotonicity attack.

Exact GF(2) linear algebra on Python ints.  Row k of B(S,t) is the vector
r_k(p) = [p+k in S] + [p-k in S]  (p in S), k = index; it is the sum of
e_p + e_{p+k} over all pairs in S at distance k.  The B rows are those
1 <= k <= D = max S with t-k not in S.
"""
import sys

Q = (3, 5, 7, 11)
RQ = {q: (q - 3) // 2 for q in Q}


def sieve(N):
    s = bytearray(b'\1') * (N + 1)
    if N >= 0:
        s[0] = 0
    if N >= 1:
        s[1] = 0
    i = 2
    while i * i <= N:
        if s[i]:
            s[i * i::i] = b'\0' * (((N - i * i) // i) + 1)
        i += 1
    return s


def allowed(x):
    if x < 0:
        return False
    for q in Q:
        r = RQ[q]
        if r < x and x % q == r:
            return False
    return True


def trueprime(x, P):
    """x is a 'true prime exponent': 2x+3 is prime."""
    return bool(P[2 * x + 3])


def rowdict(S):
    """dict d -> bitmask of row r_d^{(S)} (indexed by position in sorted S)."""
    n = len(S)
    rows = {}
    for i in range(n):
        si = S[i]
        bi = 1 << i
        for j in range(i + 1, n):
            d = S[j] - si
            rows[d] = rows.get(d, 0) ^ bi ^ (1 << j)
    return rows


def rank_rows(rows):
    b = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in b:
                r ^= b[p]
            else:
                b[p] = r
                break
    return len(b)


def rankB(S, t, D=None, rows=None, ret_rows=False):
    """rank of B(S,t) rows (k in [1,D], t-k not in S), D defaults to max S."""
    if D is None:
        D = S[-1]
    if rows is None:
        rows = rowdict(S)
    SS = set(S)
    rb = [rows.get(k, 0) for k in range(1, D + 1) if (t - k) not in SS]
    r = rank_rows(rb)
    if ret_rows:
        return r, rb
    return r


def pcond(S, t, D=None, rows=None):
    if D is None:
        D = S[-1]
    return rankB(S, t, D, rows) == len(S) - 1


def allowed_list(t):
    return [x for x in range(t) if allowed(x)]


def A_t(t):
    return [x for x in range(t) if allowed(x)]


def B_t(t, P):
    return [x for x in range(t) if P[2 * x + 3]]
