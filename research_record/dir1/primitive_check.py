import sympy as sp
from sympy import symbols
x=symbols('x')
def poly(H): return sum(x**i for i in range(H.bit_length()) if (H>>i)&1)
def pgcd(a,b):
    while b: a,b=b,sp.rem(a,b,x,modulus=2)
    return sp.Poly(a,x,modulus=2).monic()
def getextra(h,H,N):
    a=[1 if sp.isprime(2*n+3) else 0 for n in range(N+1)]
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(N+1)
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]:s^=a0[n-i]
        a0[n]=s
    basis={}
    for n in range(N+1):
        if a[n]==0:
            z=0
            for j in range(0,min(n,h)+1):
                if a0[n-j]: z^=1<<(j if j<=h-j else h-j)
            while z:
                p=z.bit_length()-1
                if p in basis:z^=basis[p]
                else:basis[p]=z;break
    piv=sorted(basis,reverse=True)
    for p in piv:
        for q in list(basis):
            if q!=p and (basis[q]>>p)&1:basis[q]^=basis[p]
    free=[i for i in range(h//2+1) if i not in basis]
    # H coordinate vector
    hv=0
    for i in range(h//2+1):
        if (H>>i)&1: hv|=1<<i
        elif (H>>(h-i))&1 and i!=h-i: hv|=1<<i # symmetry means same
    out=[]
    for f in free:
        z=1<<f
        for p in piv:
            if (basis[p]>>f)&1:z|=1<<p
        G=0
        for i in range(h//2+1):
            if (z>>i)&1:
                G|=1<<i
                if i!=h-i:G|=1<<(h-i)
        if G!=H: out.append(G)
    return out
for h,H in [(12,0x1249),(16,0x1b45b),(20,0x630d),(28,0x1169b2d1)]:
    es=getextra(h,H,2*h if h<28 else 56)
    print('h',h,'H',hex(H),'extras',[hex(g) for g in es[:5]])
    for G in es[:3]:
        d=pgcd(poly(H),poly(G))
        print('  G',hex(G),'gcd=',d.as_expr())
