from ar20lib import *
import random,time
rng=random.Random(98765)

def prime_targets(D): return [t for t in range(D+1,2*D+1) if isprime(2*t+3)]
fail=0; tested=0
for m in range(35,151):
    P=S_of_m(m); D=P[-1]; core=S_of_m(30); S30=set(core)
    high=[x for x in P if x>core[-1]]
    for z in range(100):
        prob=rng.choice([0.5,0.7,0.8,0.9,0.95,1.0])
        extra=[x for x in high if rng.random()<prob]
        S=sorted(S30|set(extra)); Ds=S[-1]; n=len(S)
        rows=rows_all(S); SS=set(S)
        # random prime target; always test actual next prime exponent of full prefix P
        pn=2*P[-1]+5
        while not isprime(pn): pn+=2
        t0=(pn-3)//2
        ts=rng.sample(prime_targets(Ds), min(3,len(prime_targets(Ds))))+[t0]
        for t in set(ts):
            tested+=1
            rb=[rows[k] for k in range(1,Ds+1) if t-k not in SS]
            if rank(rb)<n-1:
                fail+=1
                print('FAIL m',m,'n',n,'D',Ds,'t',t,'skipped',sorted(set(P)-set(S))[:50], 'removedcount',len(set(P)-set(S)),flush=True)
                break
        if fail>=20:break
    if fail>=20:break
print('done tested',tested,'fail',fail)
