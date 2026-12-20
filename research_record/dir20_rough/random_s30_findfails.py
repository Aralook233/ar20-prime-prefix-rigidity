import sys, os, random, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, Fstar_set, B_set, admissible_t, rank_sub, QS, RQ, S_of_m

def allowed(r): return all(not (r>RQ[q] and (r-RQ[q])%q==0) for q in QS)

def isp(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True

S30=S_of_m(30)
if __name__=='__main__':
    seed=int(os.environ.get('SEED','1')); random.seed(seed)
    trials=int(os.environ.get('TRIALS','200')); lo=int(os.environ.get('DLO','100')); hi=int(os.environ.get('DHI','400'))
    t0=time.time(); fails=0; primecomp=0
    for trial in range(trials):
        D=random.randint(lo,hi)
        while not allowed(D): D-=1
        tail=[r for r in range(56,D+1) if allowed(r)]
        # random density; ensure D included by always include D? Let max exactly D: include D
        p=random.random()
        sel=set(r for r in tail if r<D and random.random()<p); sel.add(D)
        S=sorted(set(S30)|sel); n=len(S); rows=rows_all(S,D)
        pc=all((not isp(2*r+3)) or r in S for r in range(D+1))
        primecomp+=pc
        # sample admissible g: all <=25 + 8 random
        gs=set(range(1,min(D,25)+1)); gs.update(random.sample(range(1,D+1),8))
        for g in gs:
            t=D+g
            if not admissible_t(t): continue
            rF=rank_sub(rows,Fstar_set(D,t,g))
            if rF!=n-1:
                fails+=1
                rB=rank_sub(rows,B_set(S,D,t,g))
                print('F*FAIL D',D,'t',t,'g',g,'n',n,'rF',rF,'rB',rB,'p',round(p,2),'primecomplete',pc,'S',S,flush=True)
        if trial%20==0: print('trial',trial,'D',D,'n',n,'fails',fails,'time',round(time.time()-t0,1),flush=True)
    print('DONE trials',trials,'fails',fails,'primecomplete_sets',primecomp,'time',time.time()-t0)
