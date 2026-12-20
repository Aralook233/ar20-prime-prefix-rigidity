import sympy as sp
from sympy import symbols, Poly, factor_list
x,y=symbols('x y')
def poly(v): return sum(x**i for i in range(v.bit_length()) if (v>>i)&1)
def pmul(a,b):
    r=0
    while b:
        lb=b&-b; i=lb.bit_length()-1; r^=a<<i; b^=lb
    return r
def fold(H,h):
    m=h//2
    # H = sum p_j x^(m-j) (x^2+1)^j
    rem=H; p=0
    for j in range(m,-1,-1):
        d=m+j
        if (rem>>d)&1:
            p|=1<<j
            # (fixed)
            # subtract x^(m-j)*(x^2+1)^j
            base=pmul(1,1)
            # compute (x^2+1)^j = sum binomial mod2 -> actually (1+x^2)^j
            t=1; cur=1
            # compute (1+x^2)^j via pmul repeatedly
            cur=1
            for _ in range(j): cur=pmul(cur,5)
            rem ^= cur<<(m-j)
    assert rem==0,(hex(rem))
    return p
def facy(v):
    if v==0:return '0'
    fl=factor_list(sum(y**i for i in range(v.bit_length()) if (v>>i)&1),modulus=2)[1]
    return ' * '.join('(%s)^%d'%(sp.Poly(f,y,modulus=2).as_expr(),e) for f,e in fl)
pairs=[(12,0x1fbf,0xdf6),(12,0x1249,0x6ac),(12,0x1aeb,0xe4e),(12,0x19f3,0xa0),(16,0x1b39b,0xaaaa),(18,0x7b26f,0x6fb0),(18,0x7b26f,0x35dd6),(18,0x4cd99,0x1dadc),(22,0x405d01,0x2a9caa),(22,0x527f25,0x3988ce),(28,0x1169b2d1,0xaf9f3ea)]
for h,H,G in pairs:
    m=h//2
    P=fold(H,h); Q=fold(G,h)
    print('='*60); print('h',h,'H',hex(H),'G',hex(G),'m',m)
    print(' P(y)=',hex(P),'deg',P.bit_length()-1,'factor:',facy(P))
    print(' Q(y)=',hex(Q),'deg',Q.bit_length()-1,'factor:',facy(Q))
    # gcd in y
    g=sp.gcd(sp.Poly(sum(y**i for i in range(P.bit_length()) if (P>>i)&1),y,modulus=2), sp.Poly(sum(y**i for i in range(Q.bit_length()) if (Q>>i)&1),y,modulus=2))
    print(' gcd(P,Q)=',g.as_expr(), ' P(0)=%d Q(0)=%d'%(P&1,Q&1))
