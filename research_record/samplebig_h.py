import sympy as sp,time
def deg(a):return a.bit_length()-1
def star(a,D):return int(bin(a)[2:].zfill(D+1)[::-1],2)
def gcdp(a,b):
 while b:
  db=deg(b)
  while a and deg(a)>=db:a^=b<<(deg(a)-db)
  a,b=b,a
 return a
def makeA(exps):
 mb=max(exps)//8+1; bb=bytearray(mb)
 for e in exps: bb[e>>3]|=1<<(e&7)
 return int.from_bytes(bb,'little')
ps=list(sp.primerange(3,1400000));print('num primes',len(ps))
for m in [15000,20000,30000,50000,75000,100000]:
 t=time.time(); A=makeA([(p-3)//2 for p in ps[:m-1]]);D=deg(A);H=gcdp(A,star(A,D));print('m',m,'D',D,'h',deg(H),'time',time.time()-t,flush=True)
