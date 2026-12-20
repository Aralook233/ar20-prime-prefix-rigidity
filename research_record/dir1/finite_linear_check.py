import sys, time
import sympy as sp
C=28
N=100
t0=time.time()
a=[1 if sp.isprime(2*n+3) else 0 for n in range(N+1)]
def rank_of(eqs,nvars):
    basis={}
    r=0
    for x in eqs:
        while x:
            p=x.bit_length()-1
            if p in basis: x^=basis[p]
            else:
                basis[p]=x;r+=1;break
    return r
bad=[]
stats={}
for h in range(0,C+1):
    nvars=h//2+1
    hh=h
    # enumerate palindromic monic H degree h with constant 1: free bits for indices 1..floor(h/2)
    free=h//2
    for mask in range(1<<free):
        H=1 | (1<<h)
        for i in range(1,free+1):
            if (mask>>(i-1))&1:
                H|=1<<i
                if i!=h-i: H|=1<<(h-i)
        # compute A0 = A/H mod X^{N+1}: H*A0 = A
        # hcoef list
        hc=[(H>>i)&1 for i in range(h+1)]
        a0=[0]*(N+1)
        for n in range(N+1):
            s=a[n]
            up=min(h,n)
            for i in range(1,up+1):
                if hc[i]: s^=a0[n-i]
            a0[n]=s
        # equations: for n with a[n]==0, sum_j a0[n-j]*g_j=0
        eqs=[]
        for n in range(N+1):
            if a[n]==0:
                x=0
                lo=max(0,n-0) # j up to min(n,h)
                for j in range(0,min(n,h)+1):
                    if a0[n-j]:
                        vi=j if j<=h-j else h-j
                        x^=1<<vi
                if x: eqs.append(x)
        r=rank_of(eqs,nvars)
        dim=nvars-r
        if dim!=1:
            bad.append((h,hex(H),dim))
            print('BAD h',h,'H',hex(H),'dim',dim,'rank',r,'nvars',nvars,flush=True)
    print('done h',h,'elapsed',round(time.time()-t0,1),'bad so far',len(bad),flush=True)
print('TOTAL BAD',len(bad)); print(bad[:100])
