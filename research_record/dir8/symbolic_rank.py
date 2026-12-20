"""Symbolic rank-drop ideal for the low-window lemma, over F2.

For even h = 2d: H is a palindromic monic polynomial of degree h with free
coefficients h_1..h_d; G ranges over h-symmetric polys with free coefficients
g_0..g_d.  C = A/H mod X^{N+1} is a power series in F2[h_1..h_d][[X]].

M(H) is the (#zero positions) x (d+1) matrix with M[n,t] = coefficient of g_t
in [X^n] C*G.  The kernel always contains H (as vector g_0..g_d).  Bad H are
those with ker M strictly bigger than span{H}: rank M <= d-1.
"""
import sys, time
import sympy as sp
from sympy import symbols, Poly, GF, groebner, factor_list

def aval(n):
    return 1 if sp.isprime(2*n+3) else 0

def build_system(h, N, verbose=True):
    assert h % 2 == 0
    d = h//2
    hs = symbols('h1:'+str(d+1))  # h1..hd
    hs = list(hs)
    a = [aval(n) for n in range(N+1)]
    # C = A/H, H = 1 + sum_{i=1}^{d-1} h_i (X^i+X^{h-i}) + h_d X^d + X^h
    # coefficient vector of H:
    Hcoef = [0]*(h+1)
    Hcoef[0] = 1; Hcoef[h] = 1
    for i in range(1, d):
        Hcoef[i] = hs[i-1]
        Hcoef[h-i] = hs[i-1]
    Hcoef[d] = hs[d-1]
    # C_n recursion: C_n = a_n + sum_{i=1..min(h,n)} Hcoef_i C_{n-i}
    C = []
    for n in range(N+1):
        e = sp.Integer(a[n])
        for i in range(1, min(h, n)+1):
            if Hcoef[i] != 0:
                e = e + Hcoef[i]*C[n-i]
        # reduce mod 2
        C.append(sp.Poly(e, *hs, domain=GF(2)).as_expr())
    # M rows for zero positions
    rows = []
    for n in range(N+1):
        if a[n] == 0:
            row = []
            for t in range(d+1):
                # g_t multiplies X^t and X^{h-t} (same if t=d)
                v = sp.Integer(0)
                if n-t >= 0:
                    v += C[n-t]
                if h-t != t and n-(h-t) >= 0:
                    v += C[n-(h-t)]
                v = sp.Poly(v, *hs, domain=GF(2)).as_expr()
                row.append(v)
            rows.append(row)
    return hs, rows, a

def minors(rows, k, hs):
    """all k x k minors of matrix given as list of rows (expressions)"""
    import itertools
    out = []
    R = len(rows)
    if R < k:
        return out
    for ri in itertools.combinations(range(R), k):
        for ci in itertools.combinations(range(len(rows[0])), k):
            mat = sp.Matrix([[rows[r][c] for c in ci] for r in ri])
            det = sp.Poly(mat.det(method='berkowitz'), *hs, domain=GF(2)).as_expr()
            if det != 0:
                out.append((ri, ci, det))
    return out

if __name__ == '__main__':
    h = int(sys.argv[1]); N = int(sys.argv[2])
    d = h//2
    t0 = time.time()
    hs, rows, a = build_system(h, N)
    print('built', h, N, 'rows', len(rows), 'time', time.time()-t0, flush=True)
    k = d  # d x d minors (bad iff all vanish): M has d+1 columns
    ms = minors(rows, k, hs)
    print('num minors', len(ms), flush=True)
    gens = [m[2] for m in ms]
    if not gens:
        print('NO MINORS: rank always < d')
    else:
        t0 = time.time()
        G = groebner(gens, *hs, order='grevlex', domain=GF(2))
        print('groebner time', time.time()-t0, 'basis len', len(G.exprs), flush=True)
        print('GB =', G.exprs[:20], flush=True)
