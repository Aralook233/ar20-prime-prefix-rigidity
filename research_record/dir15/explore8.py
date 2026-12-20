import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

t0time=time.time()
for m in range(30, 71):
    S=S_of_m(m); n=len(S); D=S[-1]
    rows=rows_of_S(S,D); Sset=set(S)
    t0=S_of_m(m+1)[-1]
    bad=[]; badlast=[]
    for t in range(t0+1, 2*D+1):
        # rows of M_{m+1} kept: k in [1,t0] with t-k not in S'=S∪{t0}
        # embedded old rows among them (k<=D):
        keep_old=[k for k in range(1,D+1) if (t-k) not in Sset and (t-k)!=t0]
        r=rank_rows([rows[k-1] for k in keep_old])
        if r != n-1: bad.append((t,r))
        # existence of a kept row with last coordinate 1: k in [1,t0], t-k not in S', and (t0-k in S or k>D with t0-k in S)
        found=False
        for k in range(1,t0+1):
            if (t-k) in Sset or (t-k)==t0: continue
            q=t0-k
            if q in Sset: found=True; break
        if not found: badlast.append(t)
    print(m,n,D,'t0',t0,'bad_old_embedded',len(bad),bad[:8],'no_last1',len(badlast),badlast[:8], 'elapsed %.1f'%(time.time()-t0time),flush=True)
