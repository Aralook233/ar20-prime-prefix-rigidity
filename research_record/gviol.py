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
ps=list(sp.primerange(3,20000))
for m in [15,20,24,60]:
 A=sum(1<<((p-3)//2) for p in ps[:m-1]);D=deg(A);H=gcdp(A,star(A,D));h=deg(H);A0=divp(A,H)
 # all G star_h
 Gs=[]
 for mask in range(1<<((h//2)+1)):
  # choose coefficients low positions 0..h//2 symmetric
  G=0
  for i in range(h//2+1):
   if (mask>>i)&1: G|=1<<i | (1<<(h-i)) if i!=h-i else 1<<i
  # above expression precedence maybe
  Gs.append(G)
 print('m',m,'D',D,'h',h,'A0wt',bin(A0).count('1'),'Hwt',bin(H).count('1'))
 rows=[]
 for G in Gs:
  if G==0:continue
  K=mul(A0,G); vb=K&~A
  t=(G&-G).bit_length()-1
  rows.append((t,deg(G),vb.bit_length()-1 if vb else None, bin(K).count('1'), ''.join(str(i) for i in range(min(h+2,30)) if G>>i&1)))
 rows.sort(key=lambda r:(r[0],r[2] if r[2] is not None else 99999))
 for r in rows:print(r)

