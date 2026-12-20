import sys, os, random, time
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

def prime_exps(D): return [r for r in range(D+1) if allowed(r) and isp(2*r+3)]
def rough_exps(D): return [r for r in range(D+1) if allowed(r) and not isp(2*r+3)]

seed=int(os.environ.get('SEED','1')); trials=int(os.environ.get('TRIALS','100'))
rng=random.Random(seed); t0=time.time(); bestall=0
for trial in range(trials):
    D=rng.randint(150,350)
    if not allowed(D): continue
    base=set(prime_exps(D)); rough=rough_exps(D)
    # ensure D in S: if D rough must include
    mandatory={D} if D not in base else set()
    free=[r for r in rough if r<D]
    # pick t admissible with g random 1..D
    while True:
        g=rng.randint(1,D); t=D+g
        if admissible_t(t): break
    F=set(Fstar_set(D,t,g))
    def val(S):
        S=sorted(S); n=len(S); rows=rows_all(S,D)
        return n-1-rank_sub(rows,F), n
    S=base|mandatory|set(r for r in free if rng.random()<rng.random())
    cur,n=val(S); best=cur; bestS=set(S)
    for it in range(120):
        if not free: break
        x=rng.choice(free)
        S2=set(S)
        if x in S2: S2.remove(x)
        else: S2.add(x)
        v,n2=val(S2)
        if v>=cur or rng.random()<0.02:
            S,cur=S2,v
            if cur>best: best=cur; bestS=set(S2)
        if best>=1: break
    if best>=1:
        print('FOUND',best,'D',D,'t',t,'g',g,'n',len(bestS),'S',sorted(bestS),flush=True)
        break
    bestall=max(bestall,best)
    if trial%10==0: print('trial',trial,'bestall',bestall,'time',round(time.time()-t0,1),flush=True)
print('DONE best',bestall,'time',time.time()-t0)
