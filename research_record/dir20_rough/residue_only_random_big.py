import sys, os, random, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, admissible_t, rank_sub, QS, RQ

def allowed(r): return all(not (r>RQ[q] and (r-RQ[q])%q==0) for q in QS)
def isp(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def Res(D,t):
    return [k for k in range(1,D+1) if any((k-(t-RQ[q]))%q==0 for q in QS)]
def prime_exps(D): return [r for r in range(D+1) if allowed(r) and isp(2*r+3)]
def rough_exps(D): return [r for r in range(D+1) if allowed(r) and not isp(2*r+3)]

seed=int(os.environ.get('SEED','1')); random.seed(seed)
trials=int(os.environ.get('TRIALS','300')); lo=int(os.environ.get('DLO','131')); hi=int(os.environ.get('DHI','600'))
t0=time.time(); fails=0; checks=0
for tr in range(trials):
    D=random.randint(lo,hi)
    while not allowed(D): D-=1
    base=prime_exps(D); rough=rough_exps(D)
    p=random.random()
    sel=[r for r in rough if r<D and random.random()<p]
    if D in rough: sel.append(D)
    S=sorted(set(base)|set(sel)); n=len(S); rows=rows_all(S,D)
    # random admissible t in (D,2D]
    found=0
    for _ in range(100):
        t=random.randint(D+1,2*D)
        if admissible_t(t):
            found+=1; checks+=1
            r=rank_sub(rows,Res(D,t))
            if r!=n-1:
                fails+=1
                print('NEAR RES FAIL D',D,'t',t,'g',t-D,'n',n,'r',r,'a',t%1155,'S',S,flush=True)
                break
            if found>=4: break
    if tr%20==0: print('trial',tr,'D',D,'n',n,'fails',fails,'checks',checks,'time',round(time.time()-t0,1),flush=True)
print('DONE trials',trials,'fails',fails,'checks',checks,'time',time.time()-t0)
