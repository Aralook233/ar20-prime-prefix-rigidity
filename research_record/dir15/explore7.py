import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

t0=time.time()
for m in range(9, 81):
    S=S_of_m(m); n=len(S); D=S[-1]
    rows=rows_of_S(S,D); Sset=set(S)
    bad=[]
    for t in range(D+1, 2*D+1):
        keep=[k for k in range(1,D+1) if (t-k) not in Sset]
        r=rank_rows([rows[k-1] for k in keep])
        if r != n-1: bad.append(t)
    print(m,n,D,'badV',len(bad),bad[:20],'elapsed %.1f'%(time.time()-t0),flush=True)
