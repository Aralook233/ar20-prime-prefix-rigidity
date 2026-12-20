import sympy as sp
from collections import Counter
ps=list(sp.primerange(3,20000))
def deg(a):return a.bit_length()-1
def star(a,D):return int(bin(a)[2:].zfill(D+1)[::-1],2)
def gcdp(a,b):
 while b:
  db=deg(b)
  while a and deg(a)>=db:a^=b<<(deg(a)-db)
  a,b=b,a
 return a
cnt=Counter();byh=Counter();examples=[]
for m in range(9,1001):
 A=sum(1<<((p-3)//2) for p in ps[:m-1]);D=deg(A);H=gcdp(A,star(A,D));h=deg(H)
 ts=[t for t in range(1,h//2+1) if (A>>t)&1 and (A>>(D-t))&1]
 for t in ts:cnt[t]+=1
 if ts:examples.append((m,h,ts))
print('t counts',cnt)
print('nonzero first examples',examples[:80])
