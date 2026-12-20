"""GF(2) utilities for AR20 low-window experiments (dir12).

a_n = 1 iff 2n+3 is prime (infinite prime-indicator).
For a palindromic monic H of even degree h: A0 = A/H (formal power series),
G is symmetric about h (g_i = g_{h-i}), E = A0*G.
W(H) = least N such that equations E_n = 0 for all n <= N with a_n = 0
force G in {0, H}  (kernel dimension = 1).
"""
import math

_isp_cache = {}

def prime_table(M):
    """isprime on [0,M]"""
    key = M
    if key in _isp_cache:
        return _isp_cache[key]
    s = bytearray(b'\x01') * (M + 1)
    s[0] = 0
    if M >= 1:
        s[1] = 0
    i = 2
    while i * i <= M:
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
        i += 1
    _isp_cache[key] = s
    return s

def a_seq(N):
    """a[0..N]."""
    s = prime_table(2 * N + 5)
    return [1 if s[2*n + 3] else 0 for n in range(N + 1)]

def bits(x):
    """list of set bit positions"""
    out = []
    while x:
        lb = x & -x
        out.append(lb.bit_length() - 1)
        x ^= lb
    return out

def parity(x):
    return x.bit_count() & 1

def quotient_rows(h, H, N, a):
    """Return rows[ n ] = bitmask over variables x_0..x_m (m=h//2) for E_n,
    for n=0..N.  A0 = A/H mod X^{N+1}."""
    m = h // 2
    a0 = [0] * (N + 1)
    Hbits = bits(H)
    for n in range(N + 1):
        s = a[n]
        for i in Hbits:
            if 1 <= i <= n:
                s ^= a0[n - i]
        a0[n] = s
    rows = [0] * (N + 1)
    for n in range(N + 1):
        r = 0
        lo = max(0, n - (N))  # not needed
        for i in range(0, min(h, n) + 1):
            j = i if i <= h - i else h - i
            if a0[n - i] & 1:
                r ^= 1 << j
        rows[n] = r
    return rows

def rank_of(rows):
    basis = {}
    rk = 0
    for x in rows:
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                basis[p] = x
                rk += 1
                break
    return rk

def all_H(h):
    """yield H = 1 | x^h | symmetric middle bits; count 2^(h/2)."""
    m = h // 2
    for mask in range(1 << m):
        H = 1 | (1 << h)
        for i in range(1, m + 1):
            if (mask >> (i - 1)) & 1:
                H |= 1 << i
                H |= 1 << (h - i)
        yield H

def W_of(h, H, a, Nmax=None, stop_early=None):
    """least N with rank = h/2 (kernel dim 1); None if never up to Nmax."""
    m = h // 2
    if Nmax is None:
        Nmax = max(60, 2*h)
    rows = quotient_rows(h, H, Nmax, a)
    basis = {}
    rk = 0
    for n in range(Nmax + 1):
        if a[n] == 0:
            x = rows[n]
            while x:
                p = x.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    rk += 1
                    break
            if rk == m:
                return n
    return None
