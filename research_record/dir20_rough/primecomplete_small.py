import sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, Fstar_set, admissible_t, rank_sub, QS, RQ

def allowed(r): return all(not (r>RQ[q] and (r-RQ[q])%q==0) for q in QS)
def isp(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True

# all prime exponents <= D: D max must be a prime exponent for this scan
for D in range(56,105):
    if not isp(2*D+3): continue
    base=[r for r in range(D+1) if allowed(r) and isp(2*r+3)]
    extras=[r for r in range(D+1) if allowed(r) and not isp(2*r+3)]
    # at this D extras is [] or [83]
    subsets=[base]+([sorted(set(base)|{e}) for e in extras] if extras else [])
    for S in subsets:
        S=sorted(S); n=len(S); assert S[-1]==D
        rows=rows_all(S,D)
        bad=[]
        for g in range(1,D+1):
            t=D+g
            if not admissible_t(t): continue
            if rank_sub(rows,Fstar_set(D,t,g))!=n-1: bad.append(g)
        print('D',D,'n',n,'plus83',83 in S,'bad',bad[:10],len(bad),flush=True)
