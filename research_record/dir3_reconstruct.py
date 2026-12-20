"""Reconstruct the unique internal-forced-zero candidate for each consistent
(m,t) found by dir3_density.py, then locate its first support violation.

usage: python dir3_reconstruct.py MMAX [MSTART]
"""
import sys, time
from collections import Counter
import dir3_density as DD


def solve_unique(rows, nvar):
    """Return (inconsistent, solution bitset for x_1..x_nvar) when rank=nvar."""
    mask = (1 << nvar) - 1
    basis = {}
    for row in rows:
        while True:
            c = row & mask
            if c == 0:
                if (row >> nvar) & 1:
                    return True, None
                break
            p = c.bit_length() - 1
            if p in basis:
                row ^= basis[p]
            else:
                basis[p] = row
                break
    if len(basis) != nvar:
        return False, None
    x = 0
    for p in range(nvar):
        row = basis[p]
        rhs = (row >> nvar) & 1
        # pivot coefficient at p is 1; lower bits give already known vars
        lower = row & ((1 << p) - 1)
        val = rhs ^ (bin(lower & x).count('1') & 1)
        if val:
            x |= 1 << p
    return False, x


if __name__ == '__main__':
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    mstart = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    A = 0
    for p in DD.ps[:mstart - 2]:
        A |= 1 << ((p - 3) // 2)
    t0 = time.time()
    cons = 0
    incs = 0
    stats = Counter()
    fails = Counter()
    rowsout = []
    for m in range(mstart, mmax + 1):
        P = DD.ps[m - 2]
        A |= 1 << ((P - 3) // 2)
        D = (P - 3) // 2
        H = DD.gcdp(A, DD.revbits(A, D))
        h = H.bit_length() - 1
        Hbits = [(H >> i) & 1 for i in range(h + 1)]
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
            if not ((A >> t) & 1) or not ((A >> (D - t)) & 1):
                continue
            k = h - 2 * t
            q0 = 2 * t + 3
            Q = P - 2 * t
            c = [(A >> (t + j)) & 1 for j in range(k + 1)]
            d = [(A >> (D - t - j)) & 1 for j in range(k + 1)]
            if k == 0:
                gs = [1]
                inc = False
            else:
                nvar = k - 1
                offsL = [j for j in range(1, k + 1) if c[j] == 0]
                offsD = [j for j in range(1, k + 1) if d[j] == 0]
                rows = DD.recurrence_rows(a, offsL, k, nvar)
                rows += DD.recurrence_rows(b, offsD, k, nvar)
                for j in range(1, (k - 1) // 2 + 1):
                    rows.append((1 << (j - 1)) ^ (1 << (k - j - 1)))
                inc, x = solve_unique(rows, nvar)
                if inc:
                    incs += 1
                    continue
                if x is None:
                    cons += 1
                    stats['consistent_with_free_vars'] += 1
                    continue
                gs = [1] + [((x >> (j - 1)) & 1) for j in range(1, k)] + [1]
            cons += 1
            # build G
            G = 0
            for j, bit in enumerate(gs):
                if bit:
                    G |= 1 << (t + j)
            # E = A0 G = (A G)/H, compute sequentially from H E = A G.
            AG = 0
            bb = G
            while bb:
                lb = bb & -bb
                sh = lb.bit_length() - 1
                AG ^= A << sh
                bb ^= lb
            E = 0
            first = None
            n = 0
            # E has degree D-t, but scan only until first violation
            while n <= D - t:
                bit = (AG >> n) & 1
                # convolution with H coefficients 1..h
                for i in range(1, min(n, h) + 1):
                    if Hbits[i] and ((E >> (n - i)) & 1):
                        bit ^= 1
                if bit:
                    E |= 1 << n
                    if not ((A >> n) & 1):
                        first = n
                        break
                n += 1
            t0loc = t
            top = D - t
            lowend = t + k
            topstart = D - t - k
            inside = (t <= first <= lowend) or (topstart <= first <= top)
            reg = 'inside' if inside else ('gap' if lowend < first < topstart else
                  ('low_inner' if first < t else 'high_outer'))
            # for k=0 lowend=t, topstart=D-t
            if first is None:
                reg = 'NO_VIOLATION'
            fails[(reg)] += 1
            stats[('first_region', reg)] += 1
            if first is not None:
                stats[('first_mult3', first % 3 == 0)] += 1
            rowsout.append((m, h, t, k, P, first, reg, (first - t if first is not None else None),
                            (D - t - first if first is not None else None), bin(G).count('1')))
        if m % 500 == 0:
            print('progress', m, 'consistent', cons, 'inconsistent', incs,
                  'time', round(time.time() - t0, 1), flush=True)
    print('range', mstart, mmax, 'consistent', cons, 'inconsistent', incs)
    print('stats', dict(stats))
    print('first-failure region counts', dict(fails))
    print('all consistent candidates:')
    for x in rowsout:
        print('  ', x)
