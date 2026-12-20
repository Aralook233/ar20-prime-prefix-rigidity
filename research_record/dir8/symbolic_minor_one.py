"""Symbolically compute one chosen minor of M(H) over GF(2)[h1..hd], factor it."""
import sys, time
import sympy as sp
from sympy import symbols, Poly, GF, factor_list
from symbolic_rank import build_system, aval

if __name__ == '__main__':
    h = int(sys.argv[1]); N = int(sys.argv[2])
    rs = tuple(int(x) for x in sys.argv[3].split(','))
    cs = tuple(int(x) for x in sys.argv[4].split(','))
    d = h//2
    t0=time.time()
    hs, rows, a = build_system(h, N)
    print('build time', time.time()-t0, 'rows', len(rows), flush=True)
    mat = sp.Matrix([[rows[r][c] for c in cs] for r in rs])
    t0=time.time()
    det = Poly(mat.det(method='berkowitz'), *hs, domain=GF(2))
    print('det time', time.time()-t0, flush=True)
    print('det =', det.as_expr())
    fl = factor_list(det.as_expr(), *hs, modulus=2)
    print('factor list', fl)
