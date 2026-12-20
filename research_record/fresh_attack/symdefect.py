import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
for m in [30,31,40,100,300,1000]:
 S=shifted_exponents(m);D=max(S);n=len(S);Sset=set(S);t=step_point(m);U=[s for s in S if t-s>=1 and t-s<=D]; E={t-s for s in U}
 rows=rows_all(S,D)
 best=[]
 for c in range(0,2*D+1):
  ov=sum(1 for x in S if c-x in Sset)
  if ov==0:continue
  W=[x for x in S if c-x in Sset and x<c-x]
  # if c even and c/2 in S, that point fixed; symmetric could include/exclude; choose exclude midpoint
  if not W:continue
  wm=0
  for x in W:wm^=1<<S.index(x)
  T=0
  for k in range(1,D+1):
   if (rows[k]&wm).bit_count()&1:T|=1<<k
  sz=T.bit_count(); bad=sum(1 for k in range(1,D+1) if (T>>k)&1 and k not in E)
  best.append((bad,sz,c,ov))
 best.sort()
 print('m',m,'n',n,'D',D,'t',t,'|E|',len(E),'best (bad,|T|,c,overlap)',best[:5])
