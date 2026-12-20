import sympy as sp
from sympy import symbols
from collections import defaultdict
x=symbols('x')
def factor_struct(h,H):
    expr=sum(x**i for i in range(h+1) if (H>>i)&1)
    fl=sp.factor_list(expr,modulus=2)[1]
    degs=[];blocks=[]
    for f,e in fl:
        f=sp.Poly(f,x,modulus=2);d=f.degree();a=int(e)
        degs += [d]*a
        # reverse
        co=f.all_coeffs(); rev=sp.Poly(co[::-1],x,modulus=2).monic()
        sr=(rev==f.monic())
        blocks.append((d,a,'S' if sr else 'P'))
    return tuple(sorted(degs)),tuple(sorted(blocks))
def need_all(h,H,Nmax=70):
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
rows=[]
for h in range(2,15):
    for mask in range(1<<(h//2)):
        H=1|(1<<h)
        for i in range(1,h//2+1):
            if (mask>>(i-1))&1:
                H|=1<<i
                if i!=h-i:H|=1<<(h-i)
        degs,blocks=factor_struct(h,H);nd=need_all(h,H)
        rows.append((h,H,degs,blocks,nd))
# group by degree multiset only
for keyname,keyidx in [('degs',2),('blocks',3)]:
    g=defaultdict(list)
    for r in rows:g[r[keyidx]].append(r)
    badgroups=0;examples=[]
    for k,v in g.items():
        if len(v)>=2:
            needs=sorted(set(z[4] for z in v))
            if len(needs)>1:
                badgroups+=1
                if len(examples)<15:examples.append((k,[(z[0],hex(z[1]),z[4],z[3]) for z in v[:8]]))
    print('GROUP BY',keyname,': groups with >=2 members and >1 need:',badgroups)
    for e in examples[:8]:print('  ',e)
# examples of groups same degree multiset
print('--- sample collisions by degs:')
for k,v in list((lambda g:g)(defaultdict(list)).items()):pass
g=defaultdict(list)
for r in rows:g[r[2]].append(r)
shown=0
for k,v in g.items():
    if len(v)>=2:
        needs=sorted(set(z[4] for z in v))
        if len(needs)>1 and shown<10:
            print(k,[(z[0],hex(z[1]),z[4],z[3]) for z in v]);shown+=1
