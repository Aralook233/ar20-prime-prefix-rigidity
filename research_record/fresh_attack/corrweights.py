import sys, random
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *

def support_from_wm(rows, D, wm):
    out=0
    for k in range(1,D+1):
        if (rows[k]&wm).bit_count()&1: out|=1<<k
    return out

for m in [30,35,40,50,100,200,500]:
    S=shifted_exponents(m); D=max(S); n=len(S); rows=rows_all(S,D)
    best=10**9; bestinfo=None
    for i in range(n):
      for j in range(i+1,n):
        wm=(1<<i)|(1<<j)
        w=support_from_wm(rows,D,wm).bit_count()
        if w<best:best=w;bestinfo=('pair',S[i],S[j])
    for trial in range(1000):
      r=random.Random(trial)
      kk=r.choice([3,4,5,6,8,10])
      inds=r.sample(range(n),kk)
      wm=sum(1<<i for i in inds)
      w=support_from_wm(rows,D,wm).bit_count()
      if w<best:best=w;bestinfo=(kk,[S[i] for i in inds])
    print('m',m,'n',n,'D',D,'min_known',best,bestinfo)
