import random
qs=(3,5,7,11)
def dims_rand(h,H,N,rng,mode):
    a=[0]*(N+1); a[0]=1
    if mode=='rand':
        for n in range(1,N+1):
            x0=2*n+3
            zero=any(x0%q==0 and x0!=q for q in qs)
            if not zero: a[n]=rng.getrandbits(1)
    elif mode=='only0':
        pass
    elif mode=='a0124':
        for n in (1,2,4):a[n]=1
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
        x0=2*n+3
        if not any(x0%q==0 and x0!=q for q in qs): continue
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
rng=random.Random(9090)
for mode in ['rand','only0','a0124']:
    for h in [20,30,40,60,100]:
        vals={}
        for trial in range(20):
            H=1|(1<<h);free=h//2
            for i in range(1,free+1):
                if rng.getrandbits(1):
                    H|=1<<i
                    if i!=h-i:H|=1<<(h-i)
            d=dims_rand(h,H,max(56,2*h),rng,mode); vals[d]=vals.get(d,0)+1
        print(mode,'h',h,vals,flush=True)
