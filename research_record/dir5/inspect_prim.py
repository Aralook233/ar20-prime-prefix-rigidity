import sympy as sp
from sympy import symbols, Poly, factor_list
x=symbols('x')
def poly(v): return sum(x**i for i in range(v.bit_length()) if (v>>i)&1)
def fac(v):
    if v==0: return '0'
    fl=factor_list(poly(v), modulus=2)[1]
    return ' * '.join('(%s)^%d'%(sp.Poly(f,x,modulus=2).as_expr(),e) for f,e in fl)
pairs=[(12,0x1249,0x6ac,26),(12,0x1fbf,0xdf6,37),(12,0x1aeb,0xe4e,36),(12,0x19f3,0xa0,26),(16,0x1b39b,0xaaaa,36),(18,0x7b26f,0x35dd6,37),(28,0x1169b2d1,0xaf9f3ea,56)]
for h,H,G,F in pairs:
    t=(G&-G).bit_length()-1
    U=G>>t
    print('='*70)
    print('h=%d H=%x G=%x t=%d h\'=%d U=%x F=%d 2F+3=%d fac=%s'%(h,H,G,t,h-2*t,U,F,2*F+3,sp.factorint(2*F+3)))
    print(' H =',fac(H))
    print(' U =',fac(U))
    print(' G =',fac(G))
    print(' H(1)=%d U(1)=%d'%(sum((H>>i)&1 for i in range(h+1))%2, sum((U>>i)&1 for i in range(h-2*t+1))%2))
    # E support up to F+10: compute A0
    N=F+20
    a=[1 if sp.isprime(2*n+3) else 0 for n in range(N+1)]
    a0=[0]*(N+1)
    hc=[(H>>i)&1 for i in range(h+1)]
    for n in range(N+1):
        s=a[n]
        for i in range(1,min(h,n)+1):
            if hc[i]: s^=a0[n-i]
        a0[n]=s
    g=[(G>>i)&1 for i in range(h+1)]
    E=[sum(a0[n-j]*g[j] for j in range(0,min(n,h)+1))%2 for n in range(N+1)]
    supp=[n for n in range(N+1) if E[n]]
    print(' supp(E) first: ',supp[:40])
    print(' composite positions in supp: ',[n for n in supp if a[n]==0])
    # first nonzero E after h?
    print(' E coeff at primes up to F:',[(n,E[n],a[n]) for n in range(0,F+2) if E[n]])
    # check palindromy of U
    hu=h-2*t
    print(' U pal?', all(((U>>i)&1)==((U>>(hu-i))&1) for i in range(hu+1)))
