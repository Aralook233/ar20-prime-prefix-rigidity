import random, sympy as sp, time
cache={}
def aval(n):
    if n not in cache: cache[n]=1 if sp.isprime(2*n+3) else 0
    return cache[n]
def dims(h,H,N,full=True):
    a=[aval(n) for n in range(N+1)]
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]: s^=a0[n-i]
        a0[n]=s
    nvars=h+1 if full else h//2+1
    basis={};r=0
    for n in range(N+1):
        if a[n]==0:
            x=0
            for j in range(0,min(n,h)+1):
                if a0[n-j]:
                    vi=j if full else (j if j<=h-j else h-j)
                    x^=1<<vi
            while x:
                p=x.bit_length()-1
                if p in basis:x^=basis[p]
                else:basis[p]=x;r+=1;break
    return nvars-r
random.seed(11)
for h in [10,16,20,28,29,30,40,50]:
    hs=[]
    for trial in range(10):
        H=1|(1<<h);free=h//2
        for i in range(1,free+1):
            if random.getrandbits(1):
                H|=1<<i
                if i!=h-i:H|=1<<(h-i)
        hs.append((dims(h,H,max(56,2*h),True),dims(h,H,max(56,2*h),False)))
    print('h',h,'(full,sym) dims',hs,flush=True)
# critical H
h=28;H=0x1169b2d1
for N in [40,48,50,52,54,55,56]:
    print('critical N',N,'full',dims(h,H,N,True),'sym',dims(h,H,N,False))
