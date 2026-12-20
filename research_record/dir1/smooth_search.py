import random,sympy as sp,time
x=sp.symbols('x')
def isirr(f,d):
    return sp.Poly(sum(x**i for i in range(d+1) if (f>>i)&1),x,modulus=2).is_irreducible
def rev(f,d): return int(bin(f)[2:].zfill(d+1)[::-1],2)
def pmul(a,b):
    r=0
    while b:
        lb=b&-b;i=lb.bit_length()-1;r^=a<<i;b^=lb
    return r
rng=random.Random(1234)
pool=[]
# selfreciprocal irreducibles small degrees
for d in [1,2,4,8,10,12,14,16]:
    got=0;tries=0
    while got<6 and tries<5000:
        tries+=1
        f=1|(1<<d)
        for i in range(1,d//2+1):
            if rng.getrandbits(1):
                f|=1<<i
                if i!=d-i:f|=1<<(d-i)
        if isirr(f,d): pool.append(('sr',d,f));got+=1
# reciprocal pairs from irreducibles
for d in [3,4,5,6,7,9,10,11,12,13,14,15,16]:
    got=0;tries=0
    while got<6 and tries<5000:
        tries+=1
        f=1|(1<<d)|(rng.getrandbits(d-1)<<1)
        fr=rev(f,d)
        if fr==f:continue
        if isirr(f,d):
            pool.append(('pair',2*d,pmul(f,fr)));got+=1
print('pool size',len(pool),'degrees counts',{d:sum(1 for _,dd,_ in pool if dd==d) for d in sorted(set(dd for _,dd,_ in pool))})
cache={}
def aval(n):
    if n not in cache:cache[n]=1 if sp.isprime(2*n+3) else 0
    return cache[n]
def dims(h,H,N):
    a=[aval(n) for n in range(N+1)]
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]:s^=a0[n-i]
        a0[n]=s
    nv=h//2+1;basis={};r=0
    for n in range(N+1):
        if a[n]!=0:continue
        z=0
        for j in range(0,min(n,h)+1):
            if a0[n-j]:z^=1<<(j if j<=h-j else h-j)
        while z:
            p=z.bit_length()-1
            if p in basis:z^=basis[p]
            else:basis[p]=z;r+=1;break
    return nv-r
t0=time.time();tested=0;bad=0
while tested<400:
    k=rng.choice([2,3,3,4,4,5])
    H=1
    for _ in range(k):
        _,d,f=rng.choice(pool);H=pmul(H,f)
    h=H.bit_length()-1
    if h<49 or h>120 or (H.bit_length()-1)%2: continue
    # check palindromic
    if H!=int(bin(H)[2:].zfill(h+1)[::-1],2):continue
    tested+=1
    dim=dims(h,H,2*h)
    if dim!=1:
        bad+=1;print('BAD h',h,'dim',dim,'H',hex(H),flush=True)
    if tested%50==0:print('tested',tested,'bad',bad,'last h',h,'time',round(time.time()-t0,1),flush=True)
print('DONE tested',tested,'bad',bad)
