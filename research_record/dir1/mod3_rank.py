import random,sympy as sp
cache={}
def aval(n):
    if n not in cache: cache[n]=1 if sp.isprime(2*n+3) else 0
    return cache[n]
def dimH(h,H,N,mode):
    a=[aval(n) for n in range(N+1)]
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]: s^=a0[n-i]
        a0[n]=s
    nvars=h//2+1;basis={};r=0
    for n in range(N+1):
        if a[n]!=0: continue
        if mode=='mod3' and n%3!=0: continue
        if mode=='small' and n>h//2: continue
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
random.seed(3)
for h in [20,30,40,50,60,80,100]:
    vals={'mod3':{},'all':{},'small':{}}
    for trial in range(20):
        free=h//2;H=1|(1<<h)
        for i in range(1,free+1):
            if random.getrandbits(1):
                H|=1<<i
                if i!=h-i:H|=1<<(h-i)
        for mode in vals:
            d=dimH(h,H,2*h,mode); vals[mode][d]=vals[mode].get(d,0)+1
    print('h',h,vals,flush=True)
