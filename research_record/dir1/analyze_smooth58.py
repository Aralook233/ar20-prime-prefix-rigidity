import re,sympy as sp,json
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
def poly_from_bits(H,h):
    return sum(x**i for i in range(h+1) if (H>>i)&1)
def isprime(f):
    return sp.Poly(f,x,modulus=2).is_irreducible
def revpoly(f):
    # f sympy Poly
    p=sp.Poly(f,x,modulus=2); d=p.degree()
    c=p.all_coeffs()[::-1]
    return sp.Poly(c,x,modulus=2)
def factor_struct(h,H):
    expr=poly_from_bits(H,h)
    fl=sp.factor_list(expr,modulus=2)[1]
    degs=[]; blocks=[]
    for f,e in fl:
        f=sp.Poly(f,x,modulus=2); d=f.degree(); a=int(e)
        degs += [d]*a
        fr=revpoly(f)
        sr = (fr.monic()==f.monic())
        blocks.append((d,a,'S' if sr else 'P'))
    return sorted(degs),blocks
def need(h,H,Nmax=150):
    a=[1 if sp.isprime(2*n+3) else 0 for n in range(Nmax+1)]
    hc=[(H>>i)&1 for i in range(h+1)]
    a0=[0]*(Nmax+1);basis={};r=0;nv=h//2+1
    for n in range(Nmax+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]:s^=a0[n-i]
        a0[n]=s
        if a[n]==0:
            z=0
            for j in range(0,min(n,h)+1):
                if a0[n-j]:z^=1<<(j if j<=h-j else h-j)
            while z:
                p=z.bit_length()-1
                if p in basis:z^=basis[p]
                else:basis[p]=z;r+=1;break
        if r==nv-1:return n
    return None
bad={};cur=None
for line in open('rankcheck36.log'):
    mm=re.match(r'h=(\d+) ',line)
    if mm:cur=int(mm.group(1))
    mm=re.search(r'BAD H=([0-9a-f]+)',line)
    if mm:bad.setdefault(cur,[]).append(int(mm.group(1),16))
print('total',sum(len(v) for v in bad.values()))
rows=[]
for h,HL in bad.items():
    for H in HL:
        degs,blocks=factor_struct(h,H)
        nd=need(h,H)
        rows.append((h,H,degs,blocks,nd))
for r in rows:
    print('h',r[0],'H',hex(r[1]),'degs',r[2],'blocks',r[3],'need',r[4],'2h',2*r[0])
import pickle
pickle.dump(rows,open('bad58_rows.pkl','wb'))
# grouping by full irreducible degree multiset
from collections import defaultdict
g=defaultdict(list)
for h,H,degs,blocks,nd in rows:
    g[tuple(degs)].append((h,H,nd,tuple(blocks)))
print('--- groups by irreducible degree multiset:')
for k,v in sorted(g.items(), key=lambda kv:(len(kv[0]),kv[0])):
    needs=sorted(set(z[2] for z in v))
    print('degs',k,'count',len(v),'needs',needs,'examples',[(z[0],hex(z[1]),z[2]) for z in v[:6]])

