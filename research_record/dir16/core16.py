"""Core F2 utilities for AR20 dir16: witness / rank certificate mining.

Conventions (same as dir12/core.py):
  a_n = 1 iff 2n+3 prime (infinite prime-indicator).
  h = 2m even, H palindromic monic of degree h.
  A0 = A / H mod X^{N+1}.
  G symmetric about h: g_i = g_{h-i}.  Independent variables
     x_0=(g_0=g_h), x_1=(g_1=g_{h-1}), ..., x_{m-1}=(g_{m-1}=g_{m+1}), x_m=g_m.
  row[n] = bitmask over x_0..x_m in E_n = [X^n] A0*G.
  Z(h,N) = { n <= N : a_n = 0 }.
  W(H) = least N with rank {row[n] : n in Z, n<=N} = m = h/2.
"""
import math

_isp_cache = {}

def prime_table(M):
    if M in _isp_cache:
        return _isp_cache[M]
    s = bytearray(b'\x01') * (M + 1)
    if M >= 0:
        s[0] = 0
    if M >= 1:
        s[1] = 0
    i = 2
    while i * i <= M:
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
        i += 1
    _isp_cache[M] = s
    return s

def a_seq(N):
    s = prime_table(2 * N + 5)
    return [1 if s[2*n + 3] else 0 for n in range(N + 1)]

def bits(x):
    out = []
    while x:
        lb = x & -x
        out.append(lb.bit_length() - 1)
        x ^= lb
    return out

def all_H(h):
    """Yield H = 1 | x^h | symmetric middle bits; 2^(h/2) values."""
    m = h // 2
    for mask in range(1 << m):
        H = 1 | (1 << h)
        for i in range(1, m + 1):
            if (mask >> (i - 1)) & 1:
                H |= 1 << i
                H |= 1 << (h - i)
        yield H

def H_from_mask(h, mask):
    m = h // 2
    H = 1 | (1 << h)
    for i in range(1, m + 1):
        if (mask >> (i - 1)) & 1:
            H |= 1 << i
            if i != h - i:
                H |= 1 << (h - i)
    return H

def rows_for(h, H, N, a):
    """rows[n] = bitmask over variables x_0..x_m for E_n.  a must cover 0..N."""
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

def rank_with_info(rows):
    """Greedy in the given row order; return rank, pivot rows (indices in rows list),
    pivot columns."""
    basis = {}
    pivot_cols = []
    pivot_rows = []
    for idx, x in enumerate(rows):
        y = x
        while y:
            p = y.bit_length() - 1
            if p in basis:
                y ^= basis[p]
            else:
                basis[p] = y
                pivot_cols.append(p)
                pivot_rows.append(idx)
                break
    return len(pivot_cols), pivot_rows, pivot_cols

def rank_on_index(rows, idx):
    basis = {}
    rk = 0
    for i in idx:
        x = rows[i]
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                basis[p] = x
                rk += 1
                break
    return rk

def W_of(h, H, a, Nmax=None):
    m = h // 2
    if Nmax is None:
        Nmax = max(60, 2*h)
    rows = rows_for(h, H, Nmax, a)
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

def H_fold(h, H):
    """kernel vector (folded H coefficients): x_j = H_j (j<m) and x_m = H_m.
    Since H is palindromic, basis coefficient of e_j is H_j."""
    m = h // 2
    return [((H >> j) & 1) for j in range(m + 1)]
