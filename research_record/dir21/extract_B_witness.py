"""Extract an explicit dual witness to C_PC for D=2309,t=2330."""
import sys, os, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, rank_sub, QS, RQ, admissible_t, Fstar_set
from sym_construction import build

def nullspace(rows,ncols):
    basis={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in basis: r^=basis[p]
            else: basis[p]=r; break
    piv=sorted(basis)
    for p in piv:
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

D=2309; t=2330; g=t-D
S,base=build(D); Sset=set(S); n=len(S); rows=rows_all(S,D)
B=[k for k in range(1,D+1) if k<g or (t-k) not in Sset]
F=Fstar_set(D,t,g)
print('D',D,'t',t,'g',g,'admissible',admissible_t(t),'n',n)
print('B',len(B),'rank',rank_sub(rows,B),'Fstar',len(F),'rankF',rank_sub(rows,F),'full',rank_sub(rows,range(1,D+1)))
ns=nullspace([rows[k] for k in B],n)
print('nullity',len(ns))
for i,v in enumerate(ns):
    supp=[S[j] for j in range(n) if (v>>j)&1]
    T=[k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1)]
    miss={q:[u for u in range(1,q) if not any(k%q==u for k in T)] for q in QS}
    print('i',i,'const',v==0 or v==(1<<n)-1,'weight',len(supp),'miss',miss,'Tlen',len(T),'T',T)
    if v!=0 and v!=(1<<n)-1:
        print('witness support:',supp)
        open(os.path.join(HERE,'counterexample_D2309_t2330_witness.txt'),'w').write(repr({'S':S,'D':D,'t':t,'w':supp,'T':T,'missing':miss}))
        break
