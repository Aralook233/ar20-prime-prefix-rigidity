from ar20lib import *

def defect(S,w):
    rows=rows_all(S); return [k for k in range(1,S[-1]+1) if (rows[k]&w).bit_count()&1]

def vec_from_set(S,A):
    v=0
    for i,x in enumerate(S):
        if x in A: v|=1<<i
    return v

def report(m):
    S,D,t,rows,B,rb=pdata(m); n=len(S); ns=nullspace_basis(rb,n); allm=(1<<n)-1
    norm=[]
    for v in ns:
        if v&1: v^=allm
        if v: norm.append(v)
    print('m',m,'normdim',len(norm))
    for v in norm:
        T=set(defect(S,v)); y={t-k for k in T}
        vy=vec_from_set(S,y)
        dy=defect(S,vy)
        print(' W',[S[i] for i in range(n) if v>>i&1],'y',sorted(y),'ycdotB',all((rows[k]&vy).bit_count()%2==0 for k in B),'T(y)',dy,'T(y)subsetE',set(dy)<=set(t-x for x in S))
for m in [26,29,28,24,20]:
    report(m)
