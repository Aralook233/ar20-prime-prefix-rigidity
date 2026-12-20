import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

NMAX = 300
for m in range(9, NMAX+1):
    S = S_of_m(m); n = len(S); D = S[-1]
    rows = rows_of_S(S, D)
    full = rank_rows(rows)
    # candidate fixed row sets
    r_nm1 = rank_rows(rows[:max(0,n-1)])
    r_n   = rank_rows(rows[:n])
    r_np2 = rank_rows(rows[:n+2])
    # next
    Sn = S_of_m(m+1); Dn = Sn[-1]
    U = [q for q in S if Dn - D <= q <= D-1]
    B = [k for k in range(1, D+1) if (Dn - k) not in set(S)]
    rB = rank_rows([rows[k-1] for k in B])
    # modified matrix for W kernel: rows r_q (q in U): d_{Dn-q}+e_q ; e_q (q in T); d_k k in B
    T = [q for q in S if q < Dn - D]
    pos = {q:i for i,q in enumerate(S)}
    Wrows = [rows[k-1] for k in B]
    for q in T: Wrows.append(1 << pos[q])
    for q in U: Wrows.append(rows[Dn-q-1] ^ (1 << pos[q]))
    rW = rank_rows(Wrows)
    print(f"m={m:3d} n={n:3d} D={D:4d} Dnext={Dn:4d} gap={Dn-D:2d} rank={full:3d} r[1..n-1]={r_nm1:3d} r[1..n]={r_n:3d} r[1..n+2]={r_np2:3d} rB={rB:3d} rW={rW}/{n:3d} |T|={len(T)} |U|={len(U)}")
