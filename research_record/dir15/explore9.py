import sys, itertools, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

def V(S, limit_t=True):
    D=S[-1]; n=len(S); rows=rows_of_S(S,D); Sset=set(S)
    for t in range(D+1, 2*D+1):
        keep=[k for k in range(1,D+1) if (t-k) not in Sset]
        if rank_rows([rows[k-1] for k in keep]) != n-1: return False
    return True

t_start=time.time()
for M in [8,10,12,14]:
    cnt=0; bad=[]; good=0
    for mask in range(1<<M):   # S subset of {0..M-1}? include 0
        if not (mask & 1): continue
        S=[i for i in range(M) if (mask>>i)&1]
        if len(S)<3: continue
        if not V(S): continue
        good+=1
        D=S[-1]
        # try extensions t0 in D+1..2D+2
        for t0 in range(D+1, 2*D+3):
            S2=S+[t0]
            if not V(S2):
                bad.append((tuple(S),t0)); break
        cnt+=1
    print('M',M,'V-good sets',good,'counterexamples',len(bad),bad[:20],'elapsed %.1f'%(time.time()-t_start),flush=True)
