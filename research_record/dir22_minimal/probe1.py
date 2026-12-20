import itertools, sys
QS=(3,5,7,11); RQ={3:0,5:1,7:2,11:4}

def isprime(n):
    if n<2: return False
    if n%2==0: return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True

def allowed(x):
    return all(not (RQ[q]<x and x%q==RQ[q]) for q in QS)

def S_of_m(m):
    ps=[]; n=2
    while len(ps)<m:
        if isprime(n): ps.append(n)
        n+=1
    return sorted(set((p-3)//2 for p in ps[:m] if p>=3))

def rref(rows,n):
    piv=[]  # (col, row)
    rows=list(rows)
    col=0
    for c in range(n):
        idx=None
        for i in range(len(piv),len(rows)):
            if (rows[i]>>c)&1: idx=i; break
        if idx is None: continue
        rows[len(piv)],rows[idx]=rows[idx],rows[len(piv)]
        r=rows[len(piv)]
        for i in range(len(rows)):
            if i!=len(piv) and ((rows[i]>>c)&1): rows[i]^=r
        piv.append(c)
    return rows[:len(piv)],piv

def nullspace(rows,n):
    rr,piv=rref(rows,n)
    pivset=set(piv)
    basis=[]
    for f in range(n):
        if f in pivset: continue
        v=1<<f
        for r,c in zip(rr,piv):
            if (r>>f)&1: v|=1<<c
        assert all((v&r).bit_count()%2==0 for r in rows)
        basis.append(v)
    return basis

def rows_res(S,a):
    D=max(S); Dset=set(S)
    out=[]
    for k in range(1,D+1):
        if any(k%q==(a-RQ[q])%q for q in QS):
            r=0
            for i,p in enumerate(S):
                if (p-k in Dset) ^ (p+k in Dset):
                    r |= 1<<i
            out.append(r)
    return out

S=S_of_m(30)
print('S30',S, 'n',len(S),'D',max(S))
a=68
rows=rows_res(S,a)
print('num rows',len(rows),'rank',len(rref(rows,len(S))[0]),'nullity',len(S)-len(rref(rows,len(S))[0]))
basis=nullspace(rows,len(S))
for b in basis: print('basis wt',b.bit_count(), [S[i] for i in range(len(S)) if b>>i&1])
print('constant?', [b==(1<<len(S))-1 for b in basis])
