"""Search for a SINGLE d x d minor of M(H) that is nonzero for every F2-point H.

If one exists, it is a certificate that rank M(H) = d for all H in F2^d
(over F2 no field extension needed).  Also reports, for each H, whether the
Boolean ideal of all minors is unit (it must be, by exhaustive checks).
"""
import sys, itertools, time
from math import comb

def aval(n):
    from sympy import isprime
    return 1 if isprime(2*n+3) else 0

def M_numeric(h, N, Hmask):
    d = h//2
    a = [aval(n) for n in range(N+1)]
    hc = [0]*(h+1)
    hc[0] = 1; hc[h] = 1
    for i in range(1, d):
        if (Hmask>>(i-1))&1:
            hc[i] = 1; hc[h-i] = 1
    if (Hmask>>(d-1))&1: hc[d] = 1
    C = [0]*(N+1)
    for n in range(N+1):
        s = a[n]
        for i in range(1, min(h,n)+1):
            if hc[i]: s ^= C[n-i]
        C[n] = s
    rows = []
    for n in range(N+1):
        if a[n] == 0:
            row = []
            for t in range(d+1):
                v = C[n-t] if n-t >= 0 else 0
                if h-t != t and n-(h-t) >= 0: v ^= C[n-(h-t)]
                row.append(v)
            rows.append(row)
    return rows

def rank(rows, ncol):
    basis = [0]*ncol
    r = 0
    for row in rows:
        x = 0
        for j,v in enumerate(row):
            if v: x |= 1<<j
        while x:
            p = x.bit_length()-1
            if basis[p]: x ^= basis[p]
            else:
                basis[p] = x; r += 1; break
    return r

def bitmask_row(row):
    x = 0
    for j,v in enumerate(row):
        if v: x |= 1<<j
    return x

def det_parity(cols_rows):
    # cols_rows: list of d row-masks each with d bits selected; return determinant over F2
    # simple Gaussian
    rs = list(cols_rows)
    d = len(rs)
    r = 0
    for c in range(d):
        piv = None
        for i in range(r,d):
            if (rs[i]>>c)&1:
                piv = i; break
        if piv is None: return 0
        rs[r],rs[piv] = rs[piv],rs[r]
        for i in range(d):
            if i != r and ((rs[i]>>c)&1): rs[i] ^= rs[r]
        r += 1
    return 1

if __name__ == '__main__':
    h = int(sys.argv[1]); N = int(sys.argv[2])
    d = h//2
    pts = list(range(1<<d))
    t0 = time.time()
    Ms = {H: M_numeric(h,N,H) for H in pts}
    print('built matrices for', len(pts), 'H; rows', len(Ms[0]), 'time', time.time()-t0, flush=True)
    # check all H have rank d (i.e. kernel dim 1)
    rk = {H: rank(Ms[H], d+1) for H in pts}
    print('rank distribution', {r: sum(1 for H in pts if rk[H]==r) for r in set(rk.values())}, flush=True)
    R = len(Ms[0])
    # enumerate column d-subsets and row d-subsets; for each row subset compute per-H determinant
    hits = []
    nsub = 0
    for rows_sel in itertools.combinations(range(R), d):
        # compute for each H the linear forms (rows restricted) -> det as function of cols
        for cols in itertools.combinations(range(d+1), d):
            ok = True
            for H in pts:
                mat = [bitmask_row([Ms[H][r][c] for c in cols]) for r in rows_sel]
                if det_parity(mat) == 0:
                    ok = False; break
            nsub += 1
            if ok:
                hits.append((rows_sel, cols))
                print('SINGLE MINOR NONZERO EVERYWHERE:', rows_sel, cols, flush=True)
    print('checked', nsub, 'minors; hits', len(hits), 'time', time.time()-t0, flush=True)
