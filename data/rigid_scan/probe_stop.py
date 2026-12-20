import sys,time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\boundhunt')
from pmlib import *
PR,D,t,S=build_prefixes(5000)
for m in [1000,2000,3000,5000]:
    Sm=S[m]; n=len(Sm); Dm=Sm[-1]; rows=rows_all(Sm)
    b={}; cnt=0; t0=time.time(); reached=None
    for k in range(1,Dm+1):
        r=rows[k]; cnt+=1
        while r:
            p=r.bit_length()-1
            if p in b: r^=b[p]
            else:
                b[p]=r; break
        if len(b)==n-1: reached=k; break
    print('m',m,'n',n,'D',Dm,'target',n-1,'rank',len(b),'reached_k',reached,'rows_processed',cnt,'time',round(time.time()-t0,2),flush=True)
