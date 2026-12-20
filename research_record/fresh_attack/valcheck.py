import sys,json
sys.path.insert(0,r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
def deg(v):return v.bit_length()-1
def modp(a,b):
 while a and deg(a)>=deg(b):a^=b<<(deg(a)-deg(b))
 return a
def v1(p):
 r=0
 while p and modp(p,3)==0:
  p=modp(p,3);r+=1
 return r if p else 999
def poly(ind):return sum(1<<i for i in ind)
def rev(v,D):return sum(1<<(D-i) for i in range(D+1) if (v>>i)&1)
cert=json.load(open(r'F:\GoldBach\markel-lean\ar20_work\dir21\counterexample_certificate.json'))
S=cert['S'];D=max(S);t=2330;g=t-D;W=cert['W0'];A=poly(S);B=poly([s-g for s in [68,73,77,82,2273,2278,2282,2287]])
R=B^rev(B,2*D)
print('D2309 v1 A W B R',v1(A),v1(poly(W)),v1(B),v1(R),'Rdeg',deg(R),'2D',2*D)
S=shifted_exponents(29);D=max(S);t=55;g=2;A=poly(S);W=poly([0,1,2,7,14,17,25,28,34,35,47,49,52,53]);C=poly([5,7,8,13,25,29,32,34,38,47,49,53]);B=C>>g
R=B^rev(B,2*D)
print('m29 v1 A W B R',v1(A),v1(W),v1(B),v1(R),'Rdeg',deg(R),'2D',2*D)
