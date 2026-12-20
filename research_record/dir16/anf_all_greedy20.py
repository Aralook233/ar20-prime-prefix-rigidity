import sys,time,collections
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *
from minor_anf import tt_for_basis, anf_degree, factor_linear

h,N=20,56; m=h//2
a=a_seq(N+1); Z=[n for n in range(N+1) if a[n]==0]
allH=list(all_H(h)); perH=[rows_for(h,H,N,a) for H in allH]
nH=len(allH); full=(1<<nH)-1
freq={}
for rows in perH:
    basis={}; R=[]
    for n in Z:
        x=rows[n]
        while x:
            p=x.bit_length()-1; b=basis.get(p)
            if b is None: basis[p]=x; R.append(n); break
            x^=b
    freq[tuple(R)]=freq.get(tuple(R),0)+1
degs=collections.Counter(); facs=collections.Counter(); anyfac=0
t0=time.time()
for i,R in enumerate(freq):
    tt=tt_for_basis(perH,R,m); d=anf_degree(tt,m); f,cur=factor_linear(tt,m)
    degs[d]+=1; facs[len(f)]+=1
    if len(f)>0: anyfac+=1
    if i%10==0: print('done',i,round(time.time()-t0,1),flush=True)
print('h20 all greedy bases:',len(freq)); print('ANF degree histogram',dict(degs)); print('n_hyperplane_factors histogram',dict(facs))
