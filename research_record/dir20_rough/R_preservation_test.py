import sys, os, random, time
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','dir19'))
from lib19 import rows_all, rank_sub, QS, RQ

def allowed(r): return all(not (r>RQ[q] and (r-RQ[q])%q==0) for q in QS)
def isp(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def adm(t): return all(not (t>RQ[q] and (t-RQ[q])%q==0) for q in QS)
RES=[a for a in range(1155) if adm(a)]
def Res(D,t): return [k for k in range(1,D+1) if any((k-(t-RQ[q]))%q==0 for q in QS)]
def Rproperty(S, stop=True):
    D=S[-1]; n=len(S); rows=rows_all(S,D)
    bad=[]
    for a in RES:
        if rank_sub(rows,Res(D,a))!=n-1:
            bad.append(a)
            if stop: return False,bad
    return True,bad
def prime_exps(D): return [r for r in range(D+1) if allowed(r) and isp(2*r+3)]
def rough_exps(D): return [r for r in range(D+1) if allowed(r) and not isp(2*r+3)]

if __name__=='__main__':
    seed=int(os.environ.get('SEED','1')); random.seed(seed)
    trials=int(os.environ.get('TRIALS','40')); t0=time.time(); checked=0; fail=0
    for tr in range(trials):
        D=random.randint(113,260)
        while not allowed(D): D-=1
        base=prime_exps(D); rough=rough_exps(D)
        p=random.random()
        sel=[r for r in rough if r<D and random.random()<p]
        if D in rough: sel.append(D)
        S=sorted(set(base)|set(sel))
        ok,bad=Rproperty(S)
        if not ok:
            print('BASE R FAIL',D,len(S),bad[:5],flush=True); continue
        x=random.randint(D+1,D+80)
        while not allowed(x): x-=1
        S2=sorted(set(S)|{x})
        checked+=1
        ok2,bad2=Rproperty(S2,stop=True)
        if not ok2:
            fail+=1
            print('R NOT PRESERVED add',x,'D',D,'n',len(S),'->',len(S2),'bad',bad2[:5],flush=True)
            print('S=',S,'x',x,flush=True)
        if tr%5==0: print('trial',tr,'D',D,'x',x,'ok',ok2,'time',round(time.time()-t0,1),flush=True)
    print('DONE checked',checked,'fail',fail,'time',time.time()-t0)
