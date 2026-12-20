import sympy as sp, re, time
x=sp.symbols('x')
base=r'F:\GoldBach\markel-lean\ar20_work\dir1'
H={}
for l in open(base+r'\hvals_30000.txt'):
    m,h=map(int,l.split()); H[m]=h
hi=[m for m,h in H.items() if h>=12]
print('hi count',len(hi))
P=list(sp.primerange(3,sp.prime(30000)+1))
assert len(P)==30000-1, len(P)
print('p_last',P[-1])
def pmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
    return r
def pmod(a,f):
    df=f.bit_length()-1
    while a and a.bit_length()-1>=df: a^=f<<(a.bit_length()-1-df)
    return a
def ppowmod(a,e,f):
    r=1
    while e:
        if e&1: r=pmod(pmul(r,a),f)
        a=pmod(pmul(a,a),f); e>>=1
    return r
Ncache={}
def order(f,t):
    # factor 2^t-1
    N=(1<<t)-1; fs=sp.factorint(N); o=N
    for p in fs:
        while o%p==0 and ppowmod(2,o//p,f)==1: o//=p
    return o
def pstr(f):
    return str(sp.Poly(sum(((f>>i)&1)*x**i for i in range(f.bit_length())),x,modulus=2).as_expr())
def factor_H(m):
    A=sum(1<<((p-3)//2) for p in P[:m-1]); D=A.bit_length()-1
    # reciprocal
    B=0
    for i in range(D+1):
        if (A>>i)&1: B|=1<<(D-i)
    a=A;b=B
    while b:
        db=b.bit_length()-1
        while a and a.bit_length()-1>=db: a^=b<<(a.bit_length()-1-db)
        a,b=b,a
    hh=a.bit_length()-1
    return a,hh
out=open(r'F:\GoldBach\markel-lean\ar20_work\dir13\factor_high12.txt','w')
t0=time.time()
for ii,m in enumerate(hi):
    g,hh=factor_H(m)
    assert hh==H[m],(m,hh,H[m])
    fac=sp.factor_list(sum(((g>>i)&1)*x**i for i in range(g.bit_length())),modulus=2)
    ss=[]
    for f,e in fac[1]:
        Pp=sp.Poly(f,x,modulus=2); t=Pp.degree(); fi=sum(int(c)%2<<i for i,c in enumerate(Pp.all_coeffs()[::-1]))
        T=order(fi,t); sr=0
        for i in range(t+1):
            if (fi>>i)&1: sr|=1<<(t-i)
        tr=(fi>>(t-1))&1
        ss.append((t,int(e),T,sr==fi,tr,str(f)))
    out.write(repr((m,H[m],ss))+'\n'); out.flush()
    if ii%20==0: print(ii,m,H[m],'t',round(time.time()-t0,1),flush=True)
out.close(); print('done',round(time.time()-t0,1))


