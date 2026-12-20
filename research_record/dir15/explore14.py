import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

def V(S):
    D=S[-1]; n=len(S); rows=rows_of_S(S,D); Sset=set(S)
    for t in range(D+1, 2*D+1):
        keep=[k for k in range(1,D+1) if (t-k) not in Sset]
        if rank_rows([rows[k-1] for k in keep]) != n-1: return False
    return True

t_start=time.time()
for K in [8,9,10,11,12]:
    allowed=S_of_m(K+1)  # first K prime exponents? S_{K+1} has K elements? S_of_m gives m-1 elems
    allowed=allowed[:K]
    good=0; bad=[]; goodrigid=0
    for mask in range(1<<K):
        if not (mask&1): continue
        S=[allowed[i] for i in range(K) if (mask>>i)&1]
        if len(S)<3 or S[-1]!=S[-1]: continue
        if not V(S): continue
        good+=1; D=S[-1]
        # try extension by any later prime exponent
        for t0 in allowed:
            if t0<=D: continue
            S2=S+[t0]
            if not V(S2): bad.append((tuple(S),t0)); break
    print('K',K,'allowed',allowed,'V-good',good,'V-pres counterexamples with prime t0',len(bad),bad[:15],'elapsed %.1f'%(time.time()-t_start),flush=True)
