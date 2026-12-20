# Independent Python validation of the C# checker's rank computations on a few m.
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
def reverse_bits(a,D):
    r=0
    for j in range(D+1):
        if (a>>j)&1: r |= 1<<(D-j)
    return r

def all_rank(m, primes):
    A=0
    for i in range(1,m):
        A |= 1 << ((primes[i]-3)//2)
    D=(primes[m-1]-3)//2
    assert D==deg(A)
    H=gcdp(A, reverse_bits(A,D)); h=deg(H); A0=divp(A,H)
    d=h//2+1; target=d-1
    # rows
    basis={}
    roworder=[]
    for e in range(D+1):
        if (A>>e)&1: continue
        row=0
        for i in range(d):
            j1=e-i; j2=e-(h-i)
            c1=((A0>>j1)&1) if 0<=j1<=D-h else 0
            c2=(((A0>>j2)&1) if (i!=h-i and 0<=j2<=D-h) else 0)
            if c1^c2: row |= 1<<i
        roworder.append((e,row))
        r=row
        while r:
            p=r.bit_length()-1
            if p in basis: r ^= basis[p]
            else: basis[p]=r; break
    return h,d,len(basis),target

if __name__=='__main__':
    lo=int(sys.argv[1]); hi=int(sys.argv[2])
    primes=sieve(int(hi*15)+10000)
    bad=0
    for m in range(lo,hi+1):
        h,d,r,t=all_rank(m,primes)
        ok=(r==t)
        if not ok: bad+=1
        print(m,h,d,r,t,'OK' if ok else 'BAD')
    print('bad',bad)
