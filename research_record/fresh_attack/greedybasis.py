import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
for m in [30,31,32,35,40,100]:
 S=shifted_exponents(m);n=len(S);D=max(S);t=step_point(m);rows=rows_all(S,D);K=bset(S,t)
 basis={}; chosen=[]
 for k in K:
  r=rows[k];orig=k
  while r:
   p=r.bit_length()-1
   if p in basis:r^=basis[p][0]
   else:basis[p]=(r,orig);chosen.append((orig,p));break
 print('m',m,'n',n,'D',D,'g',t-D,'chosen',chosen)
