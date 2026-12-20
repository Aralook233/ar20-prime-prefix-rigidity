def v1(ind):
 U=list(ind)
 for j in range(max(U).bit_length()+2):
  if sum(1 for i in U if (i&j)==j)%2:return j
 return None
import sys,json
sys.path.insert(0,r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
cert=json.load(open(r'F:\GoldBach\markel-lean\ar20_work\dir21\counterexample_certificate.json'))
S=cert['S'];D=max(S);W=cert['W0'];B=[s-21 for s in [68,73,77,82,2273,2278,2282,2287]]
print('D2309 v1 A W B',v1(S),v1(W),v1(B),'v1 R should min?'); 
S=shifted_exponents(29);W=[0,1,2,7,14,17,25,28,34,35,47,49,52,53];C=[5,7,8,13,25,29,32,34,38,47,49,53];B=[s-2 for s in C]
print('m29 v1 A W B',v1(S),v1(W),v1(B))
