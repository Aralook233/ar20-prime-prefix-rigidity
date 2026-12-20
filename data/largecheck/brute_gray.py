# Independent Gray-code exhaustion of all symmetric G for the hardest new case import sys; m=int(sys.argv[1]) (h=28).
import time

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

import sys; m=int(sys.argv[1])
t0=time.time()
primes=sieve(1400000)
assert len(primes)>=m
A=0
for i in range(1,m):
    A |= 1<<((primes[i]-3)//2)
D=(primes[m-1]-3)//2
assert deg(A)==D
s=bin(A)[2:].zfill(D+1)
Ar=int(s[::-1],2)
H=gcdp(A,Ar); h=deg(H)
print('m',m,'D',D,'h',h,'time',time.time()-t0,flush=True)
assert h==int(sys.argv[2])
A0=divp(A,H)
d=h//2+1
# Gray code over all 2^d symmetric G; E=A0*G
deltas=[]
for i in range(d):
    if i==h-i: deltas.append(A0<<i)
    else: deltas.append((A0<<i) ^ (A0<<(h-i)))
E=0
found=None
for k in range(1,1<<d):
    bit=(k & -k).bit_length()-1
    E ^= deltas[bit]
    if (E & ~A)==0:
        # nontrivial unless E==A (G==H) or E==0 (G==0; cannot occur here)
        if E!=0 and E!=A:
            found=k
            break
print('m',m,'enumerated',1<<d,'found',found,'time',time.time()-t0,flush=True)
print('e.g. G bits gray 0x%x' % (found if found is not None else 0))




