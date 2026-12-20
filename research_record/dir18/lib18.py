"""dir18 helpers: GF(2) polynomial arithmetic on ints, prime sets, P tests."""
from gf2 import prime_list, S_of_m, rank_rows

def polymul(a, b):
    r = 0
    while b:
        lb = b & -b
        i = lb.bit_length() - 1
        r ^= a << i
        b ^= lb
    return r

def polydivmod(a, b):
    q = 0
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        s = a.bit_length() - 1 - db
        q ^= 1 << s
        a ^= b << s
    return q, a

def polygcd(a, b):
    while b:
        a, b = b, polydivmod(a, b)[1]
    return a

def polyrev(a, D):
    """x^D a(1/x), assuming deg<=D, as int bitmask."""
    r = 0
    for i in range(D + 1):
        if (a >> i) & 1:
            r |= 1 << (D - i)
    return r

def A_of_S(S):
    a = 0
    for s in S:
        a |= 1 << s
    return a

def P_holds(S, t, D=None):
    """P(S,t): rows d_k, 1<=k<=D, t-k not in S, span even-weight subspace.
    returns (ok, rank, n)."""
    n = len(S)
    if D is None:
        D = max(S)
    Ss = set(S)
    pos = {q: i for i, q in enumerate(S)}
    rows = []
    for k in range(1, D + 1):
        if t - k in Ss:
            continue
        r = 0
        for i, p in enumerate(S):
            v = 0
            if p - k in pos:
                v ^= 1
            if p + k in pos:
                v ^= 1
            if v:
                r |= 1 << i
        rows.append(r)
    rk = rank_rows(rows)
    return (rk == n - 1), rk, n
