import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
S=shifted_exponents(29);n=len(S);D=max(S);t=step_point(29);rows=rows_all(S,D);K=bset(S,t)
ns=nullspace([rows[k] for k in K],n)
print(D,t,len(ns),[v.bit_count() for v in ns])
for v in ns:
 bad=[k for k in K if (rows[k]&v).bit_count()&1]
 print('bad',len(bad),bad[:10])
