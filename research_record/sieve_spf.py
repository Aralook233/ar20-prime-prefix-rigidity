import sympy as sp
from collections import Counter
def deg(a):return a.bit_length()-1
def star(a,D):return int(bin(a)[2:].zfill(D+1)[::-1],2)
def mul(a,b):
 r=0
 while b:
  if b&1:r^=a
  a<<=1;b>>=1
 return r
def gcdp(a,b):
 while b:
  db=deg(b)
  while a and deg(a)>=db:a^=b<<(deg(a)-db)
  a,b=b,a
 return a
def divp(a,b):
 q=0;db=deg(b)
 while a and deg(a)>=db:
  s=deg(a)-db;q^=1<<s;a^=b<<s
 assert a==0;return q
def spf(n):
 for p in [3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
  if n%p==0:return p
 return n
ps=list(sp.primerange(3,50000));Cnt=Counter();Maxp=0;examples=[]
for m in range(9,1001):
 A=sum(1<<((p-3)//2) for p in ps[:m-1]);D=deg(A);H=gcdp(A,star(A,D));h=deg(H);A0=divp(A,H);P=ps[m-2]
 for t in range(1,h//2+1):
  if not (A>>t&1 and A>>(D-t)&1):continue
  q0=2*t+3;Q=P-2*t;dl=1 if q0%3==1 else 2;dh=1 if Q%3==2 else 2
  for mask in range(1<<max(0,h//2-t)):
   G=1<<t | (1<<(h-t) if t!=h-t else 0)
   for j in range(1,h//2-t+1):
    i=t+j
    if mask>>(j-1)&1:
     G^=1<<i
     if i!=h-i:G^=1<<(h-i)
   E=mul(A0,G)
   if (E>>(t+dl)&1)==0 and (E>>(D-t-dh)&1)==0:
    v=E&~A
    if v:
     fb=(v&-v).bit_length()-1
     num=2*fb+3;pp=spf(num);Cnt[pp]+=1;Maxp=max(Maxp,pp)
     if len(examples)<20:examples.append((m,h,t,fb,'low' if fb<t+h else 'top',num,pp))
print('largest small spf',Maxp,'counts',Cnt)
print(examples)
