import sys, os, time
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
    for a in RES:
        if rank_sub(rows,Res(D,a))!=n-1:
            return False,a
    return True,None
def prime_exps(D): return [r for r in range(D+1) if allowed(r) and isp(2*r+3)]
def rough_exps(D): return [r for r in range(D+1) if allowed(r) and not isp(2*r+3)]
def next_prime_exp(D):
    r=D+1
    while not isp(2*r+3): r+=1
    return r
def moves(D):
    npe=next_prime_exp(D); out=[npe]
    for x in range(D+1,npe):
        if allowed(x) and not isp(2*x+3): out.append(x)
    return out

if __name__=='__main__':
    DLO=int(os.environ.get('DLO','105')); DHI=int(os.environ.get('DHI','125'))
    t0=time.time(); checked=0; basefail=0; trans=0
    for D in range(DLO,DHI+1):
        if not allowed(D): continue
        base=prime_exps(D); rough=rough_exps(D)
        if D in base: free=[r for r in rough if r<D]; need=[]
        else: free=[r for r in rough if r<D]; need=[D]
        for mask in range(1<<len(free)):
            S=sorted(set(base)|set(need)|{free[i] for i in range(len(free)) if (mask>>i)&1})
            if S[-1]!=D: continue
            ok,bad=Rproperty(S)
            checked+=1
            if not ok: basefail+=1; print('BASE R FAIL D',D,'n',len(S),'a',bad,flush=True)
            for x in moves(D):
                thoughok,b=Rproperty(sorted(set(S)|{x}))
                trans+=1
                if thoughok is False:
                    print('R NOT PRESERVED D',D,'x',x,'n',len(S),'bad',b,'S',S,flush=True)
        print('D',D,'done checked',checked,'trans',trans,'basefail',basefail,'time',round(time.time()-t0,1),flush=True)
    print('DONE checked',checked,'trans',trans,'basefail',basefail,'time',time.time()-t0)
