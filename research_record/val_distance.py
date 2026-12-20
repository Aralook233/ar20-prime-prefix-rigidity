import sympy as sp
from collections import Counter,defaultdict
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
ps=list(sp.primerange(3,50000))
dist=Counter();firstby=Counter();survivors=[]
for m in range(9,501):
 A=sum(1<<((p-3)//2) for p in ps[:m-1]);D=deg(A);H=gcdp(A,star(A,D));h=deg(H);A0=divp(A,H)
 allowed=[t for t in range(1,h//2+1) if A>>t&1 and A>>(D-t)&1]
 for t in allowed:
  # enumerate G with val t: support symmetric, min=t. requires bit t=1 and bits<t=0. variables middle i=t+1..floor(h/2)
  free=h//2
  # Use masks over free indices t..free; force t included
  # enumerate all symmetric G val t
  for mask in range(1<<max(0,free-t)):
   G=1<<t
   if t!=h-t:G^=1<<(h-t)
   for j in range(1,free-t+1):
    i=t+j
    if mask>>(j-1)&1:
     G^=1<<i
     if i!=h-i:G^=1<<(h-i)
   K=mul(A0,G);v=K&~A
   if not v:survivors.append((m,h,t,bin(G)))
   else:
    fb=(v&-v).bit_length()-1;dist[fb-t]+=1;firstby[(t,fb-t)]+=1
print('survivors',survivors[:10],len(survivors))
print('distance counts',dist)
print('common (t,d)',firstby.most_common(40))
