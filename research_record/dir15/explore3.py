import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

def data(m):
    S = S_of_m(m); return S

LIMIT = 500
print("m n D |B_m| |B_m cap B_{m+1}| rank_intersect =? n-1 ; rB_m ; rB_{m+1}")
for m in range(9, LIMIT):
    S = S_of_m(m); S1 = S_of_m(m+1); S2 = S_of_m(m+2)
    n=len(S); D=S[-1]; t=S1[-1]; t2=S2[-1]
    rows = rows_of_S(S,D)
    Sset=set(S); S1set=set(S1)
    Bm=[k for k in range(1,D+1) if (t-k) not in Sset]
    Bm1=[k for k in range(1,t+1) if (t2-k) not in S1set]
    inter=[k for k in Bm if k in set(Bm1)]
    r_inter=rank_rows([rows[k-1] for k in inter])
    rBm=rank_rows([rows[k-1] for k in Bm])
    # B_{m+1} restricted old rows (k<=D), compute rank in S' coordinates? just report count
    print(f"{m} {n} {D} |Bm|={len(Bm)} |inter|={len(inter)} r_inter={r_inter} (n-1={n-1}) rBm={rBm} |Bm1cap[1,D]|={len([k for k in Bm1 if k<=D])}")
