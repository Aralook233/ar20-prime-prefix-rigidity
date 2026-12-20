from ar20lib import *
import time,sys

def allowed(x):
    for q in (3,5,7,11):
        r=(q-3)//2
        if x>r and x%q==r:return False
    return True

def audit_set():
    D=2309;c=2307
    B=[x for x in range(D+1) if isprime(2*x+3)]
    return sorted(set(B)|{c-r for r in B if 0<=c-r<=D and allowed(c-r)}|{D})

TMAX=int(sys.argv[1]) if len(sys.argv)>1 else 3500
S=audit_set(); D=S[-1]; n=len(S); SS=set(S)
rows=[0]*(TMAX+2); idx={x:i for i,x in enumerate(S)}
for i,x in enumerate(S):
    for j in range(i):
        d=x-S[j]; rows[d]^=(1<<i)^(1<<j)
print('start n,D',n,D,flush=True)
t0=time.time(); fails=0; tested=0; nextx=D+1
for t in range(D+1,TMAX+1):
    if not isprime(2*t+3):continue
    # before testing target t, S currently contains true primes <t (it is t-complete)
    SS=set(S); D=n and S[-1]
    rb=[rows[k] for k in range(1,D+1) if t-k not in SS]
    r=rank(rb); tested+=1
    if r<n-1:
        fails+=1; print('FAIL TC t',t,'D',D,'n',n,'rank',r,'n-1',n-1,flush=True)
    # add t itself for next targets
    oldn=n; S.append(t); n+=1; SS.add(t)
    for j in range(oldn):
        d=t-S[j]
        bits=(1<<j)^(1<<(n-1))
        if d<len(rows): rows[d]^=bits
    idx[t]=n-1
    if tested%10==0: print('tested',tested,'t',t,'n',n,'time',round(time.time()-t0,1),flush=True)
print('done tested targets',tested,'fails',fails,'final n',n,'D',S[-1],'time',round(time.time()-t0,1))
