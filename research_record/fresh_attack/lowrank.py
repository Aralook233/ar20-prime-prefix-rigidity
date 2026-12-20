import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
for m in [30,40,100,300,1000]:
 S=shifted_exponents(m);n=len(S);D=max(S);rows=rows_all(S,D)
 print(m,n,D,rank_rows(rows[1:D//2+1]), rank_rows(rows[D//2+1:D+1]))
