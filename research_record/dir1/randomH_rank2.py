import random,sympy as sp,time
cache={}
def aval(n):
    if n not in cache: cache[n]=1 if sp.isprime(2*n+3) else 0
    return cache[n]
def dimH(h,H,N):
    a=[aval(n) for n in range(N+1)]
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]: s^=a0[n-i]
        a0[n]=s
    nvars=h//2+1; basis={};r=0
    for n in range(N+1):
        if a[n]==0:
            x=0
            for j in range(0,min(n,h)+1):
                if a0[n-j]:
                    vi=j if j<=h-j else h-j
                    x^=1<<vi
            while x:
                p=x.bit_length()-1
                if p in basis:x^=basis[p]
                else:basis[p]=x;r+=1;break
    return nvars-r
random.seed(42)
for h in [29,30,40,50,60,80,100,150,200]:
    t=time.time(); bad=0; vals={}
    for trial in range(60):
        free=h//2; H=1|(1<<h)
        for i in range(1,free+1):
            if random.getrandbits(1):
                H|=1<<i
                if i!=h-i:H|=1<<(h-i)
        d=dimH(h,H,2*h); vals[d]=vals.get(d,0)+1
        if d!=1: bad+=1
    print('h',h,'dims',vals,'time',round(time.time()-t,1),flush=True)
