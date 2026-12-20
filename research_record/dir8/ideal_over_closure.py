"""For h=4 N=56, test whether the rank-drop (bad H) ideal is empty even over
the algebraic closure F2bar, or only has no F2-points.

Uses the 12 'hit' minors (nonvanishing on all F2 points, so the F2-point
set is empty) plus possibly all minors.  Prints gcds and a Groebner attempt.
"""
import sys, time, itertools
import sympy as sp
from sympy import Poly, GF, groebner, symbols
from numeric_minor_cover import aval, M_numeric, bitmask_row, det_parity
from symbolic_rank import build_system

def hit_minor_polys(h,N):
    d=h//2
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
            if ok: hits.append((rows_sel,cols))
    polys=[]
    for rows_sel,cols in hits:
        mat=sp.Matrix([[rows[r][c] for c in cols] for r in rows_sel])
        det=Poly(mat.det(method='berkowitz'), *hs, domain=GF(2))
        polys.append((rows_sel,cols,det.as_expr()))
    return hs, polys

if __name__=='__main__':
    h=int(sys.argv[1]);N=int(sys.argv[2])
    hs,p=hit_minor_polys(h,N)
    print('hits',len(p),flush=True)
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            f=Poly(p[i][2],*hs,domain=GF(2)); g=Poly(p[j][2],*hs,domain=GF(2))
            gg=f.gcd(g)
            print('gcd',i,j,'=',gg.as_expr() if gg.total_degree()>0 else '1',flush=True)
            if gg.total_degree()==0:
                t0=time.time()
                try:
                    res=sp.resultant(p[i][2],p[j][2],hs[0])
                    pr=Poly(res,*hs[1:],domain=GF(2)) if hs[1:] else res
                    print('  resultant in h1 (time %.1f):'%(time.time()-t0), str(pr)[:200], flush=True)
                except Exception as e:
                    print('  resultant failed',repr(e),flush=True)
    # try groebner of all hit polys
    t0=time.time()
    try:
        G=groebner([q[2] for q in p], *hs, order='grevlex', domain=GF(2))
        print('GB time',time.time()-t0,'basis',G.exprs[:10],flush=True)
    except Exception as e:
        print('GB failed',repr(e),flush=True)
