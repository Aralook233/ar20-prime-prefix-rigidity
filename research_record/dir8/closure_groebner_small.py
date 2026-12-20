"""Try Groebner on rank-drop minors of M(H) for h=4, N=56, using only the
first k zero-position rows.  Determines whether the bad-H ideal is the unit
ideal over F2bar (then an algebraic, not just Boolean, reason exists)."""
import sys, time, itertools
import sympy as sp
from sympy import Poly, GF, groebner
from symbolic_rank import build_system, aval

h=int(sys.argv[1]); N=int(sys.argv[2])
d=h//2
hs, rows, a = build_system(h,N)
print('built rows', len(rows), flush=True)
for k in range(d, min(len(rows), int(sys.argv[3]))+1):
    t0=time.time()
    gens=[]
    for ri in itertools.combinations(range(k), d):
        for ci in itertools.combinations(range(d+1), d):
            mat=sp.Matrix([[rows[r][c] for c in ci] for r in ri])
            det=Poly(mat.det(method='berkowitz'), *hs, domain=GF(2)).as_expr()
            if det!=0: gens.append(det)
    tg=time.time()
    try:
        G=groebner(gens, *hs, order='grevlex', domain=GF(2))
        print('k',k,'ngens',len(gens),'gen time %.1f'%(tg-t0),'GB time %.1f'%(time.time()-tg),'GB:',G.exprs[:8],flush=True)
        if G.exprs==[sp.Integer(1)] or str(G.exprs[0])=='1':
            print('UNIT at k',k,flush=True); break
    except Exception as e:
        print('k',k,'failed',repr(e),flush=True)
