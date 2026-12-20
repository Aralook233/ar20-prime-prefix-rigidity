import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *
qs=[3,5,7,11]
def allowed(n): return all(not(n> (q-3)//2 and (n-(q-3)//2)%q==0) for q in qs)
t0=time.time()
for m in range(30, 56):
    S=S_of_m(m); n=len(S); D=S[-1]; rows=rows_of_S(S,D)
    allg=[]
    for t in range(D+1,2*D+1):
        if not allowed(t): continue
        g=t-D
        E=set(t-q for q in S if q>=g)
        B=[k for k in range(1,D+1) if k not in E]
        Bs=set(B)
        special=[t-x for x in range(D+1,t) if allowed(x) and 1<=t-x<=D]
        special=[k for k in special if k in Bs]
        # greedy delete special rows that are redundant
        cur=list(B); remaining=[]
        # process special in descending? try each; repeat passes
        for k in special:
            test=[j for j in cur if j!=k]
            if rank_rows([rows[j-1] for j in test])==n-1:
                cur=test
            else:
                remaining.append(k)
        allg.append(len(remaining))
    print('m',m,'n',n,'D',D,'min_t greedy_special_remaining',min(allg),'max',max(allg),'avg %.1f'%(sum(allg)/len(allg)),'elapsed %.1f'%(time.time()-t0),flush=True)
