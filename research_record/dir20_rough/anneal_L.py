import sys, os, random, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, rank_sub, QS, RQ, S_of_m

def allowed(r): return all(not (r>RQ[q] and (r-RQ[q])%q==0) for q in QS)
def t_adm_res(a): return all(a%q != RQ[q] for q in QS)
RES=[a for a in range(1155) if t_adm_res(a)]
def Res(D,a): return [k for k in range(1,D+1) if any((k-(a-RQ[q]))%q==0 for q in QS)]
S30=set(S_of_m(30))

seed=int(os.environ.get('SEED','1')); trials=int(os.environ.get('TRIALS','100'))
rng=random.Random(seed); t0=time.time(); bestall=-9
for tr in range(trials):
    D=rng.randint(89,200)
    while not allowed(D): D-=1
    xs=[r for r in range(D+1,D+80) if allowed(r)]
    if not xs: continue
    x=rng.choice(xs[:8])
    a=rng.choice(RES)
    K0=Res(D,a); K1=Res(x,a)
    tail=[r for r in range(56,D+1) if allowed(r) and r!=D]
    # state: S = S30 + {D} + subset(tail)
    S0=set(S30)|{D}
    S=S0|set(r for r in tail if rng.random()<rng.random())
    def val(S):
        S=sorted(S); n=len(S); rows=rows_all(S,D)
        r=rank_sub(rows,K0)
        S2=sorted(set(S)|{x}); n2=n+1; rows2=rows_all(S2,x)
        r2=rank_sub(rows2,K1)
        return (r2-r), (n-r, n2-r2)
    cur,_=val(S); best=cur; bestS=set(S)
    for it in range(120):
        if not tail: break
        y=rng.choice(tail); S2=set(S)
        if y in S2: S2.remove(y)
        else: S2.add(y)
        v,defs=val(S2)
        if v<=cur or rng.random()<0.02:
            S,cur=S2,v
            if cur<best: best=cur; bestS=set(S2)
        if best<=0: break
    if best<=0:
        print('L DEFECT FOUND delta_rank',best,'D',D,'x',x,'a',a,'n',len(bestS),'S',sorted(bestS),flush=True)
        break
    bestall=max(bestall,best)
    if tr%10==0: print('tr',tr,'bestall',bestall,'time',round(time.time()-t0,1),flush=True)
print('DONE bestall',bestall,'time',time.time()-t0)
