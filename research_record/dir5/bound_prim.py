import re,sympy as sp
from sympy import symbols,factor_list
x=symbols('x')
def poly(v): return sum(x**i for i in range(v.bit_length()) if (v>>i)&1)
def fac(v):
    if v==0: return '0'
    fl=factor_list(poly(v),modulus=2)[1]
    return ' * '.join('(%s)^%d'%(sp.Poly(f,x,modulus=2).as_expr(),e) for f,e in fl)
h=None; recs={}
for line in open('bscan_52.log'):
    m=re.match(r'h=(\d+) boundaryBadH=(\d+) primPairs=(\d+)',line)
    if m: h=int(m.group(1)); continue
    m=re.match(r'\s+H=([0-9a-f]+)',line)
    if not m: continue
    H=int(m.group(1),16)
    for gm in re.finditer(r'G=([0-9a-f]+) prim=1 t=(\d+) F=(\d+)',line):
        G=int(gm.group(1),16); t=int(gm.group(2)); F=int(gm.group(3))
        if t==0: continue
        recs.setdefault(h,[]).append((H,G,t,F))
for h in sorted(recs):
    if h>=12:
        print('='*60); print('h',h,'pairs(t>=1):',len(recs[h]))
        for H,G,t,F in recs[h]:
            U=G>>t
            print(' H=%x G=%x t=%d h\'=%d F=%d 2F+3=%s'%(H,G,t,h-2*t,F,sp.factorint(2*F+3)))
            print('   H=',fac(H))
            print('   U=',fac(U))
