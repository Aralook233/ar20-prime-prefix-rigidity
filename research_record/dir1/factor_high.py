import sympy as sp, time
from sympy import symbols
x=symbols('x')
vals={}
for line in open('hvals_17000.txt'):
    m,h=map(int,line.split()); vals[m]=h
hi=[m for m,h in vals.items() if h>=14]
print('num high',len(hi))
ps=list(sp.primerange(3,sp.prime(17000)+1))
print('last prime',ps[-1],len(ps))
def deg(a):return a.bit_length()-1
def star(a,D):return int(bin(a)[2:].zfill(D+1)[::-1],2)
def gcdp(a,b):
    while b:
        db=deg(b)
        while a and deg(a)>=db:a^=b<<(deg(a)-db)
        a,b=b,a
    return a
def poly_from_bits(H):
    return sum((x**i) for i in range(H.bit_length()) if (H>>i)&1)
out=open('high_factorizations.txt','w')
for m in hi:
    A=sum(1<<((p-3)//2) for p in ps[:m-1]); D=deg(A)
    H=gcdp(A,star(A,D)); h=deg(H)
    fac=sp.factor_list(poly_from_bits(H),modulus=2)
    fs=[(sp.Poly(f,x,modulus=2).degree(),int(e),str(f)) for f,e in fac[1]]
    line=f'{m} h={h} H={hex(H)} factors={fs}'
    out.write(line+'\n'); print(line,flush=True)
out.close()
