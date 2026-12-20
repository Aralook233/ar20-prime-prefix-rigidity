def deg(a):return a.bit_length()-1
def star(a,D):return int(bin(a)[2:].zfill(D+1)[::-1],2)
def gcdp(a,b):
 while b:
  db=deg(b)
  while a and deg(a)>=db:a^=b<<(deg(a)-db)
  a,b=b,a
 return a
pref=[0,1,2,4,5,7,8,10]
for msk in [3,13,29,31,44,127,255]:
 A=sum(1<<i for i in pref)|(msk<<11);D=deg(A);H=gcdp(A,star(A,D));print(msk,'D',D,'h',deg(H),'ratio',deg(H)/D)
