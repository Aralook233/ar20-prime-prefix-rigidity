import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *
qs=[3,5,7,11]
def allowed(n): return all(not(n> (q-3)//2 and (n-(q-3)//2)%q==0) for q in qs)

t0=time.time()
for m in range(30, 51):
    S=S_of_m(m); n=len(S); D=S[-1]
    rows=rows_of_S(S,D)
    tlist=[t for t in range(D+1,2*D+1) if allowed(t)]
    badP=[]; badR=[]
    for t in tlist:
        g=t-D
        E=set(t-q for q in S if q>=g)
        B=[k for k in range(1,D+1) if k not in E]
        Rs=[rows[k-1] for k in B]
        if rank_rows(Rs)!=n-1: badP.append(t); continue
        for x in range(D+1,t):
            if not allowed(x): continue
            kstar=t-x
            if not (1<=kstar<=D): continue
            # kstar should be in B
            if rank_rows([rows[k-1] for k in B if k!=kstar])!=n-1:
                badR.append((t,x,kstar)); break
    print('m',m,'n',n,'D',D,'#t',len(tlist),'badP',badP[:10],len(badP),'badR',badR[:10],len(badR),'elapsed %.1f'%(time.time()-t0),flush=True)
