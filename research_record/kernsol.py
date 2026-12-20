import sympy as sp
ps=list(sp.primerange(3,100))
def deg(a):return a.bit_length()-1
def star(a,D):
 return sum(((a>>i)&1)<<(D-i) for i in range(D+1))
def mul(a,b):
 r=0
 while b:
  if b&1:r^=a
  a<<=1;b>>=1
 return r
def cols_kernel(C):
 D=deg(C);B={};nulls=[]
 for i in range(D+1):
  e=1<<i; img=mul(e,star(C,D))^mul(star(e,D),C); comb=1<<i
  while img:
   p=deg(img)
   if p in B:bi,bc=B[p];img^=bi;comb^=bc
   else:B[p]=(img,comb);break
  if not img:nulls.append(comb)
 return nulls
for m in [10,11,15,24]:
 C=sum(1<<((p-3)//2) for p in ps[:m-1]);D=deg(C);ns=cols_kernel(C);sols=[0]
 for n in ns:sols += [x^n for x in sols]
 print('m',m,'D',D,'dim',len(ns))
 for E in sols[1:]:
  print(' ', 'deg',deg(E),'val',(E&-E).bit_length()-1,'subset',E&~C==0,'missingfirst',((E&~C)&-(E&~C)).bit_length()-1 if E&~C else None,'E',bin(E) if D<20 else '')
