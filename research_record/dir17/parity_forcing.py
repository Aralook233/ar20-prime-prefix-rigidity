# Forced-residue linear algebra for small odd T.
# c_j (j mod T) is the parity of primes q<=p with (q-3)/2 = j mod T.
# For m large (p >= all prime divisors of T): c_j=1 iff 2j+3 = ell for some ell|T,
# c_j=0 if gcd(2j+3,T)>1, otherwise free.
# For each irreducible factor f | Phi_T (orbits from sympy factorization) or
# reciprocal orbit-pair, solve the affine F2 system for c (forced coords fixed)
# with C = 0 mod f (or mod f*f*).  Record whether the total weight parity is
# constant among solutions, and which value(s) occur.
import sympy as sp, sys, itertools
from sympy import symbols, Poly, factor_list, cyclotomic_poly
x=sp.symbols('x')

def poly_to_int(expr):
    p=Poly(expr,x,modulus=2)
    cs=p.all_coeffs()[::-1]
    return sum((int(c)%2)<<i for i,c in enumerate(cs))

def pmod(a,f):
    df=f.bit_length()-1
    while a and a.bit_length()-1>=df:
        a ^= f<<(a.bit_length()-1-df)
    return a

def solve_linear(eqs, nfree):
    # eqs: list of (mask over nfree variables, rhs bit)
    # returns (consistent, particular_solution_int, nullspace_basis list of ints)
    n=nfree
    basis={}  # pivot -> (mask, rhs, comb?)  We'll do Gauss on augmented bit rows with RHS as extra bit at position n
    rows=[(m & ((1<<n)-1)) | (r<<n) for m,r in eqs]
    pivot_for={}
    for row in rows:
        r=row
        while True:
            v=r & ((1<<n)-1)
            if v==0:
                if (r>>n)&1: return False,None,None
                break
            p=v.bit_length()-1
            if p in pivot_for:
                r ^= pivot_for[p]
            else:
                pivot_for[p]=r
                break
    # back substitution? Just produce particular set free=0: solve pivot vars from low to high?
    # Do full RREF.
    piv=sorted(pivot_for, reverse=True)  # high pivot first; eliminate downward
    for p in piv:
        rp=pivot_for[p]
        for q in list(pivot_for):
            if q!=p and ((pivot_for[q]>>p)&1):
                pivot_for[q]^=rp
    # now each pivot row has pivot p and no other pivot columns (free cols allowed)
    free=[j for j in range(n) if j not in pivot_for]
    partic=0
    for p,r in pivot_for.items():
        if (r>>n)&1: partic |= (1<<p)
    nulls=[]
    for j in free:
        v=(1<<j)
        for p,r in pivot_for.items():
            if (r>>j)&1: v |= (1<<p)
        nulls.append(v)
    return True,partic,nulls

def analyze(T, verbose=False):
    # factor Phi_T mod 2
    phi=sp.Poly(cyclotomic_poly(T,x),x,modulus=2)
    fl=factor_list(phi,modulus=2)[1]
    facs=[]
    for fe,e in fl:
        fi=poly_to_int(fe.as_expr())
        t=fi.bit_length()-1
        facs.append(fi)
    # forced pattern for large m
    forced=[-1]*T
    primes=list(sp.factorint(T))
    for j in range(T):
        q=2*j+3
        if sp.gcd(q,T)==1: continue
        # forced by some prime
        if q in primes:
            forced[j]=1
        else:
            forced[j]=0
    free=[j for j in range(T) if forced[j]==-1]
    fidx={j:i for i,j in enumerate(free)}
    n=len(free)
    # orbit/pair partition of factors: determine reciprocal of factor
    # reciprocal f* of degree t: bits reversed
    def rev(f):
        t=f.bit_length()-1
        r=0
        for i in range(t+1):
            if (f>>i)&1: r|=1<<(t-i)
        return r
    def mul(a,b):
        r=0
        while b:
            if b&1:r^=a
            b>>=1;a<<=1
        return r
    seen=set(); groups=[]
    for f in facs:
        if f in seen: continue
        t=f.bit_length()-1
        fs=rev(f)
        if fs==f:
            groups.append([f]); seen.add(f)
        else:
            # find fs in facs
            assert fs in facs,(T,f)
            groups.append([f,fs]); seen.add(f); seen.add(fs)
    res=[]
    for g in groups:
        # product of polys in g
        prod=1
        for f in g: prod=mul(prod,f)
        # constraints C mod prod = 0: basis for y^j mod prod, t bits
        deg=prod.bit_length()-1
        # precompute y^j mod prod for j=0..T-1
        yp=[0]*T
        cur=1
        for j in range(T):
            yp[j]=pmod(cur,prod)
            cur<<=1
        # build equations over free vars
        # constant contribution from forced ones
        const=0
        for j in range(T):
            if forced[j]==1: const ^= yp[j]
        # each free var contributes yp[j]
        eqs=[]
        for b in range(deg):
            mask=0
            for i,j in enumerate(free):
                if (yp[j]>>b)&1: mask |= 1<<i
            rhs=((const>>b)&1)
            eqs.append((mask,rhs))
        ok,part,nulls=solve_linear(eqs,n)
        if not ok:
            res.append((tuple(g),None)); continue
        # weight parity of c = sum forced + sum free coords
        forced_w=sum(1 for v in forced if v==1)%2
        # weight parity linear functional on free: all ones
        def w(v): return (v.bit_count()&1)
        par0=forced_w ^ w(part)
        # check if w vanishes on all nulls
        vals={par0}
        if any(w(v)==1 for v in nulls): vals={0,1}
        res.append((tuple(g),vals))
    # overall possible weight parities over all groups that have solutions
    poss=set()
    for g,vals in res:
        if vals: poss|=vals
    return forced,n,res,poss

if __name__=='__main__':
    Ts=[int(a) for a in sys.argv[1:]] or list(range(3,80,2))
    for T in Ts:
        forced,n,res,poss=analyze(T)
        desc=[]
        for g,vals in res:
            d=g[0].bit_length()-1
            desc.append(f'deg{d}:{sorted(vals) if vals else None}')
        print(f'T={T:4d} phi={int(sp.totient(T)):4d} free={n:3d} groups={len(res):3d} possible_weight_parity={sorted(poss)}  '+ ' '.join(desc[:6]))
