import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
for q in [2,3,5,7]:
 bad={r:[] for r in range(q)}
 thresholds={r:10**9 for r in range(q)}
 for m in range(30,151):
  S=shifted_exponents(m);n=len(S);D=max(S);t=step_point(m);rows=rows_all(S,D);K=bset(S,t)
  for r in range(q):
   rr=rank_rows([rows[k] for k in K if k%q==r])
   thresholds[r]=min(thresholds[r],rr-(n-1))
   if rr<n-1:bad[r].append(m)
 print('q',q,{r:(len(bad[r]),bad[r][:12],thresholds[r]) for r in range(q)})
