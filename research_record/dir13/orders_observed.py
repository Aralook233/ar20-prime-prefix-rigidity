import re, sympy as sp
from collections import Counter
x=sp.symbols('x')
lines=open(r'F:\GoldBach\markel-lean\ar20_work\dir1\high_factorizations.txt').read().splitlines()
print('lines',len(lines))
rows=[]
for ln in lines:
    m=int(ln.split()[0]); h=int(re.search(r'h=(\d+)',ln).group(1)); H=int(re.search(r'H=(0x[0-9a-f]+)',ln).group(1),16)
    # factors list repr: [(deg, mult, 'poly'), ...]
    fs=eval(ln.split('factors=')[1])
    rows.append((m,h,H,fs))
def poly_int(poly):
    p=sp.Poly(poly,x,modulus=2)
    return sum(int(c)%2<<i for i,c in enumerate(p.all_coeffs()[::-1]))
def pmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
    return r
def pmod(a,f):
    df=f.bit_length()-1
    while a and a.bit_length()-1>=df:
        a^=f<<(a.bit_length()-1-df)
    return a
def ppowmod(a,e,f):
    r=1
    while e:
        if e&1: r=pmod(pmul(r,a),f)
        a=pmod(pmul(a,a),f); e>>=1
    return r
def ordroot(f,t):
    N=(1<<t)-1
    fs=sp.factorint(N)
    o=N
    for p in fs:
        while o%p==0 and ppowmod(2,o//p,f)==1:
            o//=p
    return o
def is_selfrec(f,t):
    # reciprocal = reverse of degree t
    r=0
    for i in range(t+1):
        if (f>>i)&1: r|=1<<(t-i)
    return r==f
allf={}
for m,h,H,fs in rows:
    for deg,mult,ps in fs:
        f=poly_int(ps); t=deg; assert f.bit_length()-1==t
        key=(f,t)
        if key not in allf:
            allf[key]=(ordroot(f,t), is_selfrec(f,t), ps, mult)
print('distinct factors',len(allf))
# order stats
oc=Counter(v[0] for v in allf.values())
print('orders sorted:',sorted(oc.items()))
print('where T == 2^t-1 (primitive):',sum(1 for (f,t),(T,sr,ps,mu) in allf.items() if T==(1<<t)-1),'of',len(allf))
print('max deg',max(t for f,t in allf))
# per degree order distribution
bydeg={}
for (f,t),(T,sr,ps,mu) in allf.items():
    bydeg.setdefault(t,Counter())[T]+=1
for t in sorted(bydeg): print('deg',t,'#',sum(bydeg[t].values()),'orders',dict(sorted(bydeg[t].items())))
# non primitive examples
print('nonprimitive:')
for (f,t),(T,sr,ps,mu) in sorted(allf.items(), key=lambda kv:(-kv[0][1],kv[1][0])):
    if T!=(1<<t)-1:
        print(' t',t,'T',T,'selfrec',sr,'mult',mu, ps)
