# Small exact GF(2) toolkit for the AR20 wild-route work.
from functools import lru_cache

def sieve(N):
    s=bytearray(b'\1')*(N+1); s[0:2]=b'\0\0'
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=b'\0'*(((N-i*i)//i)+1)
    return bytearray(s)

_P=sieve(2000000)
def isprime(n):
    if n<0 or n>=len(_P): raise ValueError(n)
    return bool(_P[n])

def S_of_m(m):
    # m as in shiftedExponents m: primes indices 1..m-1, x=(p-3)/2
    out=[]; cnt=0; k=2
    while cnt<m-1:
        if _P[k] and k>=3:
            out.append((k-3)//2); cnt+=1
        k+=1
    return out

def S_upto_exponent(D):
    # actual shifted-prime set with largest element <= D
    return [(p-3)//2 for p in range(3,2*D+4,2) if 2*((p-3)//2)+3==p and _P[p]]

def rows_all(S):
    D=S[-1]; n=len(S); idx={x:i for i,x in enumerate(S)}
    rows=[0]*(D+1)
    for i in range(n):
        for j in range(i+1,n):
            d=S[j]-S[i]
            rows[d] ^= (1<<i) ^ (1<<j)
    return rows

def rank(rows):
    b={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in b: r ^= b[p]
            else: b[p]=r; break
    return len(b)

def nullspace_basis(rows,n):
    # returns basis vectors (int bitmask) of orthogonal complement of rows
    b={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in b: r ^= b[p]
            else: b[p]=r; break
    # pivot dictionary with increasing elimination? derive free vars
    piv=set(b)
    basis=[]
    for f in range(n):
        if f in piv: continue
        v=1<<f
        # solve variables from low to high? Equations b[p] has leading highest p.
        # It may contain lower pivots. Back-substitute descending: for each pivot p, value
        # x_p = parity(row without p & v). Descending because row has no >p bits.
        for p in sorted(piv):
            if ((b[p] & ~(1<<p)) & v).bit_count() & 1:
                v |= 1<<p
        basis.append(v)
    return basis

def pdata(m):
    S=S_of_m(m); D=S[-1]
    # next shifted prime exponent
    p=2*D+5
    while not (p<len(_P) and _P[p]): p+=2
    t=(p-3)//2
    rows=rows_all(S)
    B=[k for k in range(1,D+1) if t-k not in set(S)]
    rb=[rows[k] for k in B]
    return S,D,t,rows,B,rb

if __name__=='__main__':
    for m in [9,10,26,29,30,31,35,50,100]:
        S,D,t,rows,B,rb=pdata(m)
        print(m,len(S),D,t,'|B|',len(B),'rank',rank(rb),'n-1',len(S)-1)
