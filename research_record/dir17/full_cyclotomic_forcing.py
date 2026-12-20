# Test whether the map Q -> (forced coefficients of Phi_T*Q) is invertible
# for odd T; i.e. whether Phi_T | C_T alone fixes all non-unit coefficients.
import sympy as sp, sys
from sympy import symbols, Poly, cyclotomic_poly
x=sp.symbols('x')

def poly_to_int(expr):
    p=Poly(expr,x,modulus=2); cs=p.all_coeffs()[::-1]
    return sum((int(c)%2)<<i for i,c in enumerate(cs))

def parity_fixed(T):
    phi=int(sp.totient(T)); s=T-phi
    # forced positions: j with gcd(2j+3,T)>1
    forced_pos=[j for j in range(T) if sp.gcd(2*j+3,T)>1]
    assert len(forced_pos)==s
    ph=poly_to_int(cyclotomic_poly(T,x))
    # rows: for each forced j, coefficients (in F2) of y^j in Phi*y^u, u=0..s-1
    rows=[]
    for j in forced_pos:
        mask=0
        for u in range(s):
            # coefficient of y^{j} in y^u Phi is bit (j-u) of ph
            if j-u>=0 and ((ph>>(j-u))&1): mask |= 1<<u
        rows.append(mask)
    # rank over F2
    basis={}
    for row in rows:
        r=row
        while r:
            p=r.bit_length()-1
            if p in basis: r^=basis[p]
            else: basis[p]=r; break
    rank=len(basis)
    # solve for Q given forced rhs (forced value 1 at j where 2j+3 divides T prime = actually prime divisor; else0)
    primes=list(sp.factorint(T))
    rhs=[]
    for j in forced_pos:
        q=2*j+3
        rhs.append(1 if q in primes else 0)
    # solve system using elimination with rhs appended
    n=s
    aug=[rows[i] | (rhs[i]<<n) for i in range(s)]
    piv={}
    for row in aug:
        r=row
        while r & ((1<<n)-1):
            p=(r&((1<<n)-1)).bit_length()-1
            if p in piv: r^=piv[p]
            else: piv[p]=r; break
        # if no variable bits and rhs=1 -> inconsistent
    inconsistent=False
    for row in aug:
        r=row
        for p,pr in piv.items(): pass
    # detect inconsistency by reduction
    for row in aug:
        r=row
        while True:
            v=r&((1<<n)-1)
            if v==0:
                if (r>>n)&1: inconsistent=True
                break
            p=v.bit_length()-1
            if p in piv: r^=piv[p]
            else: break
    if inconsistent: return rank,s,None,None
    if rank<s: return rank,s,'rankdef',None
    # back solve unique: get RREF
    piv2=sorted(piv,reverse=True)
    for p in piv2:
        rp=piv[p]
        for q in list(piv):
            if q!=p and ((piv[q]>>p)&1): piv[q]^=rp
    Q=0
    for p,r in piv.items():
        if (r>>n)&1: Q|=1<<p
    return rank,s,Q.bit_count()&1,None

if __name__=='__main__':
    Ts=[int(a) for a in sys.argv[1:]] or list(range(3,100,2))
    for T in Ts:
        rank,s,par,extra=parity_fixed(T)
        print(f'T={T:4d} phi={int(sp.totient(T)):4d} s={s:3d} rank={rank:3d} Q_parity={par} {extra or ""}')
