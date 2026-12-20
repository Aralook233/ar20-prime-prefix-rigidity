import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

def pivot_positions(rows):
    basis = {}
    pos = []
    for idx,r in enumerate(rows,1):
        x=r
        while x:
            p=x.bit_length()-1
            if p in basis: x^=basis[p]
            else:
                basis[p]=x; pos.append(idx); break
    return pos

for m in range(9, 51):
    S=S_of_m(m); n=len(S); D=S[-1]
    rows=rows_of_S(S,D)
    pp=pivot_positions(rows)
    # how far in k do we need: max pivot
    print(f"m={m} n={n} D={D} pivots({len(pp)})={pp}  missing_k={[k for k in range(1,pp[-1]+1) if k not in set(pp)]}")
