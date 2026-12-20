import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\boundhunt')
from pmlib import *
M=int(sys.argv[1]) if len(sys.argv)>1 else 500
PR,D,t,S=build_prefixes(M)
bad=[]; stats=[]
for m in range(9,M+1):
    Sm=S[m]; n=len(Sm); Dm=Sm[-1]; rows=rows_all(Sm)
    # rank of d_1..d_k for increasing k, find first k hitting n-1
    b={}; L=None
    for k in range(1,Dm+1):
        r=rows[k]
        while r:
            p=r.bit_length()-1
            if p in b: r^=b[p]
            else: b[p]=r; break
        if len(b)==n-1:
            L=k; break
    stats.append(L)
    if L is None or L>n-1:
        bad.append((m,n,Dm,L))
print('M',M,'nrange',9,M,'max Lstar',max(x for x in stats if x is not None),'entries where L>n-1',len(bad))
print('first bad (m,n,D,L):',bad[:30])
print('Lstar-n histogram tail:', sorted(set((L-(m-1)) for L,m in zip(stats,range(9,M+1)) if L is not None))[-20:])
