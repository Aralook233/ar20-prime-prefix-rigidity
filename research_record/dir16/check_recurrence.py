import sys,random
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *
h,N=20,40;m=10
a=a_seq(60);Z=[n for n in range(N+1) if a[n]==0]
H=0x104041
rows=rows_for(h,H,N,a)
Hb=[(H>>i)&1 for i in range(h+1)]
# extend rows with zeros for negative index: compute via full sequence n=0..N only
def row(n,j):
    return (rows[n]>>j)&1 if 0<=n<=N else None
ok=True
for n in range(0,N+1):
    for j in range(0,m+1):
        lhs=0
        for i in range(0,h+1):
            if i<=n and Hb[i]:
                lhs ^= (rows[n-i]>>j)&1
        rhs=(a[n-j] if n-j>=0 else 0) ^ ((a[n-h+j] if 0<=n-h+j and j<m else (a[n-m] if j==m and n-m>=0 else 0)))
        if j==m: rhs=(a[n-m] if n-m>=0 else 0)
        if lhs!=rhs:
            ok=False; print('mismatch',n,j,lhs,rhs); break
    if not ok: break
print('identity holds:',ok)
