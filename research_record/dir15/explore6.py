import sys, time
sys.path.insert(0, r'F:\GoldBach\markel-lean\ar20_work\dir15')
from gf2 import *

def W_dim(S, D, t, rows, pos):
    n=len(S); Sset=set(S)
    T=[q for q in S if q<t-D]
    U=[q for q in S if t-D<=q<=D-1]
    Wrows=[]
    if t-D<=D:
        for k in range(1,D+1):
            if (t-k) not in Sset:
                Wrows.append(rows[k-1])
        for q in T: Wrows.append(1<<pos[q])
        for q in U: Wrows.append(rows[t-q-1]^(1<<pos[q]))
    else:
        for q in S: Wrows.append(1<<pos[q])
    return n-rank_rows(Wrows)

t0=time.time()
for m in range(9, 81):
    S = S_of_m(m); n=len(S); D=S[-1]
    rows=rows_of_S(S,D); pos={q:i for i,q in enumerate(S)}
    bad=[]
    for t in range(D+1, 2*D+1):
        d=W_dim(S,D,t,rows,pos)
        if d: bad.append((t,d))
    print(m, n, D, 'bad_count', len(bad), 'bad', bad[:12], 'elapsed %.1f'%(time.time()-t0), flush=True)
