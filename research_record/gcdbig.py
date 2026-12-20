import sympy as sp
def deg(a):return a.bit_length()-1
def star(a,D):
 # fast reversal via string
 return int(bin(a)[2:].zfill(D+1)[::-1],2)
def gcdp(a,b):
 while b:
  db=deg(b)
  while a and deg(a)>=db:a^=b<<(deg(a)-db)
  a,b=b,a
 return a
ps=list(sp.primerange(3,20000))
mx=(0,None);vals=[];larges=[]
for m in range(9,1001):
 C=sum(1<<((p-3)//2) for p in ps[:m-1]); D=deg(C); H=gcdp(C,star(C,D)); h=deg(H)
 if h>mx[0]:mx=(h,m);print('new max',h,'at',m)
 if h>20:larges.append((m,h))
 vals.append(h)
print('max',mx,'num>20',len(larges),'>20',larges[:100]);print('last vals',vals[-20:])
