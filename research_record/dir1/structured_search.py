import random,sympy as sp
x=sp.symbols('x')
cache={}
def aval(n):
    if n not in cache: cache[n]=1 if sp.isprime(2*n+3) else 0
    return cache[n]
def dims(h,H,N,actual=True):
    a=[aval(n) for n in range(N+1)]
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
        xmask=0
        for j in range(0,min(n,h)+1):
            if a0[n-j]:
                vi=j if j<=h-j else h-j
                xmask^=1<<vi
        while xmask:
            p=xmask.bit_length()-1
            if p in basis:xmask^=basis[p]
            else:basis[p]=xmask;r+=1;break
    return nv-r
def irreduc(f,d):
    return sp.Poly(sum(x**i for i in range(d+1) if (f>>i)&1),x,modulus=2).is_irreducible
def rev(f,d):
    return int(bin(f)[2:].zfill(d+1)[::-1],2)
rng=random.Random(777)
bad=[]
for kind in ['pair','selfrec']:
    for d in range(18,31):
        for e in range(0,5):
            h=d*2+e if kind=='pair' else d+e
            if h<=46: continue
            got=0;tries=0
            while got<12 and tries<200:
                tries+=1
                if kind=='pair':
                    f=1|(1<<d)|(rng.getrandbits(d-1)<<1)
                    if rev(f,d)==f: continue
                    if not irreduc(f,d): continue
                    fr=rev(f,d); H=(1<<e) # placeholder
                    # (x+1)^e : binomial mod2 masks
                    xe=0; sub=e
                    while True:
                        xe|=1<<sub
                        if sub==0:break
                        sub=(sub-1)&e
                    H=xe
                    # multiply H by f and fr over F2
                    def mul(a,b):
                        r=0
                        while b:
                            lb=b&-b;i=lb.bit_length()-1;r^=a<<i;b^=lb
                        return r
                    H=mul(mul(H,f),fr)
                    got+=1
                else:
                    # random palindromic monic degree d
                    f=1|(1<<d)
                    for i in range(1,d//2+1):
                        if rng.getrandbits(1):
                            f|=1<<i
                            if i!=d-i: f|=1<<(d-i)
                    if not irreduc(f,d):continue
                    xe=0;sub=e
                    while True:
                        xe|=1<<sub
                        if sub==0:break
                        sub=(sub-1)&e
                    # multiply
                    def mul(a,b):
                        r=0
                        while b:
                            lb=b&-b;i=lb.bit_length()-1;r^=a<<i;b^=lb
                        return r
                    H=mul(xe,f); got+=1
                dim=dims(h,H,2*h)
                if dim!=1:
                    bad.append((kind,d,e,h,hex(H),dim));print('BAD',bad[-1],flush=True)
            print(kind,d,e,'h',h,'tested',got,'bad so far',len(bad),flush=True)
print('TOTAL BAD',len(bad))
