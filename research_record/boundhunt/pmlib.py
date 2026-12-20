# Exact F2 utilities for the actual shifted-prime prefixes S_m and Pcond.
# Pure integer bitmasks; no external libraries.  Python 3.12.
from math import isqrt


def sieve(N):
    """Return primes <= N."""
    s = bytearray(b'\x01') * (N + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, isqrt(N) + 1):
        if s[i]:
            s[i * i::i] = b'\x00' * (((N - i * i) // i) + 1)
    return [i for i in range(N + 1) if s[i]]


def build_prefixes(mmax, nmax=None):
    """Return (PR, D, t, S) for m=0..mmax.
    S[m] = sorted {(p_i-3)/2 : i=2..m} (so |S[m]|=m-1 for m>=1),
    D[m] = max S[m] for m>=2, t[m] = D[m+1].
    """
    # need p_{mmax+1}; use generous bound
    if nmax is None:
        import math
        nmax = max(100, int((mmax + 10) * (math.log(mmax + 10) + math.log(max(2, math.log(mmax + 10)))) * 1.3) + 100)
    PR = sieve(nmax)
    assert len(PR) >= mmax + 1, (len(PR), mmax + 1)
    S = [[]]
    for m in range(1, mmax + 1):
        S.append([(PR[i] - 3) // 2 for i in range(1, m)])
    D = [(-1 if m < 2 else S[m][-1]) for m in range(mmax + 1)]
    t = [(D[m + 1] if m + 1 <= mmax else (PR[m] - 3) // 2) for m in range(mmax + 1)]
    return PR, D, t, S


def rows_all(S):
    """rows[k] = bitmask of d_k^S for k=0..D (rows[0]=0)."""
    n = len(S)
    D = S[-1] if n else 0
    rows = [0] * (D + 1)
    for i in range(n):
        si = S[i]
        for j in range(i + 1, n):
            k = S[j] - si
            rows[k] ^= (1 << i) | (1 << j)
    return rows


def rank_rows(rows):
    """GF(2) rank of a list of integer bitmasks (highest-pivot elimination)."""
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


def rref_null(rows, n):
    """Return a basis (list of bitmasks length n) of the nullspace of rows."""
    rr = [r for r in rows if r]
    piv = []
    row = 0
    for col in range(n):
        idx = None
        for i in range(row, len(rr)):
            if (rr[i] >> col) & 1:
                idx = i
                break
        if idx is None:
            continue
        rr[row], rr[idx] = rr[idx], rr[row]
        for i in range(len(rr)):
            if i != row and ((rr[i] >> col) & 1):
                rr[i] ^= rr[row]
        piv.append(col)
        row += 1
        if row == len(rr):
            break
    pset = set(piv)
    basis = []
    for f in range(n):
        if f in pset:
            continue
        v = 1 << f
        for r, c in zip(rr, piv):
            if (r >> f) & 1:
                v |= 1 << c
        basis.append(v)
    return basis


def norm_witnesses(rows, n):
    """All nonzero normalized (w(0)=0; coordinate index 0 is smallest S element 0)
    nullspace vectors of the given rows.  Enumerates the projectivized kernel:
    every nullspace line has exactly one representative with bit 0 = 0."""
    bas = rref_null(rows, n)
    # put basis in row echelon? Simply enumerate all combinations, then normalize w(0)=0.
    # Since 0 is (for every S_m) in S and index 0, a vector with coordinate 0 = 0
    # is already normalized.  Enumerating all 2^d combos may duplicate? No: unique.
    full = (1 << n) - 1
    out = []
    # find a basis vector with bit0=1 if any.  Enumerate combinations of others.
    if not bas:
        return out
    # Build a basis of {v in nullspace: v_0=0} (dimension d or d-1).
    zero_basis = [v for v in bas if (v & 1) == 0]
    if len(zero_basis) == len(bas):
        k = len(bas)
        for mask in range(1, 1 << k):
            v = 0
            for j in range(k):
                if (mask >> j) & 1:
                    v ^= zero_basis[j]
            if v:
                out.append(v)
    else:
        # exactly one basis vector with bit0=1 (after echelon basis independent):
        # Actually could be several; reduce: pick first u with bit0=1, for each other
        # vector v with bit0=1 replace v ^= u; now all but u have bit0=0.
        u = next(v for v in bas if v & 1)
        zb = [v ^ u if (v & 1) else v for v in bas if v is not u]
        k = len(zb)
        for mask in range(1 << k):
            v = 0
            for j in range(k):
                if (mask >> j) & 1:
                    v ^= zb[j]
            if v:
                out.append(v)
    return out


def T_of_w(rows, w, D):
    """Sorted list of k in [1,D] with <w,d_k>=1."""
    return [k for k in range(1, D + 1) if ((rows[k] & w).bit_count() & 1)]


def Bset(S, t):
    D = S[-1]
    Sset = set(S)
    return [k for k in range(1, D + 1) if (t - k) not in Sset]


def Eset(S, t):
    D = S[-1]
    Sset = set(S)
    return [k for k in range(1, D + 1) if (t - k) in Sset]
