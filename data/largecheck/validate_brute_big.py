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
def revb(a,D):
    # faster bit reversal using string
    s=bin(a)[2:].zfill(D+1)[::-1]
    return int(s,2)
primes=sieve(300000)
info={}
for line in open(r'F:\GoldBach\ar20_largecheck\bench_out\chunk_17001_17100.txt'):
    a=line.split(); info[int(a[0])]=(int(a[1]),a[4])
A=sum(1<<((primes[i]-3)//2) for i in range(1,17001))
bad=0; mismatch=0; n=0
for m in range(17001,17101):
    A |= 1<<((primes[m-1]-3)//2)
    D=(primes[m-1]-3)//2
    if m>17001: pass
    H=gcdp(A,revb(A,D)); h=deg(H); A0=divp(A,H); d=h//2+1
    if info[m][0]!=h: mismatch+=1; print('hmismatch',m,h,info[m])
    found=None
    for mask in range(1<<d):
        G=0
        for i in range(d):
            if (mask>>i)&1:
                G ^= 1<<i
                if i!=h-i: G ^= 1<<(h-i)
        if G==0 or G==H: continue
        E=0; t=G; sh=0
        while t:
            if t&1: E ^= A0<<sh
            t>>=1; sh+=1
        if E & ~A ==0: found=mask; break
    if found is not None: bad+=1; print('BRUTE CE',m,h,found)
    if (found is not None) != (info[m][1]=='COUNTEREXAMPLE'): print('status mismatch',m)
    n+=1
print('brute checked',n,'m; bad',bad,'hmismatch',mismatch)
