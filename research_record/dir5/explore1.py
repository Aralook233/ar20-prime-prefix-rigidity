import sys, math
from functools import lru_cache

def sieve(n):
    isp=bytearray(b'\x01')*(n+1)
    isp[0:2]=b'\x00\x00'
    for i in range(2,int(n**0.5)+1):
        if isp[i]:
            isp[i*i:n+1:i]=b'\x00'*(((n-i*i)//i)+1)
    return isp

PR=1200
isp=sieve(4*PR+10)
a=[1 if isp[2*n+3] else 0 for n in range(PR+1)]

def deg(x): return x.bit_length()-1
def polydivmod(a_,b_):
    q=0; db=deg(b_)
    while a_ and deg(a_)>=db:
        s=deg(a_)-db; q^=1<<s; a_^=b_<<s
    return q,a_
def polygcd(x,y):
    while y: x,y=y,polydivmod(x,y)[1]
    return x
def divp(x,y):
    q,r=polydivmod(x,y); assert r==0; return q
def pal(h,mask):
    # mask bits 0..h/2
    H=1|(1<<h)
    for i in range(1,h//2+1):
        if (mask>>(i-1))&1:  # note mask has h/2 bits (free=1..h/2)
            H|=1<<i
            if i!=h-i: H|=1<<(h-i)
    return H

def a0list(H,h,N):
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]: s^=a0[n-i]
        a0[n]=s
    return a0

def kernel(H,h,N):
    # returns list of full G ints (extra) for equations n<=N with a[n]=0
    a0=a0list(H,h,N)
    nv=h//2+1
    basis={}
    for n in range(N+1):
        if a[n]!=0: continue
        x=0
        for j in range(0,min(n,h)+1):
            if a0[n-j]:
                vi=j if j<=h-j else h-j
                x^=1<<vi
        while x:
            p=x.bit_length()-1
            if p in basis: x^=basis[p]
            else: basis[p]=x; break
    piv=sorted(basis,reverse=True)
    for p in piv:
        for q in list(basis):
            if q!=p and (basis[q]>>p)&1: basis[q]^=basis[p]
    free=[i for i in range(nv) if i not in basis]
    out=[]
    def expand(z):
        G=0
        for i in range(nv):
            if (z>>i)&1:
                G|=1<<i
                if i!=h-i: G|=1<<(h-i)
        return G
    for f in free:
        z=1<<f
        for p in piv:
            if (basis[p]>>f)&1: z|=1<<p
        G=expand(z); out.append(G)
    return out

def viol(H,G,h,Nmax):
    a0=a0list(H,h,Nmax)
    gf=[(G>>i)&1 for i in range(h+1)]
    for n in range(Nmax+1):
        s=0
        for j in range(0,min(n,h)+1):
            s^=a0[n-j]*gf[j]
        if s and a[n]==0:
            return n
    return None

print('a first 60', ''.join(map(str,a[:60])))
print('primes 2n+3:', [2*n+3 for n in range(60) if a[n]])
for h in range(10,21):
    N=2*h
    bad=[]
    for mask in range(1<<(h//2)):
        H=1|(1<<h)
        for i in range(1,h//2+1):
            if (mask>>(i-1))&1:
                H|=1<<i
                if i!=h-i: H|=1<<(h-i)
        es=kernel(H,h,N)
        if len(es)>1:
            bad.append((H,es))
    print('h',h,'badH',len(bad))
    for H,es in bad:
        for G in es:
            if G==0 or G==H: continue
            d=polygcd(H,G)
            if d==1:
                t=(G & -G).bit_length()-1
                v=viol(H,G,h,4*h+20)
                print('  PRIM H',hex(H),'G',hex(G),'valG',t,'h-2t',h-2*t,'viol',v,'2h',2*h,'degG',deg(G))
