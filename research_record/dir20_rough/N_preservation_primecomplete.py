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
def Res(D,t): return [k for k in range(1,D+1) if any((k-(t-RQ[q]))%q==0 for q in QS)]
def near_residues(D):
    out=[]
    for a in range(1155):
        if not adm(a): continue
        t=a
        if t<=D: t += ((D-a)//1155+1)*1155
        if t<=2*D: out.append(a)
    return out
def Nproperty(S, stop=True):
    D=S[-1]; n=len(S); rows=rows_all(S,D); bad=[]
    for a in near_residues(D):
        if rank_sub(rows,Res(D,a))!=n-1:
            bad.append(a)
            if stop: return False,bad
    return (not bad),bad
def prime_exps(D): return [r for r in range(D+1) if allowed(r) and isp(2*r+3)]
def rough_exps(D): return [r for r in range(D+1) if allowed(r) and not isp(2*r+3)]
def next_prime_exp(D):
    r=D+1
    while not isp(2*r+3): r+=1
    return r

def moves(D):
    # allowed prime-complete-preserving maximal next moves: next prime exponent,
    # or any rough composite in (D, next_prime_exp)
    npe=next_prime_exp(D)
    out=[npe]
    for x in range(D+1,npe):
        if allowed(x) and not isp(2*x+3): out.append(x)
    return out

if __name__=='__main__':
    mode=os.environ.get('MODE','exh')
    if mode=='random':
        seed=int(os.environ.get('SEED','1')); random.seed(seed)
        trials=int(os.environ.get('TRIALS','50')); t0=time.time(); checked=0; fail=0
        for tr in range(trials):
            D=random.randint(62,400)
            while not allowed(D): D-=1
            # take prime-complete set: all primes <=D plus rough subset
            base=prime_exps(D); rough=rough_exps(D)
            p=random.random(); sel=[r for r in rough if r<D and random.random()<p]
            if D in rough: sel.append(D)
            S=sorted(set(base)|set(sel))
            ok,bad=Nproperty(S)
            if not ok: print('BASE N FAIL',D,len(S),bad[:3],flush=True); continue
            ms=moves(D)
            x=random.choice(ms)
            S2=sorted(set(S)|{x}); checked+=1
            ok2,bad2=Nproperty(S2)
            if not ok2:
                fail+=1; print('N NOT PRESERVED D',D,'x',x,'bad',bad2[:5],'S',S,flush=True)
            if tr%10==0: print('trial',tr,'D',D,'x',x,'ok',ok2,'time',round(time.time()-t0,1),flush=True)
        print('DONE checked',checked,'fail',fail,'time',time.time()-t0)
    else:
        DM=int(os.environ.get('DM','95')); t0=time.time(); checked=0; fail=0
        for D in range(62,DM+1):
            if not allowed(D): continue
            base=prime_exps(D); rough=rough_exps(D)
            if D in base: free=[r for r in rough if r<D]; need=[]
            else: free=[r for r in rough if r<D]; need=[D]
            for mask in range(1<<len(free)):
                S=sorted(set(base)|set(need)|{free[i] for i in range(len(free)) if (mask>>i)&1})
                if S[-1]!=D: continue
                ok,bad=Nproperty(S)
                if not ok: print('BASE N FAIL',D,len(S),bad[:3],flush=True); continue
                for x in moves(D):
                    S2=sorted(set(S)|{x}); checked+=1
                    ok2,bad2=Nproperty(S2)
                    if not ok2:
                        fail+=1; print('N NOT PRESERVED D',D,'x',x,'n',len(S),'bad',bad2[:5],'S',S,flush=True)
                if checked%1000==0: print('D',D,'checked',checked,'fail',fail,'time',round(time.time()-t0,1),flush=True)
        print('DONE checked',checked,'fail',fail,'time',time.time()-t0)
