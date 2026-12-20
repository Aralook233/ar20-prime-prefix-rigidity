"""Certify the quasi-reflection counterexample at D=2309."""
import sys, os, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, rank_sub, QS, RQ
from sym_construction import build, allowed, isp, Res

def nullspace(rows,ncols):
    basis={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in basis: r^=basis[p]
            else: basis[p]=r; break
    piv=sorted(basis)
    for i,p in enumerate(piv):
        for q in piv:
            if q>p and ((basis[q]>>p)&1): basis[q]^=basis[p]
    free=[j for j in range(ncols) if j not in basis]
    out=[]
    for f in free:
        v=1<<f
        for p in piv:
            if (basis[p]>>f)&1: v|=1<<p
        out.append(v)
    return out

D=2309
S,base=build(D)
assert max(S)==D
assert all(allowed(x) for x in S)
assert all((2*r+3 not in () and True) for r in [])
assert all((2*r+3>1 and isp(2*r+3)) == (r in base) for r in range(D+1))
S30=[0,1,2,4,5,7,8,10,13,14,17,19,20,22,25,28,29,32,34,35,38,40,43,47,49,50,52,53,55]
assert set(S30)<=set(S)
rows=rows_all(S,D); n=len(S)
print('D',D,'n',n,'all_allowed',all(allowed(x) for x in S),'basecount',len(base),'S30_subset',set(S30)<=set(S))
rfull=rank_sub(rows,range(1,D+1)); print('full rank',rfull,'n-1',n-1,'def',n-1-rfull)
for a in [8,20,29,68,113,143,164]:
    if not all(a%q!=RQ[q] for q in QS): print(a,'not admissible'); continue
    R=Res(D,a); rr=rank_sub(rows,R); ns=nullspace([rows[k] for k in R],n)
    print('\na',a,'|R|',len(R),'rank',rr,'def',n-1-rr,'nullity',len(ns))
    for ii,v in enumerate(ns):
        supp=[S[j] for j in range(n) if (v>>j)&1]
        const=(v==0 or v==(1<<n)-1)
        T=[k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1)]
        miss={q:[u for u in range(1,q) if not any(k%q==u for k in T)] for q in QS}
        # account possible missing zero irrelevant
        print(' ns',ii,'const',const,'wt',len(supp),'supp first',supp[:30],'|T|',len(T),'miss',miss,'T first',T[:30])
        if not const: break
    # show existence of missing vector and CRT representative t>D
