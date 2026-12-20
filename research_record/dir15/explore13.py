import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

def V(S):
    D=S[-1]; n=len(S); rows=rows_of_S(S,D); Sset=set(S)
    for t in range(D+1, 2*D+1):
        keep=[k for k in range(1,D+1) if (t-k) not in Sset]
        if rank_rows([rows[k-1] for k in keep]) != n-1: return False
    return True

def P(S,t0):
    D=S[-1]; n=len(S); rows=rows_of_S(S,D); Sset=set(S)
    keep=[k for k in range(1,D+1) if (t0-k) not in Sset]
    return rank_rows([rows[k-1] for k in keep])==n-1

t_start=time.time()
for M in [14,17,20]:
    good=0; bad=[]
    allowed=[0]+[i for i in range(1,M) if i%3!=0]
    for mask in range(1<<len(allowed)):
        if not (mask&1): continue
        S=[allowed[i] for i in range(len(allowed)) if (mask>>i)&1]
        if len(S)<3: continue
        if not V(S): continue
        good+=1; D=S[-1]
        for t0 in range(D+1, 2*D+3):
            if t0%3==0: continue  # only try prime-like next value (no multiple of 3)
            S2=S+[t0]
            if not V(S2): bad.append((tuple(S),t0)); break
    print('M',M,'allowed size',len(allowed),'V-good',good,'mod3-admissible counterexamples',len(bad),bad[:20],'elapsed %.1f'%(time.time()-t_start),flush=True)
