import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

for m in range(9, 101):
    S=S_of_m(m); n=len(S); D=S[-1]; t=S_of_m(m+1)[-1]; Sset=set(S)
    rows=rows_of_S(S,D)
    B=[k for k in range(1,D+1) if (t-k) not in Sset]
    basis={}; K=None
    for k in B:
        x=rows[k-1]
        while x:
            p=x.bit_length()-1
            if p in basis: x^=basis[p]
            else: basis[p]=x; break
        if len(basis)==n-1: K=k; break
    # compare with n
    print(m,n,D,t,'K_Bprefix',K,'K-n',None if K is None else K-n,'K/D', None if K is None else round(K/D,3))
