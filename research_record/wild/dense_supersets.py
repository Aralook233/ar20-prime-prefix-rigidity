from ar20lib import *

def allowed(x):
    for q in (3,5,7,11):
        r=(q-3)//2
        if x>r and x%q==r:return False
    return True

def prime_targets(D):
    return [x for x in range(D+1,2*D+2) if isprime(2*x+3)]

def test(D):
    P=S_upto_exponent(D); actual=set(P)
    C=[x for x in range(D+1) if allowed(x) and x not in actual]
    S=sorted(actual|set(C)); n=len(S); rows=rows_all(S); SS=set(S)
    bad=[]
    for t in prime_targets(D):
        rb=[rows[k] for k in range(1,D+1) if t-k not in SS]; r=rank(rb)
        if r<n-1:
            ns=nullspace_basis(rb,n); allm=(1<<n)-1; norms=[]
            for v in ns:
                if v&1:v^=allm
                if v:norms.append(v)
            # Check if kernel has any combo zero outside actual (prime-only)
            # coefficient equations on norms for composite indices
            outs=[i for i,x in enumerate(S) if x not in actual]
            eqs=[]
            for i in outs:
                rm=0
                for j,v in enumerate(norms):
                    if v>>i&1:rm|=1<<j
                eqs.append(rm)
            prime_only_dim=(len(norms)-rank(eqs)) if norms else 0
            bad.append((t,r,n-1,len(norms),prime_only_dim))
    return n,len(C),bad

for D in [x for x in range(55,201) if isprime(2*x+3)]:
    n,nc,bad=test(D)
    print('D',D,'n',n,'C',nc,'bad',bad[:10],'count',len(bad),flush=True)
