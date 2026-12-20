import sys
PR=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149]
# extend primes
def sieve(N):
    s=bytearray(b'\1')*(N+1); s[0:2]=b'\0\0'
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=b'\0'*(((N-i*i)//i)+1)
    return [i for i in range(N+1) if s[i]]
PR=sieve(20000)
def S_of_m(m):
    return [(PR[i]-3)//2 for i in range(1,m)]
def rows_all(S,D):
    pos={p:i for i,p in enumerate(S)}; rows=[0]*(D+1)
    for i,p in enumerate(S):
        for j in range(i+1,len(S)):
            k=S[j]-p; rows[k]^=(1<<i)^(1<<j)
    return rows
def rank(rows):
    b={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in b: r^=b[p]
            else: b[p]=r; break
    return len(b)
def nullspace(rows,n):
    # RREF
    piv=[]; rr=list(rows); row=0
    for col in range(n):
        idx=None
        for i in range(row,len(rr)):
            if (rr[i]>>col)&1: idx=i;break
        if idx is None: continue
        rr[row],rr[idx]=rr[idx],rr[row]
        for i in range(len(rr)):
            if i!=row and ((rr[i]>>col)&1): rr[i]^=rr[row]
        piv.append(col); row+=1
        if row==len(rr): break
    pset=set(piv); basis=[]
    for f in range(n):
        if f in pset: continue
        v=1<<f
        for r,c in zip(rr,piv):
            if (r>>f)&1: v|=1<<c
        basis.append(v)
    return basis

for m in range(2,12):
    S=S_of_m(m); D=S[-1] if S else 0
    if len(S)<=1: continue
    rows=rows_all(S,D)
    rr=rank(rows[1:]); n=len(S)
    print('m',m,'S',S,'D',D,'n',n,'rank',rr,'nullity',n-rr)
print()
m=8; S=S_of_m(8); D=S[-1]; n=len(S); rows=rows_all(S,D)
bas=nullspace(rows[1:],n)
print('S8 nullspace basis:')
for b in bas: print('  wt',b.bit_count(),[S[i] for i in range(n) if b>>i&1])
# P7 rows: S7=S_8? P_7 uses S_7,t=D_8=8,D_7=7.
S7=S_of_m(7); D7=S7[-1]; t=S[-1]; n7=len(S7)
print('S7',S7,'t',t,'D7',D7)
rows7=rows_all(S7,D7)
B=[k for k in range(1,D7+1) if t-k not in S7]
print('B(S7,t)',B,'rank',rank([rows7[k] for k in B]),'n7-1',n7-1)
E=[k for k in range(1,D7+1) if t-k in S7]
print('E',E)
bas7=nullspace([rows7[k] for k in B],n7)
print('P7 fail nullspace basis:')
for b in bas7:
    W=[S7[i] for i in range(n7) if b>>i&1]
    T=[k for k in range(1,D7+1) if ((rows7[k]&b).bit_count()&1)]
    print('  wt',b.bit_count(),'W',W,'T_w',T,'t-W',sorted(t-p for p in W))
