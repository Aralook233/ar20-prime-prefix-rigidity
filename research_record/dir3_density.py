"""Direction 3: internal forced-zero recurrences vs symmetric-G variables.

For each m, each admissible valuation t>0 of a palindromic G of degree <= h,
we impose only the forced zeros of E=A0*G that lie in
  [t, t+k] union [D-t-k, D-t],  k=h-2t.
There are exactly two triangular recurrences (low, top) for every offset
j in 1..k-1 whose shifted prime q0+2j is composite (top at j is the mirror
of low at k-j).  We additionally impose the symmetry g_j=g_{k-j} of the
normalized palindrome tilde G=X^{-t}G.  Gaussian elimination over F2 tells
whether these *internal* forced zeros already rule out / determine G.

usage: python dir3_density.py MMAX [MSTART]
"""
import sys, time
from collections import Counter


def primes_upto(n):
    s = bytearray(b'\x01') * (n + 1)
    s[0:2] = b'\x00\x00'
    i = 2
    while i * i <= n:
        if s[i]:
            s[i*i:n+1:i] = b'\x00' * (((n - i*i) // i) + 1)
        i += 1
    return [i for i in range(n+1) if s[i]]


def isprime_small(n, ps):
    # all n arising are <= 300000
    return n in pset


def deg(a):
    return a.bit_length() - 1


def revbits(a, D):
    return int(bin(a)[2:].zfill(D + 1)[::-1], 2)


def gcdp(a, b):
    while b:
        db = b.bit_length() - 1
        while a and a.bit_length() - 1 >= db:
            a ^= b << (a.bit_length() - 1 - db)
        a, b = b, a
    return a


def solve_rank(rows, nvar):
    """rows: ints, low nvar bits coefficients, bit nvar RHS.
    returns (inconsistent, rank)."""
    mask = (1 << nvar) - 1
    basis = {}
    for row in rows:
        while True:
            c = row & mask
            if c == 0:
                if (row >> nvar) & 1:
                    return True, len(basis)
                break
            p = c.bit_length() - 1
            if p in basis:
                row ^= basis[p]
            else:
                basis[p] = row
                break
    return False, len(basis)


def recurrence_rows(coeffs, offs, k, nvar):
    """Rows for (C * tildeG)_m = 0, m in offs (1 <= m <= k).

    coeffs[0..k], coeffs[0]=1.  g_0=g_k=1; variables are g_1..g_{k-1}.
    """
    rows = []
    for m in offs:
        row = 0
        for l in range(1, min(m, k - 1) + 1):
            if coeffs[m - l]:
                row ^= 1 << (l - 1)
        rhs = coeffs[m]
        if m == k:
            rhs ^= 1  # coefficient of g_k=1 is coeffs[0]=1
        if rhs:
            row ^= 1 << nvar
        rows.append(row)
    return rows


PRIMES = primes_upto(250000)
ps = [p for p in PRIMES if p >= 3]
pset = set(PRIMES)

if __name__ == '__main__':
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    mstart = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    # build A for mstart-1
    A = 0
    for p in ps[:mstart - 2]:
        A |= 1 << ((p - 3) // 2)
    t0 = time.time()
    stats = Counter()
    eqstats = Counter()
    exceptions = []
    m3only = []
    maxnull = []
    in_cases = 0
    for m in range(mstart, mmax + 1):
        P = ps[m - 2]
        A |= 1 << ((P - 3) // 2)
        D = (P - 3) // 2
        Ar = revbits(A, D)
        H = gcdp(A, Ar)
        h = H.bit_length() - 1
        Hbits = [(H >> i) & 1 for i in range(h + 1)]
        # first coefficients of A0=A/H and A0.reverse=A.reverse/H
        # (H is palindromic, H_0=1)
        def series_low(src_get, n):
            v = [0] * (n + 1)
            v[0] = 1
            for j in range(1, n + 1):
                x = src_get(j)
                for i in range(1, min(j, h) + 1):
                    if Hbits[i] and v[j - i]:
                        x ^= 1
                v[j] = x
            return v
        a = series_low(lambda j: (A >> j) & 1, h)
        b = series_low(lambda j: (A >> (D - j)) & 1, h)
        for t in range(1, h // 2 + 1):
            # endpoints q0=2t+3 and Q=P-2t must both be prime
            if not ((A >> t) & 1) or not ((A >> (D - t)) & 1):
                continue
            in_cases += 1
            k = h - 2 * t
            q0 = 2 * t + 3
            Q = P - 2 * t
            # low pattern q0+2j and top pattern Q-2j, both j=0..k
            c = [(A >> (t + j)) & 1 for j in range(k + 1)]
            d = [(A >> (D - t - j)) & 1 for j in range(k + 1)]
            assert c[0] == 1 and d[0] == 1
            offsL = [j for j in range(1, k + 1) if c[j] == 0]
            offsD = [j for j in range(1, k + 1) if d[j] == 0]
            nvar = k - 1
            rows = []
            if k == 0:
                # tilde G = 1: one forced candidate G = X^t, no internal equations
                inc, rank, nullity = False, 0, 0
            else:
                rows += recurrence_rows(a, offsL, k, nvar)
                rows += recurrence_rows(b, offsD, k, nvar)
                for j in range(1, (k - 1) // 2 + 1):
                    # g_j = g_{k-j}
                    rows.append((1 << (j - 1)) ^ (1 << (k - j - 1)))
                inc, rank = solve_rank(rows, nvar)
                nullity = None if inc else nvar - rank
            f = sum(1 for j in range(1, k) if c[j] and d[j])
            zL = sum(1 for j in range(1, k) if not c[j])
            zD = sum(1 for j in range(1, k) if not d[j])
            s = (k - 1) - f
            stats[(inc, nullity)] += 1
            eqstats[('internal_solution' if not inc else 'inconsistent')] += 1
            if not inc:
                if nullity != 0 or True:
                    exceptions.append((m, h, t, k, P, q0, Q, f, zL, zD,
                                       len(offsL), len(offsD), nullity))
                if nullity > 0:
                    maxnull.append((m, h, t, k, nullity, f, zL, zD))
            # mod-3-only internal system
            if k == 0:
                m3only.append((m, h, t, k, 1, 0, 0))
            else:
                r3 = q0 % 3
                rQ = (-Q) % 3
                off3 = [j for j in range(1, k + 1) if j % 3 == r3]
                top3 = [j for j in range(1, k + 1) if j % 3 == rQ]
                rows3 = (recurrence_rows(a, off3, k, nvar)
                         + recurrence_rows(b, top3, k, nvar))
                for j in range(1, (k - 1) // 2 + 1):
                    rows3.append((1 << (j - 1)) ^ (1 << (k - j - 1)))
                inc3, rank3 = solve_rank(rows3, nvar)
                nul3 = None if inc3 else nvar - rank3
                if not inc3 and nul3 > 0:
                    m3only.append((m, h, t, k, nul3, len(off3), len(top3)))
        if m % 500 == 0:
            print('progress', m, 'h', h,
                  'internal-consistent', sum(v for (i, n), v in stats.items() if not i),
                  'total', sum(stats.values()), 'time', round(time.time() - t0, 1), flush=True)
    print('range', mstart, mmax, 'admissible-t cases', in_cases)
    print('stats (inconsistent,nullity):', dict(stats))
    print('new h max context; time', round(time.time() - t0, 1))
    print('internal consistent cases (first 50):')
    for x in exceptions[:50]:
        print('  ', x)
    print('total internal consistent', len(exceptions))
    print('internal nullity>0 cases (first 50):', maxnull[:50], 'count', len(maxnull))
    print('mod3-only internal nullity>0 cases count', len(m3only), 'first', m3only[:30])
    print('ALL INTERNAL CONSISTENT CASES:')
    for x in exceptions:
        print('  ', x)
