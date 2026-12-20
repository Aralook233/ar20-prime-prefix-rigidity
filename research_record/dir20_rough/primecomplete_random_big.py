import sys, os, random, time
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

def prime_exps(D): return [r for r in range(D+1) if allowed(r) and isp(2*r+3)]
def rough_exps(D): return [r for r in range(D+1) if allowed(r) and not isp(2*r+3)]

if __name__=='__main__':
    seed=int(os.environ.get('SEED','1')); random.seed(seed)
    lo=int(os.environ.get('DLO','200')); hi=int(os.environ.get('DHI','600'))
    trials=int(os.environ.get('TRIALS','30'))
    t0=time.time(); testn=0; bad=0; fdef=0
    cands=[D for D in range(lo,hi+1) if allowed(D)]
    for trial in range(trials):
        D=random.choice(cands)
        base=prime_exps(D); rough=rough_exps(D)
        p=random.random()
        # ensure max D: if D rough then force include D; if D is prime exp base has it
        sel=set(r for r in rough if r<D and random.random()<p)
        if D in rough: sel.add(D)
        S=sorted(set(base)|sel)
        if S[-1]!=D: continue
        n=len(S); rows=rows_all(S,D)
        testn+=1
        r=rank_sub(rows, list(range(1,D+1)))
        if r!=n-1:
            print('RIGIDITY FAIL',D,n,r,'p',p,'S=',S,flush=True); bad+=1
        # all admissible gaps would be expensive; sample all g<=30 and 15 random
        gs=set(range(1,min(D,30)+1)); gs.update(random.sample(range(1,D+1),15))
        for g in gs:
            t=D+g
            if not admissible_t(t): continue
            rF=rank_sub(rows,Fstar_set(D,t,g))
            if rF!=n-1:
                # check B
                rB=rank_sub(rows,B_set(S,D,t,g))
                print('F* FAIL',D,t,g,n,rF,rB,'p',p,'S=',S,flush=True); fdef+=1
        if trial%5==0: print('trial',trial,'D',D,'n',n,'p',round(p,2),'time',round(time.time()-t0,1),flush=True)
    print('DONE sets',testn,'rigbad',bad,'fdef',fdef,'time',time.time()-t0)
