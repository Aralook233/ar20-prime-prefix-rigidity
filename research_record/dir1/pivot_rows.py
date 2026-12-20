import random,sympy as sp
cache={}
def aval(n):
    if n not in cache: cache[n]=1 if sp.isprime(2*n+3) else 0
    return cache[n]
def pivots(h,H,N=None):
    if N is None:N=max(56,2*h)
    a=[aval(n) for n in range(N+1)]
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]:s^=a0[n-i]
        a0[n]=s
    basis={};pivrows=[]
    for n in range(N+1):
        if a[n]!=0:continue
        x=0
        for j in range(0,min(n,h)+1):
            if a0[n-j]:
                vi=j if j<=h-j else h-j
                x^=1<<vi
        while x:
            p=x.bit_length()-1
            if p in basis:x^=basis[p]
            else:
                basis[p]=x;pivrows.append((n,p));break
    return pivrows
def randH(h,rng):
    H=1|(1<<h);free=h//2
    for i in range(1,free+1):
        if rng.getrandbits(1):
            H|=1<<i
            if i!=h-i:H|=1<<(h-i)
    return H
rng=random.Random(1)
for h in [10,16,20,24]:
    common=None
    for tr in range(5):
        H=randH(h,rng); pr=pivots(h,H); rows=[n for n,p in pr]
        print('h',h,'trial',tr,'rank',len(pr),'rows',rows)
        if common is None:common=set(rows)
        else: common&=set(rows)
    print(' common rows across trials:',sorted(common))
