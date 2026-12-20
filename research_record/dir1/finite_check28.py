import sys
import sympy as sp

C=28
N=120
# prefix A: a_n = 1 iff 2n+3 prime, n=0..N
def isprime(x):
    return sp.isprime(x)
A=0
for n in range(N+1):
    if isprime(2*n+3): A|=1<<n
print('A prefix ones',bin(A).count('1'),'of',N+1)
def deg(x): return x.bit_length()-1
def polymod(a,g):
    dg=deg(g)
    while a and deg(a)>=dg:
        a^=g<<(deg(a)-dg)
    return a
def palindromes(h):
    # coefficients 0..h, g0=gh=1, palindromic; free g1..g_{floor(h/2)}
    free=h//2
    for mask in range(1<<free):
        val=1
        for i in range(1,free+1):
            if (mask>>(i-1))&1: val|=1<<i
        # mirror
        r=0
        for i in range(h+1):
            if (val>>i)&1: r|=1<<(h-i)
        # val includes 0..floor; mirror includes 0..h combined gives palindromic with endpoints 1
        r|=val
        yield r
def symm_polys(h):
    # all G with reflect_h G = G and deg<=h (i.e. support symmetric about h/2)
    free=h//2+1
    for mask in range(1<<free):
        g=0
        for i in range(free):
            if (mask>>i)&1:
                g|=1<<i
                if h-i!=i: g|=1<<(h-i)
        yield g
def polymul(a,b):
    r=0
    while b:
        lb=b&-b; i=lb.bit_length()-1
        r^=a<<i
        b^=lb
    return r

Hcands=[]
for h in range(0,C+1):
    cnt=0
    for H in palindromes(h):
        # H divides prefix iff A mod H == 0
        if polymod(A,H)==0:
            Hcands.append((h,H)); cnt+=1
    print('h',h,'Hcands',cnt)
print('total H candidates',len(Hcands))
print([(h,hex(H)) for h,H in Hcands])
# For each H, check all symmetric G of degree <=h, G != H, for support inclusion inside window N.
for h,H in Hcands:
    A0=A//H  # exact division; may lose high terms but polynomial division exact since H|A
    # A0 degree = N-h
    bad=[]
    count=0
    for G in symm_polys(h):
        if G==0 or G==H: continue
        E=polymul(A0,G)
        # only coefficients <=N can lie in prefix; E may exceed N
        if E & ~A ==0:
            # also require no bits beyond N? For actual support we only know fixed window; candidate passes window
            bad.append(G)
    print('h',h,'H',hex(H),'A0',hex(A0),'surviving G in window',len(bad),[hex(x) for x in bad[:10]])
