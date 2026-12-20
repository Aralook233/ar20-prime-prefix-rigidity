import sys, os, time, itertools
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, Fstar_set, B_set, admissible_t, rank_sub, QS, RQ, S_of_m

def allowed(r): return all(not (r>RQ[q] and (r-RQ[q])%q==0) for q in QS)
S30=S_of_m(30)
if __name__=='__main__':
    t0=time.time(); fails=0; checks=0
    # S = S30 + D only (D allowed), all admissible g, for D up to 260
    for D in range(56,261):
        if not allowed(D): continue
        S=sorted(set(S30)|{D}); n=len(S); rows=rows_all(S,D)
        for g in range(1,D+1):
            t=D+g
            if not admissible_t(t): continue
            checks+=1
            rF=rank_sub(rows,Fstar_set(D,t,g))
            if rF!=n-1:
                fails+=1
                rB=rank_sub(rows,B_set(S,D,t,g))
                print('FAIL1',D,t,g,n,rF,rB,flush=True)
        if D%20==0: print('D',D,'time',round(time.time()-t0,1),'fails',fails,flush=True)
    print('phase1 done checks',checks,'fails',fails,flush=True)
    # S = S30 + {D} + one extra allowed x<D (D up to 160)
    for D in range(56,161):
        if not allowed(D): continue
        for x in range(56,D):
            if not allowed(x): continue
            S=sorted(set(S30)|{D,x}); n=len(S); rows=rows_all(S,D)
            for g in range(1,D+1):
                t=D+g
                if not admissible_t(t): continue
                checks+=1
                rF=rank_sub(rows,Fstar_set(D,t,g))
                if rF!=n-1:
                    fails+=1
                    rB=rank_sub(rows,B_set(S,D,t,g))
                    print('FAIL2',D,t,g,n,rF,rB,'x',x,flush=True)
        if D%10==0: print('D2',D,'time',round(time.time()-t0,1),'fails',fails,flush=True)
    print('DONE checks',checks,'fails',fails,'time',time.time()-t0)
