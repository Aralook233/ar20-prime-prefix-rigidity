"""For the enumerated hits of numeric_minor_cover, symbolically test whether the
minor polynomial is the constant 1 (not merely a Boolean function = 1)."""
import sys, time, itertools
import sympy as sp
from sympy import Poly, GF
from numeric_minor_cover import aval, M_numeric, bitmask_row, det_parity
from symbolic_rank import build_system

h=int(sys.argv[1]); N=int(sys.argv[2]); d=h//2
pts=list(range(1<<d))
Ms={H:M_numeric(h,N,H) for H in pts}
R=len(Ms[0])
hs, rows, a = build_system(h,N)
hits=[]
for rows_sel in itertools.combinations(range(R), d):
    for cols in itertools.combinations(range(d+1), d):
        ok=True
        for H in pts:
            mat=[bitmask_row([Ms[H][r][c] for c in cols]) for r in rows_sel]
            if det_parity(mat)==0: ok=False; break
        if ok: hits.append((rows_sel, cols))
print('hits',len(hits))
for rows_sel, cols in hits:
    mat=sp.Matrix([[rows[r][c] for c in cols] for r in rows_sel])
    det=Poly(mat.det(method='berkowitz'), *hs, domain=GF(2))
    const = det.as_expr()==1
    deg = det.total_degree() if det.as_expr()!=0 else -1
    print(rows_sel, cols, 'const1=',const, 'totaldeg=',deg, 'nterms=',len(det.terms()))
