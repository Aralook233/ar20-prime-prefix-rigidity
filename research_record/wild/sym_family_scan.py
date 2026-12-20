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

def check(D,c):
    B=[x for x in range(D+1) if isprime(2*x+3)]
    t=next_exp(D)
    Sset=set(B)
    for r in B:
        x=c-r
        if 0<=x<=D and allowed(x):Sset.add(x)
    Sset.add(D); S=sorted(Sset)
    rows=rows_all(S); n=len(S); SS=set(S)
    rb=[rows[k] for k in range(1,D+1) if t-k not in SS]
    r=rank(rb)
    return S,t,r,r>=n-1,rows,rb

t0=time.time(); fails=0
for D in [x for x in range(55,600) if isprime(2*x+3)]:
    t=next_exp(D); c=D-2
    S,t,r,ok,rows,rb=check(D,c)
    if not ok:
        fails+=1; n=len(S)
        ns=nullspace_basis(rb,n); allm=(1<<n)-1
        norms=[]
        for v in ns:
            if v&1:v^=allm
            if v:norms.append(v)
        comp=[i for i,x in enumerate(S) if not isprime(2*x+3)]
        print('FAIL D',D,'t',t,'n',n,'#S',len(S),'rank',r,'n-1',n-1,'norms',len(norms),'compcount',len(comp),flush=True)
        for v in norms[:5]:
            W=[S[i] for i in range(n) if v>>i&1]; print(' W',W,'Wcomp',[x for x in W if not isprime(2*x+3)],flush=True)
print('done time',round(time.time()-t0,1),'fails',fails)
