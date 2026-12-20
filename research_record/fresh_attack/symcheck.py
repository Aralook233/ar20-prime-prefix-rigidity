import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
from explore import nullspace_basis

def sym_centers(v,S):
    W=[S[i] for i in range(len(S)) if (v>>i)&1]
    out=[]
    for c in range(0,2*max(S)+1):
        if all((c-x) in W for x in W): out.append(c)
    return out

for m in range(9,30):
    S=shifted_exponents(m); n=len(S); D=max(S); t=step_point(m)
    ns=nullspace_basis([rows_all(S,D)[k] for k in bset(S,t)],n)
    allv=[]
    if len(ns)<=16:
        for mask in range(1<<len(ns)):
            v=0
            for i in range(len(ns)):
                if (mask>>i)&1:v^=ns[i]
            if v not in (0,(1<<n)-1): allv.append(v)
    symcount=sum(1 for v in allv if sym_centers(v,S))
    print('m',m,'dim',len(ns),'nonconst',len(allv),'symmetric',symcount)
