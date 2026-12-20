import sys,time,collections
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from conditioned import build, cell_common_basis
h,N=24,56; m=h//2
Z,data=build(h,N)
print('built',len(Z),len(data),flush=True)
for j in range(1,m+1):
    sts=[]
    for bit in [0,1]:
        cell=[it for it in data if ((it[0]>>j)&1)==bit]
        st,info=cell_common_basis(cell,Z,m,limit=3000000)
        sts.append((st,info if st!='NO' else ''))
    print('coeff',j,sts,flush=True)
