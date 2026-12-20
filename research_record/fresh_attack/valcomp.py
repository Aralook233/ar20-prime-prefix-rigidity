def v1(U):
 for j in range(max(U).bit_length()+4):
  if sum(1 for i in U if (i&j)==j)%2:return j
S=list(range(0,54))
W=[0,1,2,7,14,17,25,28,34,35,47,49,52,53]
# actual S29 compute
import sys
sys.path.insert(0,r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import shifted_exponents
S=shifted_exponents(29);Wc=[s for s in S if s not in W];C=[5,7,8,13,25,29,32,34,38,47,49,53]
print('S29',v1(S),'Wc',v1(Wc),'C',v1(C),'B val',v1([s-2 for s in C]))
