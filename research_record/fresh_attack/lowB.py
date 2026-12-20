import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
bad=[]
for m in range(30,501):
 S=shifted_exponents(m);n=len(S);D=max(S);t=step_point(m);rows=rows_all(S,D)
 K=[k for k in bset(S,t) if 2*k<=D]
 r=rank_rows([rows[k] for k in K])
 if r<n-1:bad.append((m,n,D,len(K),r))
print('bad low-half P rows among 30..500:',len(bad),bad[:50])
