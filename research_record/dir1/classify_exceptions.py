import sympy as sp,re
from sympy import symbols
x=symbols('x')
def deg(a):return a.bit_length()-1
def polymod(a,g):
    dg=deg(g)
    while a and deg(a)>=dg:a^=g<<(deg(a)-dg)
    return a
def polygcd(a,b):
    while b:a,b=b,polymod(a,b)
    return a
def divp(a,b):
    q=0;db=deg(b)
    while a and deg(a)>=db:
        s=deg(a)-db;q^=1<<s;a^=b<<s
    assert a==0;return q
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
                if a0[n-j]:z^=1<<(j if j<=h-j else h-j)
            while z:
                p=z.bit_length()-1
                if p in basis:z^=basis[p]
                else:basis[p]=z;break
    piv=sorted(basis,reverse=True)
    for p in piv:
        for q in list(basis):
            if q!=p and (basis[q]>>p)&1:basis[q]^=basis[p]
    free=[i for i in range(h//2+1) if i not in basis]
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
        out.append(G)
    return out
# parse bad H lines with current h
bad={}
cur=None
for line in open('rankcheck36.log'):
    mm=re.match(r'h=(\d+) ',line)
    if mm:cur=int(mm.group(1))
    mm=re.search(r'BAD H=([0-9a-f]+)',line)
    if mm:bad.setdefault(cur,[]).append(int(mm.group(1),16))
print('bad counts by h',{k:len(v) for k,v in bad.items()})
for h in sorted(bad):
    if h<10:continue
    prim=[]
    for H in bad[h]:
        es=getextra(h,H,2*h)
        for G in es:
            if G==0 or G==H:continue
            d=polygcd(H,G)
            if d==1:prim.append((H,G))
    if prim:
        print('h',h,'num bad',len(bad[h]),'primitive bad pairs found',len(prim),[(hex(H),hex(G)) for H,G in prim[:8]],flush=True)
        for H,G in prim[:2]:
            fH=sp.factor_list(sum(x**i for i in range(h+1) if (H>>i)&1),modulus=2)[1]
            fG=sp.factor_list(sum(x**i for i in range(h+1) if (G>>i)&1),modulus=2)[1]
            print('   H factors',[(sp.Poly(f,x,modulus=2).degree(),int(e)) for f,e in fH],'G factors',[(sp.Poly(f,x,modulus=2).degree(),int(e)) for f,e in fG])
