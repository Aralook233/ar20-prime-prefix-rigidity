import sympy as sp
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
for m in range(10,301):
 A=sum(1<<((p-3)//2) for p in ps[:m-1]);D=deg(A);H=gcdp(A,star(A,D));h=deg(H);A0=divp(A,H)
 mins=[]; cnt=0
 for mask in range(1<<(h//2+1)):
  G=0
  for i in range(h//2+1):
   if mask>>i&1:
    G^=1<<i
    if i!=h-i:G^=1<<(h-i)
  if not G or G==H:continue
  K=mul(A0,G);v=K&~A
  if v: mins.append((v&-v).bit_length()-1);cnt+=1
  else: print('FOUND',m,h,bin(G))
 mn=min(mins) if mins else None
 if mn is not None and mn<30 or (m%10==0):print(m,'D',D,'h',h,'minbad',mn,'dist',D-mn if mn is not None else None)
