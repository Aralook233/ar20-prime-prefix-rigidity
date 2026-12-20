import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

t0=time.time()
bad=[]; good=0
for m in range(9, 501):
    S=S_of_m(m); n=len(S); D=S[-1]; t=S_of_m(m+1)[-1]; ss=set(S)
    rows=rows_of_S(S,D)
    B=[k for k in range(1,D+1) if (t-k) not in ss]
    r=rank_rows([rows[k-1] for k in B])
    if r==n-1: good+=1
    else: bad.append((m,r,n-1))
    if m%50==0: print('m',m,'good',good,'bad',len(bad),'elapsed %.1f'%(time.time()-t0),flush=True)
print('FINAL 9..500 good',good,'bad list',bad,'elapsed %.1f'%(time.time()-t0),flush=True)
for m in [600,700,800,900,1000,1200,1500,2000,2500,3000]:
    S=S_of_m(m); n=len(S); D=S[-1]; t=S_of_m(m+1)[-1]; ss=set(S)
    rows=rows_of_S(S,D)
    B=[k for k in range(1,D+1) if (t-k) not in ss]
    r=rank_rows([rows[k-1] for k in B])
    print('SAMPLE m',m,'n',n,'D',D,'rB',r,'n-1',n-1,'OK' if r==n-1 else 'FAIL','elapsed %.1f'%(time.time()-t0),flush=True)
