"""Dense endpoint test: S = A_t = {Allowed x < t}, D = max A_t.
For every true prime exponent t (2t+3 prime), test rank B(A_t,t,D) = |A_t|-1.
Exact GF(2) linear algebra on Python ints.
"""
import sys, time

Q=(3,5,7,11)
RQ={q:(q-3)//2 for q in Q}

def sieve(N):
    s=bytearray(b'\1')*(N+1); s[0:2]=b'\0\0'
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=b'\0'*(((N-i*i)//i)+1)
    return s

def allowed(x):
    if x<0: return False
    for q in Q:
        r=RQ[q]
        if r<x and x%q==r: return False
    return True

def A_t(t):
    return [x for x in range(t) if allowed(x)]

def rows_for(S,t,D):
    """Rows of B(S,t): k in [1,D] with t-k not in S, as bit masks over S."""
    idx={x:i for i,x in enumerate(S)}
    ins=set(S)
    B=[k for k in range(1,D+1) if (t-k) not in ins]
    rows=[0]*len(B)
    n=len(S)
    # for each k build row by scanning pairs p,p+k both in S
    for j,k in enumerate(B):
        r=0
        # p in S, p+k in S
        for i2,x in enumerate(S):
            y=x+k
            if y>=t: break
            if y in idx:
                r ^= (1<<i2) ^ (1<<idx[y])
        rows[j]=r
    return B,rows

def rank_pivots(rows):
    piv={}
    for r in rows:
        while r:
            p=r.bit_length()-1
            if p in piv: r^=piv[p]
            else:
                piv[p]=r; break
    return len(piv),piv

def nullspace(piv,n):
    basis=[]
    ps=sorted(piv)
    for f in range(n):
        if f in piv: continue
        v=1<<f
        for p in ps:
            if ((piv[p] & ~(1<<p)) & v).bit_count()&1:
                v |= 1<<p
        basis.append(v)
    return basis

def check(t, verbose=False):
    S=A_t(t); n=len(S); D=S[-1]
    B,rows=rows_for(S,t,D)
    rk,piv=rank_pivots(rows)
    ok=(rk==n-1)
    res=dict(t=t,n=n,D=D,nrows=len(B),rank=rk,ok=ok)
    if not ok:
        ns=nullspace(piv,n)
        res['nullity']=n-rk
        res['witness']=[[S[i] for i in range(n) if (v>>i)&1] for v in ns[:3]]
    return res

if __name__=='__main__':
    lo=int(sys.argv[1]) if len(sys.argv)>1 else 55
    hi=int(sys.argv[2]) if len(sys.argv)>2 else 1000
    P=sieve(2*hi+10)
    ts=[t for t in range(lo+1,hi+1) if P[2*t+3]]
    print('t range',lo,hi,'count',len(ts),flush=True)
    bad=[]
    t0=time.time()
    for i,t in enumerate(ts):
        r=check(t)
        if not r['ok']:
            bad.append(r); print('FAIL',r,flush=True)
        if (i+1)%100==0:
            print('done',i+1,'/',len(ts),'last',t,'elapsed',round(time.time()-t0,1),flush=True)
    print('TOTAL',len(ts),'bad',len(bad))
    for r in bad[:20]: print(r)
