import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

for m in range(9, 101):
    S=S_of_m(m); n=len(S); D=S[-1]
    rows=rows_of_S(S,D); t=S_of_m(m+1)[-1]; Sset=set(S)
    def rk(K):
        K=[k for k in K if 1<=k<=D]
        return rank_rows([rows[k-1] for k in K])
    B=[k for k in range(1,D+1) if (t-k) not in Sset]
    res=dict(upper=rk(range(D//2+1,D+1)), lower=rk(range(1,D//2+1)),
             B=rk(B), Bupp=rk([k for k in B if k>D//2]), Blow=rk([k for k in B if k<=D//2]),
             Btop=rk([k for k in B if k>D-n]), Blast=rk([k for k in B if k>=D-2*n]))
    print(m,n,D,'n-1',n-1,res)
