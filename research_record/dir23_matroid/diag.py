import sys
sys.path.insert(0, r"F:\GoldBach\markel-lean\ar20_work\dir15")
from gf2 import prime_list, S_of_m, rank_rows, nullspace

PR = prime_list(1000000)

def rank(rows):
    return rank_rows(rows)

def d_rows(S):
    D = max(S)
    pos = {q:i for i,q in enumerate(S)}
    out=[]
    for k in range(1,D+1):
        r=0
        for i,p in enumerate(S):
            v = ((p-k) in pos) ^ ((p+k) in pos)
            if v: r |= 1<<i
        out.append(r)
    return out

def d_rows_with(S, t):
    # rows d_k for the set S considered as subset, k=1..t, columns indexed S
    pos={q:i for i,q in enumerate(S)}
    out=[]
    for k in range(1,t+1):
        r=0
        for i,p in enumerate(S):
            v=((p-k) in pos)^((p+k) in pos)
            if v: r|=1<<i
        out.append(r)
    return out

print("m n D t | rankM rankB P rankNext rankNext_oldcols rankRestr_del")
for m in list(range(9,36))+[40,50,60,80,100]:
    S=S_of_m(m); D=max(S); n=len(S); t=PR[m]//2-1  # D_{m+1}? S_m uses p_i i=1..m-1 => next p_m
    # careful: S_of_m returns [(pr[i]-3)//2 for i in range(1,m)] = indices 1..m-1 -> primes p_1..p_{m-1}
    # next point is index m
    t=(PR[m]-3)//2
    rows=d_rows(S)
    rM=rank(rows)
    B=[k for k in range(1,D+1) if (t-k) not in set(S)]
    rB=rank([rows[k-1] for k in B])
    S2=S+[t]
    rows2=d_rows(S2)   # columns indexed S2 ordered S then t
    rN=rank(rows2)
    # restrict N to old columns: mask off t-bit for each row
    mask=(1<<n)-1
    rNold=rank([r & mask for r in rows2])
    # rows of N with t-column deleted = same as restriction
    # naive single-element extension: A_m with extra column v[k]=[t-k in S] (k=1..D)
    v=0
    for k in range(1,D+1):
        if (t-k) in set(S): v|=1<<(k-1)
    # columns of A as bitmask over rows
    cols=[]
    for i in range(n):
        c=0
        for j,r in enumerate(rows):
            if (r>>i)&1: c|=1<<j
        cols.append(c)
    r_ext=rank(cols+[v])
    print(m,n,D,t,"|",rM,rB,"P" if rB==n-1 else "FAIL", rN, rNold, "| naive_ext_rank",r_ext,"vincol?",r_ext==n-1, flush=True)
