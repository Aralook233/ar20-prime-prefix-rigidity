import sympy as sp, time
def deg(a):return a.bit_length()-1
def star(a,D):return int(bin(a)[2:].zfill(D+1)[::-1],2)
def mul(a,b):
 r=0
 while b:
  if b&1:r^=a
  b>>=1;a<<=1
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
ps=list(sp.primerange(3,250000))
print('primes',len(ps)); t0=time.time();mxh=0;found=[]
for m in range(10001,15001):
 A=sum(1<<((p-3)//2) for p in ps[:m-1]);D=deg(A);H=gcdp(A,star(A,D));h=deg(H);A0=divp(A,H)
 if h>mxh:mxh=h;print('m',m,'new h',h,'time',time.time()-t0)
 # enumerate G star_h via generator low bits
 free=h//2
 base=[None]*(free+1)
 # for each free i< h-i choose both; middle choose single
 cnt=0
 bad=False
 for mask in range(1<<(free+1)):
  G=0
  for i in range(free+1):
   if (mask>>i)&1:
    G ^= (1<<i)
    if i!=h-i: G ^= 1<<(h-i)
  cnt+=1
  K=mul(A0,G)
  if G and K & ~A ==0:
   if G!=H:
    print('FOUND subset nontrivial m',m,'h',h,'G',hex(G),'Kwt',bin(K).count('1'));found.append((m,G));raise SystemExit
 if m%100==0:print('done',m,'h',h,'cands',cnt,'time',time.time()-t0)
print('finished no found; mxh',mxh,'time',time.time()-t0)


