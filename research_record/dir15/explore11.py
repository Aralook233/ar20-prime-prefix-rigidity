import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

for m in range(9, 51):
    S=S_of_m(m); n=len(S); D=S[-1]; t=S_of_m(m+1)[-1]; Sset=set(S); S1set=set(S+[t])
    S1=S+[t]; n1=n+1
    rows1=rows_of_S(S1,t)  # rows d'_k, k=1..t, bitmask over S1 coords
    rows=rows_of_S(S,D)
    B=[k for k in range(1,D+1) if (t-k) not in Sset]
    rB=rank_rows([rows[k-1] for k in B])
    # base: embedded d_k for k in B
    base=[rows[k-1] for k in B]  # same bits (old coords 0..n-1), new col zero
    # tail rows: k=D+1..t
    tail=[rows1[k-1] for k in range(D+1,t+1)]
    r_tail=rank_rows(base+tail)
    # modified rows k in [1,D] where t-k in S
    mod=[rows1[k-1] for k in range(1,D+1) if (t-k) in Sset]
    r_all = rank_rows(base+tail+mod)
    r_mod=rank_rows(base+mod)
    # greedy number of rows beyond base to reach n
    basis={}
    for r in base:
        x=r
        while x:
            p=x.bit_length()-1
            if p in basis: x^=basis[p]
            else: basis[p]=x; break
    need=n-len(basis)
    order=[rows1[k-1] for k in range(D+1,t+1)]+[rows1[k-1] for k in range(1,D+1) if k not in set(B)]
    added=0
    for r in order:
        x=r
        while x:
            p=x.bit_length()-1
            if p in basis: x^=basis[p]
            else: basis[p]=x; added+=1; break
        if len(basis)==n: break
    print(m,n,D,t,'rB',rB,'deficit',n-1-rB,'r_tail',r_tail,'r_mod',r_mod,'r_all',r_all,'greedy_newrows_needed',added)
