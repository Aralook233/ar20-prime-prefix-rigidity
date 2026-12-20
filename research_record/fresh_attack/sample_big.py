import sys,time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
for m in [4000,5000,7500,10000]:
 t0=time.time(); S=shifted_exponents(m);n=len(S);D=max(S);t=step_point(m)
 rows=rows_all(S,D); K=bset(S,t);r=rank_rows([rows[k] for k in K])
 print('SAMPLE',m,'n',n,'D',D,'t',t,'|B|',len(K),'rB',r,'target',n-1,'OK' if r==n-1 else 'FAIL','time',round(time.time()-t0,2),flush=True)
