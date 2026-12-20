"""Even periodic filter relaxation WITH the finiteness/tail conditions.

v=R/(1+X^T), R T-periodic block, R even (r_i=r_{T-i}) and r_0=0.
We require E=A*v to have:
  * coefficients e_n=0 at every composite n <= L (so support only primes), and
  * coefficients e_n=0 at every n=L,...,L+T-1 (forcing E to be a polynomial
    of degree < L, hence all later coefficients zero).
This forgets only the exact G-relation R=GQ and Q|R.
"""
import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir4")
from gf2_util import prime_list

def rank_rows(rows):
    piv = {}
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in piv:
                r ^= piv[p]
            else:
                piv[p] = r
                break
    return len(piv)

ps = prime_list(300)
for m in (10,11,12,15,18,19,20,24,30,34,42,60):
    pm=ps[m-1]; L=(pm-3)//2
    S=set((p-3)//2 for p in ps[1:m])
    nulls=[]
    for T in range(1, min(2*L+2, 181)):
        nv=T//2
        if nv==0: continue
        rows=[]
        # n from 0..L+T-1; for n<L, only composite equations matter
        for n in range(L+T):
            if n < L and n in S: continue
            row=0
            for j in S:
                if j>n: continue
                k=(n-j)%T
                if k==0: continue
                idx=min(k,T-k)-1
                row ^= 1<<idx
            if row: rows.append(row)
        null=nv-rank_rows(rows)
        if null: nulls.append((T,null))
    print(f"m={m} L={L} T_with_null={nulls[:30]}{' ...' if len(nulls)>30 else ''} count={len(nulls)}")
