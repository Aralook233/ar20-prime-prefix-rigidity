# Independent full-rank (no early stop) validation in pure Python for selected m.
import sys

def sieve(n):
    s=bytearray(b'\x01')*(n+1); s[0:2]=b'\x00\x00'
    for i in range(2,int(n**0.5)+1):
        if s[i]: s[i*i::i]=b'\x00'*(((n-i*i)//i)+1)
    return [i for i in range(n+1) if s[i]]

def deg(a): return a.bit_length()-1
def gcdp(a,b):
    while b:
        db=deg(b)
        while a and deg(a)>=db: a ^= b << (deg(a)-db)
        a,b=b,a
    return a
def divp(a,b):
    q=0; db=deg(b)
    while a and deg(a)>=db:
        s=deg(a)-db; q^=1<<s; a^=b<<s
    assert a==0
    return q

m=int(sys.argv[1])
primes=sieve(1400000)
assert len(primes)>=m
A=0
for i in range(1,m): A |= 1<<((primes[i]-3)//2)
D=(primes[m-1]-3)//2
Ar=int(bin(A)[2:].zfill(D+1)[::-1],2)
H=gcdp(A,Ar); h=deg(H); A0=divp(A,H)
d=h//2+1; target=d-1
ab=A.to_bytes((D+8)//8,'little')
qb=A0.to_bytes((D-h+8)//8,'little')
basis=[0]*d
rank=0
nrows=0
for e in range(D+1):
    if (ab[e>>3]>>(e&7))&1: continue
    nrows+=1
    row=0
    for i in range(d):
        j1=e-i; j2=e-(h-i)
        c1=(((qb[j1>>3]>>(j1&7))&1) if 0<=j1<=D-h else 0)
        c2=(((qb[j2>>3]>>(j2&7))&1) if (i!=h-i and 0<=j2<=D-h) else 0)
        if c1^c2: row |= 1<<i
    r=row
    while r:
        p=r.bit_length()-1
        if basis[p]: r ^= basis[p]
        else: basis[p]=r; rank+=1; break
print('m',m,'h',h,'d',d,'full_rank',rank,'target',target,'nrows_zero',nrows,'OK' if rank==target else 'BAD')

