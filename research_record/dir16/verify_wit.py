import sys
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir16')
from core16 import *
h,N=26,56;m=13
a=a_seq(N+1);Z=[n for n in range(N+1) if a[n]==0]
for H,kind in [(0x5ceab9d,'loop'),(0x4de03d9,'coloop')]:
    rows=rows_for(h,H,N,a)
    print(hex(H),kind,'row31=',hex(rows[31]),'rank all=',rank_on_index(rows,Z),'rank minus31=',rank_on_index(rows,[n for n in Z if n!=31]))
