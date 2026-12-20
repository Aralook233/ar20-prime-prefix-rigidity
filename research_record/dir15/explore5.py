import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

J=12
for m in range(9, 61):
    S=S_of_m(m); n=len(S); D=S[-1]
    rows=rows_of_S(S,D)
    Sset=set(S)
    line=[f"m={m} n={n} D={D}"]
    for j in range(0,J):
        if m+j > 300: break
        Tj=S_of_m(m+j)[-1]
        # rows excluded: k in [1,D] with Tj-k in S
        keep=[k for k in range(1,D+1) if (Tj-k) not in Sset]
        r=rank_rows([rows[k-1] for k in keep])
        line.append(f"{j}:{r}{'*' if r<n-1 else ''}")
    print(' '.join(line))
