import sys,itertools
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *

def support_from_wm(rows,D,wm):
    out=0
    for k in range(1,D+1):
        if (rows[k]&wm).bit_count()&1:out|=1<<k
    return out

for m in [30,31,32]:
    S=shifted_exponents(m);D=max(S);n=len(S);rows=rows_all(S,D);Sset=set(S)
    def is_sym(W):
      if not W:return True
      c=W[0]+W[-1]
      return all(c-x in W for x in W)
    mins={}
    for k in range(1,7):
      best=10**9;cntlow=0;cntnonsymlow=0;ex=None
      for inds in itertools.combinations(range(n),k):
        wm=sum(1<<i for i in inds); w=support_from_wm(rows,D,wm).bit_count()
        if w<best:best=w;ex=[S[i] for i in inds]
        if w<=n:
          cntlow+=1
          if not is_sym([S[i] for i in inds]):cntnonsymlow+=1
      print('m',m,'k',k,'min',best,'<=n count',cntlow,'nonsymmetric <=n',cntnonsymlow,'ex',ex)
