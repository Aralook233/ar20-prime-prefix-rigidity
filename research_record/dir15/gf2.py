"""GF(2) bitmask utilities for AR20 dir15."""
import math

def primes_upto(N):
    sieve = bytearray(b'\x01') * (N + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(N**0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [i for i in range(N + 1) if sieve[i]]

_PR = None

def prime_list(N=400000):
    global _PR
    if _PR is None or _PR[-1] < N:
        _PR = primes_upto(max(N, 400000))
    return _PR

def S_of_m(m):
    """S_m = {(p_i-3)/2 : i=2..m}, the shifted exponent set, |S|=m-1."""
    pr = prime_list()
    return [(pr[i] - 3)//2 for i in range(1, m)]

def rank_rows(rows):
    """rows: list of ints (bitmasks). returns rank over F2."""
    basis = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in basis:
                r ^= basis[p]
            else:
                basis[p] = r
                break
    return len(basis)

def nullspace(rows, ncols):
    """Return basis of nullspace {v in F2^ncols : <v,r>=0} for all rows.
    rows are ints; dot product is parity(popcount(r & v))."""
    # RREF style: build basis of rowspace with pivots; then null vectors.
    basis = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in basis:
                r ^= basis[p]
            else:
                basis[p] = r
                break
    piv = sorted(basis, reverse=True)
    # backward reduce so each pivot row has no other pivot columns
    for i, p in enumerate(piv):
        for q in piv[i+1:]:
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

def rows_of_S(S, D):
    """M rows d_k for k=1..D as bitmasks over index positions 0..len(S)-1."""
    n = len(S)
    pos = {q: i for i, q in enumerate(S)}
    rows = []
    for k in range(1, D + 1):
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
    return rows
