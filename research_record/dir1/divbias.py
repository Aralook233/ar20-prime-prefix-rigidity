# For random A=1+XU(X^3)+X^2V(X^3) with free uniform bits on non-multiple-of-3 positions,
# compute probability that a given monic squarefree polynomial g (const 1) divides A.
# The set of residues A mod g is an affine subspace 1 + W, W=span{X^{3j+1}, X^{3j+2} mod g}.
# rank via bitset Gaussian elimination over F2.
def polymod(a,g):
    dg=g.bit_length()-1
    while a.bit_length()-1>=dg:
        a^=g<<(a.bit_length()-1-dg)
    return a
def rank(vecs):
    basis={}
    r=0
    for v in vecs:
        x=v
        while x:
            p=x.bit_length()-1
            if p in basis: x^=basis[p]
            else:
                basis[p]=x;r+=1;break
    return r
def prob_div(g):
    dg=g.bit_length()-1
    # generate X^{3j+1}, X^{3j+2} mod g for j up to enough: j=0..dg (then periodic span stabilizes)
    vecs=[]
    for j in range(dg+1):
        e=3*j+1
        if e<=dg+2*dg: pass
        vecs.append(polymod(1<<(3*j+1),g))
        vecs.append(polymod(1<<(3*j+2),g))
    r=rank(vecs)
    # 1 in span?
    basis={}
    for v in vecs:
        x=v
        while x:
            p=x.bit_length()-1
            if p in basis: x^=basis[p]
            else: basis[p]=x;break
    x=1
    while x:
        p=x.bit_length()-1
        if p in basis: x^=basis[p]
        else: return None, r  # inconsistent (no probability)
    return 2.0**(-r), r

# enumerate irreducible polys over F2 by degree up to 10 using factor test via brute (small)
def poly_mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
    return r
def poly_gcd(a,b):
    while b: a,b=b,polymod(a,b)
    return a
def is_irred(g):
    n=g.bit_length()-1
    if n==0:return False
    # g | X^{2^n}+X and gcd(g, X^{2^{n/p}}-X)=1 for prime p|n
    x=2
    # compute x^{2^k} mod g iteratively
    def xpow2mod(k,g):
        x=2
        for _ in range(k): x=polymod(poly_mul(x,x),g)
        return x
    if xpow2mod(n,g)!=polymod(2,g): return False
    # factor n
    fac=[];t=n;p=2
    while p*p<=t:
        if t%p==0:
            fac.append(p)
            while t%p==0:t//=p
        p+=1
    if t>1:fac.append(t)
    for p in fac:
        if poly_gcd(g, xpow2mod(n//p,g)^polymod(2,g))!=1: return False
    return True

for k in range(1,11):
    irr=[g for g in range((1<<k)+1,(1<<(k+1))) if (g&1) and is_irred(g)]
    sr=[]
    for g in irr:
        rev=int(bin(g)[2:].zfill(k+1)[::-1],2)
        if rev==g: sr.append(g)
    # self-recip
    for g in sr:
        pr,r=prob_div(g)
        print('selfrec deg',k,'g',bin(g),'rank',r,'prob',pr,'random',2.0**(-k))
    # pairs
    seen=set()
    for g in irr:
        if g in seen: continue
        rev=int(bin(g)[2:].zfill(k+1)[::-1],2)
        if rev==g: continue
        seen.add(g);seen.add(rev)
        # both divide iff g*rev divides (coprime distinct irreducibles)
        gh=poly_mul(g,rev)
        pr,r=prob_div(gh)
        print('pair deg',k,'g',bin(g),'rank',r,'prob',pr,'random',2.0**(-2*k),'bias', (pr/2.0**(-2*k) if pr else None))


