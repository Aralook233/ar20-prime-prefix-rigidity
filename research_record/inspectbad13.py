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
pref=[0,1,2,4,5,7,8,10];msk=13
A=sum(1<<i for i in pref)|(msk<<11);D=deg(A);H=gcdp(A,star(A,D));h=deg(H);A0=divp(A,H)
print('A',bin(A),'H',bin(H),'A0',bin(A0),'h',h)
for mask in range(1<<(h//2+1)):
 G=sum((1<<i) | ((1<<(h-i)) if i!=h-i else 0) for i in range(h//2+1) if mask>>i&1)
 if G and G!=H:
  K=mul(A0,G)
  if K&~A==0:print('bad G',bin(G),'K',bin(K),'weight',bin(K).count('1'))
