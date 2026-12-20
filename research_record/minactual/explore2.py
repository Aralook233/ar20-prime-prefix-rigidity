import sys
def sieve(N):
    s=bytearray(b'\1')*(N+1); s[0:2]=b'\0\0'
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=b'\0'*(((N-i*i)//i)+1)
    return [i for i in range(N+1) if s[i]]
PR=sieve(100000)
def S_of_m(m): return [(PR[i]-3)//2 for i in range(1,m)]
def rows_all(S,D):
    rows=[0]*(D+1)
    for i in range(len(S)):
        for j in range(i+1,len(S)):
            rows[S[j]-S[i]]^=(1<<i)^(1<<j)
    return rows
def rank(rows):
    b={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in b:r^=b[p]
            else:b[p]=r;break
    return len(b)
def rref_null(rows,n):
    rr=list(rows); piv=[]; row=0
    for col in range(n):
        idx=None
        for i in range(row,len(rr)):
            if (rr[i]>>col)&1: idx=i;break
        if idx is None: continue
        rr[row],rr[idx]=rr[idx],rr[row]
        for i in range(len(rr)):
            if i!=row and ((rr[i]>>col)&1): rr[i]^=rr[row]
        piv.append(col); row+=1
        if row==len(rr):break
    pset=set(piv); basis=[]
    for f in range(n):
        if f in pset:continue
        v=1<<f
        for r,c in zip(rr,piv):
            if (r>>f)&1:v|=1<<c
        basis.append(v)
    return basis
def analyze(m):
    S=S_of_m(m); D=S[-1]; n=len(S); t=(PR[m]-3)//2
    rows=rows_all(S,D)
    B=[k for k in range(1,D+1) if t-k not in S]
    E=[k for k in range(1,D+1) if t-k in S]
    rb=rank([rows[k] for k in B]); rall=rank(rows[1:])
    bas=rref_null([rows[k] for k in B],n)
    print('m',m,'D',D,'n',n,'t',t,'g',t-D,'|B|',len(B),'rB',rb,'rall',rall,'nullityB',len(bas))
    fullmask=(1<<n)-1
    vecs=[]
    for mask in range(1,1<<len(bas)):
        v=0
        for j in range(len(bas)):
            if mask>>j&1: v^=bas[j]
        if v==0: continue
        if v&1: v^=fullmask
        if v==0: continue
        if v not in vecs: vecs.append(v)
    print('  normalized nonconstant vectors:',len(vecs),'minwt',min(v.bit_count() for v in vecs),'maxwt',max(v.bit_count() for v in vecs))
    anyU=anyeq=anytail=False
    for v in vecs:
        W=set(S[i] for i in range(n) if v>>i&1)
        T=set(k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1))
        X=set(t-p for p in W)
        U=set(q for q in S if t-q<=D and t-q>=1)
        low=set(q for q in S if q < t-D)
        if W <= U: anyU=True
        if T==X: anyeq=True
        if not (W & low): anytail=True
    v=min(vecs,key=lambda v:v.bit_count())
    W=sorted(S[i] for i in range(n) if v>>i&1)
    T=sorted(k for k in range(1,D+1) if ((rows[k]&v).bit_count()&1))
    X=sorted(t-p for p in W)
    U=sorted(q for q in S if 1<=t-q<=D)
    low=sorted(q for q in S if q<t-D)
    print('  minW',W,'wt',len(W),'T',T,'t-W',X,'eq',set(T)==set(X))
    print('  U=S∩[t-D,D]',U,'low(S∩[0,t-D-1])',low,'W∩low',sorted(set(W)&set(low)))
    print('  flags any support_in_U',anyU,'any T_eq_t-W',anyeq,'any tail-zero',anytail)
for m in range(9,30): analyze(m)
