import random
def dims_rand(h,H,N,Q,rng):
    a=[0]*(N+1); a[0]=1
    for n in range(1,N+1):
        x0=2*n+3
        # zero if divisible by 3,5,7 (and not the prime itself); otherwise random
        zero=False
        for q in (3,5,7):
            if x0%q==0 and x0!=q: zero=True
        if not zero: a[n]=rng.getrandbits(1)
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]: s^=a0[n-i]
        a0[n]=s
    nv=h//2+1;basis={};r=0
    for n in range(N+1):
        if a[n]!=0: continue
        x0=2*n+3; zero=False
        for q in (3,5,7):
            if x0%q==0 and x0!=q: zero=True
        if not zero: continue
        x=0
        for j in range(0,min(n,h)+1):
            if a0[n-j]:
                vi=j if j<=h-j else h-j
                x^=1<<vi
        while x:
            p=x.bit_length()-1
            if p in basis:x^=basis[p]
            else:basis[p]=x;r+=1;break
    return nv-r
rng=random.Random(2024)
for h in [20,30,40,60,100]:
    vals={}
    for trial in range(40):
        H=1|(1<<h);free=h//2
        for i in range(1,free+1):
            if rng.getrandbits(1):
                H|=1<<i
                if i!=h-i:H|=1<<(h-i)
        d=dims_rand(h,H,max(56,2*h),7,rng); vals[d]=vals.get(d,0)+1
    print('h',h,'random-a dims',vals,flush=True)
