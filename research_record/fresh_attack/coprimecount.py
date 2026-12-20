import sys
sys.path.insert(0,r'F:\GoldBach\markel-lean\ar20_work\cegis')
from ar20core import shifted_exponents
def bit(S):return sum(1<<s for s in S)
def deg(v):return v.bit_length()-1
def mod(a,b):
 while a and a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
 return a
def gcd(a,b):
 while b:a,b=b,mod(a,b)
 return a
def rev(v,D):return sum(1<<(D-i) for i in range(D+1) if (v>>i)&1)
z=[]
for m in range(30,501):
 S=shifted_exponents(m);D=max(S);A=bit(S)
 if gcd(A,rev(A,D))==1:z.append(m)
print(len(z),'coprime among 471; first',z[:40])
