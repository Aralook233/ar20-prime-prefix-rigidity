import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

# V_1 check: for all t in (D,2D], deleting any single row from B_S(t) leaves span E_S.
t0time=time.time()
for m in range(30, 61):
    S=S_of_m(m); n=len(S); D=S[-1]
    rows=rows_of_S(S,D); Sset=set(S)
    bad=[]
    for t in range(D+1,2*D+1):
        B=[k for k in range(1,D+1) if (t-k) not in Sset]
        Rs=[rows[k-1] for k in B]
        if rank_rows(Rs)!=n-1: bad.append((t,'P')); continue
        for i in range(len(Rs)):
            if rank_rows(Rs[:i]+Rs[i+1:])!=n-1:
                bad.append((t,'del',B[i])); break
    print(m,n,D,'V1bad',len(bad),bad[:6],'elapsed %.1f'%(time.time()-t0time),flush=True)
