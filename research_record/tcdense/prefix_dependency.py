"""Find the unique dependency among the first n-1 B rows in increasing-k order."""
import sys
from collections import Counter
import dense_scan as d

def analyze(t):
    S=d.A_t(t); n=len(S); D=S[-1]; Sset=set(S)
    B=[k for k in range(1,D+1) if t-k not in Sset]
    m=n-1
    piv={}; co={}
    dep=None
    for j in range(m):
        k=B[j]
        r=0
        for i,p in enumerate(S):
            if ((p+k in Sset)^(p-k in Sset)): r^=1<<i
        c=1<<j
        while r:
            p=r.bit_length()-1
            if p in piv: r^=piv[p]; c^=co[p]
            else:
                piv[p]=r; co[p]=c; break
        if r==0:
            dep=c; depj=j; break
    print('t',t,'n',n,'m',m,'|B|',len(B),'found dep at j',depj if dep is not None else None)
    if dep is not None:
        ks=[B[j] for j in range(m) if (dep>>j)&1]
        print(' support size',len(ks),'first',ks[:60],'last',ks[-20:])
        print(' mod M counter',Counter(k%M for k in ks).most_common(20))
    return dep

if __name__=='__main__':
    for t in [int(x) for x in sys.argv[1:]]:
        analyze(t)
