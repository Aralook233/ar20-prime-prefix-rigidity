import sympy as sp
a_global={}
def aval(n):
    if n not in a_global: a_global[n]=1 if sp.isprime(2*n+3) else 0
    return a_global[n]
def testH(h,H,N=None):
    if N is None:N=2*h
    a=[aval(n) for n in range(N+1)]
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]: s^=a0[n-i]
        a0[n]=s
    nvars=h//2+1
    basis={};r=0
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
def polymul(a,b):
    r=0
    while b:
        lb=b&-b;i=lb.bit_length()-1;r^=a<<i;b^=lb
    return r
for h in [10,20,30,40,50,60,80,100]:
    tests={}
    tests['1+X^h']=1|(1<<h)
    tests['(1+X)^h']=None
    # (1+X)^h: binomial mod2 = submasks of h
    v=0; sub=h
    while True:
        v|=1<<sub
        if sub==0:break
        sub=(sub-1)&h
    tests['(1+X)^h']=v
    # 1+X+...+X^h if h+1 power of 2, or geometric poly
    v=0
    for i in range(h+1):v|=1<<i
    tests['geom']=v
    tests['1+X^{h//2}+X^h']=1|(1<<(h//2))|(1<<h)
    out={k:testH(h,v) for k,v in tests.items()}
    print('h',h,out,flush=True)
