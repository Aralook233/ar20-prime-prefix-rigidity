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
def kernel_basis(A):
 D=deg(A);B={};nulls=[]
 for i in range(D+1):
  e=1<<i;img=mul(e,star(A,D))^mul(star(e,D),A);comb=1<<i
  while img:
   p=deg(img)
   if p in B:bi,bc=B[p];img^=bi;comb^=bc
   else:B[p]=(img,comb);break
  if not img:nulls.append(comb)
 return nulls
ps=list(sp.primerange(3,20000));m=800;A=sum(1<<((p-3)//2) for p in ps[:m-1]);D=deg(A);H=gcdp(A,star(A,D));h=deg(H);A0=divp(A,H)
print('D',D,'h',h,'H',hex(H))
ns=kernel_basis(A);print('dim',len(ns))
sols=[0]
for b in ns:sols += [x^b for x in sols]
Hpts=[0,3,6,9,11,16]
cand=[E for E in sols if E and all((E>>q)&1==0 for q in Hpts)]
print('num vanish',len(cand))
E=cand[0]; print('deg',deg(E),'val',(E&-E).bit_length()-1,'wt',bin(E).count('1'),'subset',E&~A==0,'firstbad',((E&~A)&-(E&~A)).bit_length()-1)
# F = E/A0
F=divp(E,A0);print('F deg',deg(F),'val',(F&-F).bit_length()-1,'Fstar?',star(F,h)==F)
G=H^F
K=mul(A0,G);print('K=A+E deg',deg(K),'val',(K&-K).bit_length()-1,'wt',bin(K).count('1'),'firstbad',((K&~A)&-(K&~A)).bit_length()-1)
# list initial supports of F,G and first zeros A
print('F support first', [i for i in range(40) if F>>i&1])
print('G support first', [i for i in range(40) if G>>i&1])
print('K first support', [i for i in range(60) if K>>i&1])
print('A support <=60', [i for i in range(60) if A>>i&1])
