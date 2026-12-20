"""Explore which difference rows d_k already span the even-weight subspace for initial segments."""
from comb_explore import sieve, rank_f2

def rows_all(S):
    n=len(S); R={}
    for i in range(n):
        for j in range(i+1,n):
            k=S[j]-S[i]
            R[k]=R.get(k,0)^(1<<i)^(1<<j)
    return R

if __name__=='__main__':
    N=20000
    bs=sieve(N+3)
    P=[(p-3)//2 for p in range(3,N+1,2) if bs[p]]
    for q in range(8, 31):
        S=P[:q]
        n=len(S); want=n-1
        R=rows_all(S)
        ks=sorted(R)
        rk=rank_f2([R[k] for k in ks])
        # rows k in S?
        r1=rank_f2([R[k] for k in ks if k in set(S)])
        # k in differences of consecutive S elements
        cons=set(S[i+1]-S[i] for i in range(n-1))
        r2=rank_f2([R[k] for k in ks if k in cons])
        # k <= max gap-related small? k<=25
        r3=rank_f2([R[k] for k in ks if k<=25])
        # k in [1,q] etc
        r4=rank_f2([R[k] for k in ks if k<=q])
        print('q',q,'n',n,'want',want,'all',rk,'k in S',r1,'k consecutive-gap',r2,'k<=25',r3,'k<=q',r4,'#diff',len(ks),flush=True)
