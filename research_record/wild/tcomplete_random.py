from ar20lib import *
import random,time
rng=random.Random(20261220)
def allowed(x):
    for q in (3,5,7,11):
        r=(q-3)//2
        if x>r and x%q==r:return False
    return True

def test_t(t,ntrial=20,target_D=None):
    P=[x for x in range(t) if isprime(2*x+3)]
    assert P[-1]<t
    D0=P[-1] if target_D is None else target_D
    # All allowed composites in (55,D0]; all true primes <t must be in S, so if D0<P[-1] invalid
    if D0<P[-1]: raise ValueError
    C=[x for x in range(56,D0+1) if allowed(x) and not isprime(2*x+3)]
    # Also composites below56? S30 has all allowed below56 (they are prime exponents), so none.
    fails=0
    for z in range(ntrial):
        prob=rng.choice([0.2,0.4,0.6,0.8,0.9,0.95,0.99])
        S=sorted(set(P)|{x for x in C if rng.random()<prob})
        D=S[-1]; n=len(S); rows=rows_all(S); SS=set(S)
        rb=[rows[k] for k in range(1,D+1) if t-k not in SS]; r=rank(rb)
        if r<n-1:
            fails+=1
            print('FAIL t',t,'D0',D0,'trial',z,'prob',prob,'n',n,'rank',r,'n-1',n-1,'Ccount',len(C),'D',D,flush=True)
    print('summary t',t,'D0',D0,'trials',ntrial,'Ccount',len(C),'fails',fails,flush=True)

for t in [100,200,500,1000,1500,2000,2330]:
    if not isprime(2*t+3):continue
    Pprev=[x for x in range(t) if isprime(2*x+3)]
    D0=Pprev[-1]; nt=15 if t>1000 else 40
    test_t(t,nt,D0)
