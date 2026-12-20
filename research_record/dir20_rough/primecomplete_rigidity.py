import sys, os, time, itertools
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, Fstar_set, B_set, admissible_t, rank_sub, QS, RQ

def allowed(r): return all(not (r>RQ[q] and (r-RQ[q])%q==0) for q in QS)
def isp(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True

DMAX=int(os.environ.get('DMAX','170'))
t0=time.time(); nsets=0; defects=[]; allg_def=0; totalg=0
for D in range(56,DMAX+1):
    if not allowed(D): continue
    base=[r for r in range(D+1) if allowed(r) and isp(2*r+3)]
    rough=[r for r in range(D+1) if allowed(r) and not isp(2*r+3)]
    # Need max S = D: if D prime exponent, base includes D; if D rough, require D in chosen extras
    if D in base:
        free=[r for r in rough if r<D]
        need=[]
    else:
        free=[r for r in rough if r<D]
        need=[D]
    for mask in range(1<<len(free)):
        sel=need+[free[i] for i in range(len(free)) if (mask>>i)&1]
        S=sorted(set(base)|set(sel))
        if S[-1]!=D: continue
        n=len(S); rows=rows_all(S,D)
        nsets+=1
        # rigidity: rank all rows
        r=rank_sub(rows, list(range(1,D+1)))
        if r!=n-1:
            defects.append((D,n,r,S[:]))
            print('RIGIDITY DEFECT',D,n,r,S,flush=True)
        # all gaps F* check (only if D small enough? do all)
        bad=[]
        for g in range(1,D+1):
            t=D+g
            if not admissible_t(t): continue
            totalg+=1
            if rank_sub(rows,Fstar_set(D,t,g))!=n-1:
                bad.append((g,t,rank_sub(rows,Fstar_set(D,t,g))))
        if bad:
            allg_def+=1
            print('F* DEFECT',D,n,bad[:5],'S=',S,flush=True)
    if D%5==0:
        print('D',D,'nsets',nsets,'time',round(time.time()-t0,1),'defects',len(defects),'allg_def',allg_def,flush=True)
print('DONE nsets',nsets,'rigdef',len(defects),'allg_def_sets',allg_def,'totalg',totalg,'time',time.time()-t0)
for x in defects: print('RIG',x)
