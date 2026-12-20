import sympy as sp
from sympy import symbols, Poly
x=symbols('x')
def deg(a):return a.bit_length()-1
def star(a,D):return int(bin(a)[2:].zfill(D+1)[::-1],2)
def gcdp(a,b):
 while b:
  db=deg(b)
  while a and deg(a)>=db:a^=b<<(deg(a)-db)
  a,b=b,a
 return a
ps=list(sp.primerange(3,5000))
def poly_int(a):return sum(sp.Integer((a>>i)&1)*x**i for i in range(deg(a)+1))
for m in list(range(9,40))+[50,60,67,89,189,352,414,800,866]:
 C=sum(1<<((p-3)//2) for p in ps[:m-1]);D=deg(C);H=gcdp(C,star(C,D))
 fac=sp.factor_list(Poly(poly_int(H),x,modulus=2))[1] if H!=1 else []
 print(m,'h',deg(H),'H',hex(H),'facdegs',[sp.degree(f,x) for f,mult in fac],'mults',[mult for f,mult in fac])
