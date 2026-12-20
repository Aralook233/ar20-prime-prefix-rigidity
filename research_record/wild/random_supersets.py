from ar20lib import *
import random,time

def allowed_sieve(x):
    # same Allowed predicate for x beyond exceptions: no q in 3,5,7,11 divides 2x+3 with quotient >1
    return all(not(2*x+3>q and (2*x+3)%q==0) for q in (3,5,7,11))

def actual_points_upto(D): return [x for x in range(D+1) if isprime(2*x+3)]

def next_exp(D):
    p=2*D+5
    while not isprime(p):p+=2
    return (p-3)//2

def test(m,ntrial,rng):
    A=actual_points_upto((2*0+0)) if False else S_of_m(m)
    D=A[-1]; t=next_exp(D); actual=set(A)
    comp=[x for x in range(D+1) if allowed_sieve(x) and x not in actual]
    nfail=0; nbad=0
    for z in range(ntrial):
        # include each composite with varied probability
        p=rng.choice([0.05,0.1,0.2,0.3,0.5,0.8])
        S=sorted(actual|{x for x in comp if rng.random()<p})
        rows=rows_all(S); n=len(S); SS=set(S)
        Bidx=[k for k in range(1,D+1) if t-k not in SS]
        rb=[rows[k] for k in Bidx]; r=rank(rb)
        if r<n-1:
            nfail+=1
            ns=nullspace_basis(rb,n); allm=(1<<n)-1
            norms=[]
            for v in ns:
                if v&1:v^=allm
                if v:norms.append(v)
            # Check existence of combination supported only on actual points.
            # Build constraints: outside actual coordinate zero. Solve by linear algebra over F2 on parameter coefficients.
            outs=[i for i,v in enumerate(S) if v not in actual]
            if not outs:
                primeonly=bool(norms)
            else:
                # generate linear equations on coefficient vector in nvars dim=len(norms)
                eqs=[]
                for i in outs:
                    rmask=0
                    for j,v in enumerate(norms):
                        if (v>>i)&1:rmask|=1<<j
                    eqs.append(rmask)
                primeonly=len(norms)-rank(eqs)>0
            if primeonly: nbad+=1
            print('FAIL m',m,'D',D,'t',t,'added',[x for x in S if x not in actual], 'n',n,'r',r,'norms',len(norms),'primeonly',primeonly,flush=True)
            for v in norms[:4]: print('  Wcomp',[S[i] for i in range(n) if (v>>i)&1 and S[i] not in actual],'W', [S[i] for i in range(n) if v>>i&1],flush=True)
    print('summary m',m,'ntrial',ntrial,'fail',nfail,'primeonly',nbad,'composites',len(comp),flush=True)

rng=random.Random(12345)
for m in [30,31,32,33,34,35,36,38,40,42,45,50,55,60,70,80]:
    test(m,1000 if m<=45 else 300,rng)
