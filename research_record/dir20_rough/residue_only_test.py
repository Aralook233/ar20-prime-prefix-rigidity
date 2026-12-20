import sys, os, time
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

def t_admissible_mod(t):
    return all(not (t>RQ[q] and (t-RQ[q])%q==0) for q in QS)

if __name__=='__main__':
    DMAX=int(os.environ.get('DMAX','110'))
    t0=time.time(); checks=0; fails=0
    # all admissible residue classes modulo 1155; only need those valid t>D: t = a + 1155*m >D
    res=[a for a in range(1155) if t_admissible_mod(a)]
    for D in range(56,DMAX+1):
        if not allowed(D): continue
        base=[r for r in range(D+1) if allowed(r) and isp(2*r+3)]
        rough=[r for r in range(D+1) if allowed(r) and not isp(2*r+3)]
        if D in base: free=[r for r in rough if r<D]; need=[]
        else: free=[r for r in rough if r<D]; need=[D]
        for mask in range(1<<len(free)):
            S=sorted(set(base)|set(need)|{free[i] for i in range(len(free)) if (mask>>i)&1})
            n=len(S); rows=rows_all(S,D)
            for a in res:
                checks+=1
                r=rank_sub(rows,Res(D,a))
                if r!=n-1:
                    fails+=1
                    print('RESFAIL D',D,'a',a,'n',n,'r',r,'S',S,flush=True)
                    break
            if fails: break
        if fails: break
        print('D',D,'done checks',checks,'fails',fails,'time',round(time.time()-t0,1),flush=True)
    print('DONE checks',checks,'fails',fails,'time',time.time()-t0)
