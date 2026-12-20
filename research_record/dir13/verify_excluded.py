import sympy as sp, time
x=sp.symbols('x')
P=list(sp.primerange(3,sp.prime(30000)+1))
Ds=[(q-3)//2 for q in P]
Dmax=Ds[-1]
print('Dmax',Dmax,'nprimes',len(P))
def bitpoly(poly):
    p=sp.Poly(poly,x,modulus=2)
    cs=p.all_coeffs()[::-1]
    return sum(int(c)%2<<i for i,c in enumerate(cs))
def xtime(a,f):
    a<<=1
    if a>>(f.bit_length()-1): a^=f
    return a
tests=[9,25,27,45,49,75,81,99,121,125,135,147,153,169,175,189,207,225,243]
for T in tests:
    cy=sp.cyclotomic_poly(T,x)
    fc=sp.factor_list(cy, modulus=2)[1]
    print('T',T,'phi',sp.totient(T),'nfac',len(fc),'degs',[sp.Poly(f,x,modulus=2).degree() for f,e in fc],flush=True)
    for fe,mult in fc:
        f=bitpoly(fe); t=f.bit_length()-1
        # build px sequentially and accumulate at prime indices
        px=0; # px will be X^n mod f for current n
        # easiest build list for required prime n
        need=set(Ds)
        res=0; hits=[]
        cur=1
        for n in range(Dmax+1):
            if n in need:
                res ^= cur
                # identify q from n: q=2n+3 ; its m index = number of primes <=q
                # do after determining
                # check at this point
            cur=xtime(cur,f)
        # need matching m: easier redo accumulate list
        vals=[]; cur=1
        for n in range(Dmax+1):
            if n in need: vals.append((n,cur))
            cur=xtime(cur,f)
        res=0
        for j,(n,v) in enumerate(vals):
            res ^= v
            m=j+2 # odd primes index: q=3 -> m=2
            if m>=9 and res==0: hits.append(m)
        print('   deg',t,'hits',hits[:20],'count',len(hits),flush=True)
