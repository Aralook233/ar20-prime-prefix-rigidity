exec(open(r'F:\GoldBach\markel-lean\ar20_work\dir22_minimal\probe1.py').read().split("S=S_of_m(30)")[0])
from itertools import combinations
def singleT(S,p,D):
    Ss=set(S); m=0
    for k in range(1,D+1):
        if ((p-k in Ss) ^ (p+k in Ss)): m|=1<<k
    return m
def coverage_ok(T,D):
    # return True if some q U_q(T) contains all nonzero residues
    for q in QS:
        vals=set()
        x=T
        while x:
            l=x & -x; k=l.bit_length()-1; vals.add(k%q); x^=l
        if len(vals & set(range(1,q)))==q-1: return True
    return False
def test(S,kmax):
    D=max(S); n=len(S); singles=[singleT(S,p,D) for p in S]
    hits=[]
    for wt in range(1,kmax+1):
        for inds in combinations(range(n),wt):
            T=0
            for i in inds: T^=singles[i]
            if not coverage_ok(T,D): hits.append(tuple(S[i] for i in inds))
        print('  wt',wt,'hits',len(hits))
    return hits
for m in [30,31,32,33,34,38]:
    S=S_of_m(m); print('m',m,'D',max(S),'n',len(S))
    print(' lowweight hits',test(S,3)[:10])
