import json,sys
sys.path.insert(0,r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import *
def bitpoly(S):
 v=0
 for s in S:v^=1<<s
 return v
def deg(v):return v.bit_length()-1
def mod(a,b):
 db=deg(b)
 while a and deg(a)>=db:a^=b<<(deg(a)-db)
 return a
def gcd(a,b):
 while b:a,b=b,mod(a,b)
 return a
def rev(v,D):
 return sum(1<<(D-i) for i in range(D+1) if (v>>i)&1)
cert=json.load(open(r'F:\GoldBach\markel-lean\ar20_work\dir21\counterexample_certificate.json'))
S=cert['S'];D=max(S);A=bitpoly(S);g=gcd(A,rev(A,D))
print('D2309',D,'h',deg(g),'gcd',bin(g))
for m in [29,30,31,40,100,500]:
 S=shifted_exponents(m);D=max(S);A=bitpoly(S);h=gcd(A,rev(A,D));print('m',m,'D',D,'h',deg(h))
