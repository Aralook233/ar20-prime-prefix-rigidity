import sys, time, itertools
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *
qs=[3,5,7,11]
def allowed(n): return all(not(n> (q-3)//2 and (n-(q-3)//2)%q==0) for q in qs)

t0=time.time()
for m in range(30, 45):
    S=S_of_m(m); n=len(S); D=S[-1]
    rows=rows_of_S(S,D)
    tlist=[t for t in range(D+1,2*D+1) if allowed(t)]
    bad2=[]; bad3=[]
    for t in tlist:
        g=t-D
        E=set(t-q for q in S if q>=g)
        B=[k for k in range(1,D+1) if k not in E]
        base=[rows[k-1] for k in B]
        ks=[t-x for x in range(D+1,t) if allowed(x) and 1<=t-x<=D]
        # distinct ks
        ks=sorted(set(ks))
        # test deletions of all pairs and triples
        for pair in itertools.combinations(ks,2):
            delset=set(pair)
            if rank_rows([base[i] for i,k in enumerate(B) if k not in delset])!=n-1:
                bad2.append((t,pair)); break
        if bad2: break
        for tri in itertools.combinations(ks,3):
            delset=set(tri)
            if rank_rows([base[i] for i,k in enumerate(B) if k not in delset])!=n-1:
                bad3.append((t,tri)); break
        if bad3: break
    print('m',m,'n',n,'D',D,'bad2',bad2[:3],'bad3',bad3[:3],'elapsed %.1f'%(time.time()-t0),flush=True)
