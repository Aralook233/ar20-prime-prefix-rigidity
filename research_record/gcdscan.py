import sympy as sp
from collections import Counter
def star(a,D):
 r=0
 for i in range(D+1):
  if (a>>i)&1:r|=1<<(D-i)
 return r
def deg(a):return a.bit_length()-1
def gcdp(a,b):
 while b:
  db=deg(b)
  while a and deg(a)>=db:a^=b<<(deg(a)-db)
  a,b=b,a
 return a
ps=list(sp.primerange(3,5000))
for m in range(9,101):
 C=sum(1<<((p-3)//2) for p in ps[:m-1]); D=deg(C); H=gcdp(C,star(C,D));
 hd=deg(H); wt=bin(H).count('1')
 print(m,'D',D,'hdeg',hd,'hwt',wt,'H',H if hd<=16 else bin(H)[:40]+'...')
