import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *
qs=[3,5,7,11]; M=1155
def res_allowed(r): return all(r%q != ((q-3)//2)%q for q in qs)
t0=time.time()
for m in range(41,71):
    S=S_of_m(m); n=len(S); D=S[-1]; rows=rows_of_S(S,D); ones=(1<<n)-1
    best=10**9; bestt=None; dims=set(); nb=0
    for t in range(2*D+1,2*D+1+M):
        if not res_allowed(t%M): continue
        A=[k for k in range(1,D+1) if res_allowed((t-k)%M)]; C=[k for k in range(1,D+1) if k not in set(A)]
        ns=nullspace([rows[k-1] for k in C],n); dims.add(len(ns)); nb+=1
        if len(ns)==1: continue  # only constant => no bad
        # minimum nonzero nonconstant weight on A
        minw=10**9
        if len(ns)<=14:
            for mask in range(1<<len(ns)):
                v=0
                for i in range(len(ns)):
                    if (mask>>i)&1: v^=ns[i]
                if v in (0,ones): continue
                wt=sum(1 for k in A if ((rows[k-1]&v).bit_count()%2)==1)
                if wt<minw: minw=wt
        else: minw=-1
        if minw>=0 and minw<best: best=minw; bestt=t
    print('m',m,'n',n,'D',D,'bad-like dims',sorted(dims),'c_max=',best,'at t',bestt,'elapsed %.1f'%(time.time()-t0),flush=True)

