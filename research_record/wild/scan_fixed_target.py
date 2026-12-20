from ar20lib import *
import time

def isp(n):
    d=2
    while d*d<=n:
        if n%d==0:return n==d
        d+= (1 if d==2 else 2)
    return n>=2
D=2309;c=2307;t=2330
B=[r for r in range(D+1) if isp(2*r+3)]
allowed=lambda x: all(x%q!={3:0,5:1,7:2,11:4}[q] or x<={3:0,5:1,7:2,11:4}[q] for q in (3,5,7,11))
Sset=set(B)
for r in B:
    x=c-r
    if 0<=x<=D and allowed(x): Sset.add(x)
Sset.add(D)
S0=S_of_m(30)
adds=[x for x in sorted(Sset) if x>S0[-1]]
S=list(S0)
print('initial',len(S),S[-1], 'adds',len(adds),flush=True)
t0=time.time(); first=None
for ii,x in enumerate(adds,1):
    S.append(x)
    Dcur=S[-1]; rows=rows_all(S); n=len(S)
    SS=set(S); Bidx=[k for k in range(1,Dcur+1) if t-k not in SS]
    rb=[rows[k] for k in Bidx]; r=rank(rb)
    if r<n-1:
        # kernel and whether a prime-supported normalized vector exists
        ns=nullspace_basis(rb,n); allm=(1<<n)-1
        compidx=[i for i,v in enumerate(S) if not isp(2*v+3)]
        prime_mask=allm
        for i in compidx: prime_mask &= ~(1<<i)
        norms=[]
        for v in ns:
            if v&1:v^=allm
            if v: norms.append(v)
        # find any normalized nonzero with bits zero on composite positions: restrict norm basis combinations
        # linear solve small: just report individual normalized and their composite bits
        prime_support=[v for v in norms if (v & ~prime_mask)==0]
        print('FIRST FAILURE at add#',ii,'x',x,'n',n,'D',Dcur,'rank',r,'n-1',n-1,'nullity',len(ns),'normdim',len(norms),'prime_support_exists_among_basis',bool(prime_support),'compcount',len(compidx),'time',round(time.time()-t0,1),flush=True)
        for v in norms[:8]:
            W=[S[i] for i in range(n) if v>>i&1]; print(' W',W,'comp',[z for z in W if not isp(2*z+3)])
        first=(S.copy(),x); break
    if ii%50==0 or ii<10: print('ok add#',ii,'x',x,'n',n,'time',round(time.time()-t0,1),flush=True)
print('done', 'no fail' if first is None else 'failed')
