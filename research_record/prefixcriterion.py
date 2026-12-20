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
def kernels(A):
 D=deg(A);B={};nulls=[]
 for i in range(D+1):
  e=1<<i;img=mul(e,star(A,D))^mul(star(e,D),A);comb=1<<i
  while img:
   p=deg(img)
   if p in B:bi,bc=B[p];img^=bi;comb^=bc
   else:B[p]=(img,comb);break
  if not img:nulls.append(comb)
 sols=[0]
 for b in nulls:sols += [x^b for x in sols]
 return [E for E in sols if E and E&~A==0]
pref=[0,1,2,4,5,7,8,10]
bad=[]
for extmask in range(1<<8):
 A=sum(1<<i for i in pref)|(extmask<<11)
 sols=kernels(A)
 if A not in sols or len(sols)>1:bad.append((extmask,[bin(E) for E in sols if E!=A]))
print('bad count',len(bad),'of',256)
for x in bad[:30]:print(x)
