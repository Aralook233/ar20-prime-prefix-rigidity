import sys,time,collections
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from conditioned import build, cell_common_basis
h,N=22,56; m=h//2
Z,data=build(h,N)
print('built',len(Z))
for j in [2,3,5,11]:
    cell=[it for it in data if ((it[0]>>j)&1)==0]
    t0=time.time()
    st,info=cell_common_basis(cell,Z,m,limit=1500000)
    print('coeff',j,'cell0',st,info,'time',round(time.time()-t0,1), flush=True)
