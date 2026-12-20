import random,sympy as sp
cache={}
def aval(n):
    if n not in cache: cache[n]=1 if sp.isprime(2*n+3) else 0
    return cache[n]
def spf(x):
    d=3
    while d*d<=x:
        if x%d==0:return d
        d+=2
    return x
spfc={}
def dims(h,H,N,Q):
    a=[aval(n) for n in range(N+1)]
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]: s^=a0[n-i]
        a0[n]=s
    nv=h//2+1;basis={};r=0;used=0
    for n in range(N+1):
        if a[n]!=0: continue
        x0=2*n+3
        if x0 not in spfc: spfc[x0]=spf(x0)
        if spfc[x0]>Q: continue
        used+=1
        x=0
        for j in range(0,min(n,h)+1):
            if a0[n-j]:
                vi=j if j<=h-j else h-j
                x^=1<<vi
        while x:
            p=x.bit_length()-1
            if p in basis:x^=basis[p]
            else:basis[p]=x;r+=1;break
    return nv-r,used
random.seed(7)
for Q in [3,5,7,11,13,17,19,23,29,31,37,43,57]:
    bad=0;tot=0
    for h in [20,30,40,60,80,100]:
        for trial in range(6):
            H=1|(1<<h);free=h//2
            for i in range(1,free+1):
                if random.getrandbits(1):
                    H|=1<<i
                    if i!=h-i:H|=1<<(h-i)
            d,used=dims(h,H,max(56,2*h),Q);tot+=1
            if d!=1:bad+=1
    print('Q',Q,'bad/tot',bad,tot,flush=True)
# critical H
h=28;H=0x1169b2d1
for Q in [3,5,7,11,13,17,19,23,29,31,37,43,57,1000]:
    print('critical Q',Q,dims(h,H,56,Q))
