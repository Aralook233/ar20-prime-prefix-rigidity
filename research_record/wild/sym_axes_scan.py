from ar20lib import *
import time

def allowed(x):
    for q in (3,5,7,11):
        r=(q-3)//2
        if x>r and x%q==r:return False
    return True

def next_exp(D):
    p=2*D+5
    while not isprime(p):p+=2
    return (p-3)//2

def analyze(D,c):
    B=[x for x in range(D+1) if isprime(2*x+3)]
    t=next_exp(D); Sset=set(B)
    for r in B:
        x=c-r
        if 0<=x<=D and allowed(x):Sset.add(x)
    S=sorted(Sset|{D}); n=len(S); rows=rows_all(S); SS=set(S)
    rb=[rows[k] for k in range(1,D+1) if t-k not in SS]; r=rank(rb)
    if r>=n-1:return None
    ns=nullspace_basis(rb,n); allm=(1<<n)-1; norms=[]
    for v in ns:
        if v&1:v^=allm
        if v:norms.append(v)
    return S,t,r,norms,len(B)

t0=time.time(); total=0; fails=0
for k in range(0,6):
    c=1152+1155*k
    for delta in range(2,80):
        D=c+delta
        if not isprime(2*D+3):continue
        total+=1
        res=analyze(D,c)
        if res:
            fails+=1; S,t,r,norms,nb=res; n=len(S)
            comp=[x for x in S if not isprime(2*x+3)]
            print('FAIL k',k,'c',c,'D',D,'delta',delta,'t',t,'n',n,'nB',nb,'ncomp',len(comp),'normdim',len(norms),flush=True)
            for v in norms[:6]:
                W=[S[i] for i in range(n) if v>>i&1]; print('  W',W,'Wcomp',[x for x in W if not isprime(2*x+3)],flush=True)
print('done tested',total,'fails',fails,'time',round(time.time()-t0,1))
